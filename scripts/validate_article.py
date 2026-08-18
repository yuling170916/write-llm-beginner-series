#!/usr/bin/env python3
"""Audit a Markdown/plain-text article against the LLM beginner series contract."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


REFERENCE_HEADING = re.compile(r"参考资料(?:与知识链)?|参考文献(?:与知识链)?")
INLINE_CITATION = re.compile(r"(?<!\[)\[(\d{1,3})\](?!\()")
REFERENCE_ITEM = re.compile(r"(?m)^\s*(\d{1,3})[.、．)]\s+")
URL = re.compile(r"https?://[^\s)>\]]+")
INTERNAL_TOKEN = re.compile(
    r"(?:turn\d+(?:search|fetch|view|open)\d+|:codex-file-citation\{|/Users/|file://)",
    re.IGNORECASE,
)


def add(findings: list[dict[str, str]], level: str, code: str, message: str) -> None:
    findings.append({"level": level, "code": code, "message": message})


def split_reference_section(text: str) -> tuple[str, str]:
    match = REFERENCE_HEADING.search(text)
    if not match:
        return text, ""
    return text[: match.start()], text[match.start() :]


def audit(text: str) -> dict[str, object]:
    findings: list[dict[str, str]] = []
    body, references = split_reference_section(text)

    h1_count = len(re.findall(r"(?m)^#\s+\S", text))
    h2_count = len(re.findall(r"(?m)^##\s+\S", text))
    inline = sorted({int(value) for value in INLINE_CITATION.findall(body)})
    reference_numbers = [int(value) for value in REFERENCE_ITEM.findall(references)]
    reference_set = set(reference_numbers)
    urls = URL.findall(references)
    markdown_images = len(re.findall(r"!\[[^\]]*\]\([^)]+\)", text))
    mermaid_blocks = len(re.findall(r"```mermaid\b", text, re.IGNORECASE))
    visual_placeholders = len(re.findall(r"(?:插图|流程图|架构图|知识链图)[:：]", text))

    if h1_count == 0:
        add(findings, "error", "missing-title", "缺少Markdown一级标题。")
    if h1_count > 1:
        add(findings, "warning", "multiple-titles", f"发现{h1_count}个一级标题，通常只保留文章主标题。")
    if h2_count < 4:
        add(findings, "warning", "few-sections", f"只发现{h2_count}个二级标题，长篇入门文章通常需要更清晰的递进章节。")

    if not references:
        add(findings, "error", "missing-references", "缺少“参考资料与知识链”部分。")
    if "知识链" not in text:
        add(findings, "error", "missing-knowledge-chain", "缺少知识链说明或知识链图。")
    if not re.search(r"结语|总结|系列收官", text):
        add(findings, "warning", "missing-conclusion", "未发现结语、总结或系列收官段。")
    if not re.search(r"先记住|核心结论|一句话理解", text):
        add(findings, "warning", "missing-anchor", "未发现面向初学者的核心摘要句。")
    if not re.search(r"误解|容易混淆|≠|不是", text):
        add(findings, "warning", "missing-boundary", "未发现常见误解、概念区别或能力边界。")

    if not inline:
        add(findings, "error", "missing-inline-citations", "正文没有发现[n]形式的来源编号。")
    if references and not reference_numbers:
        add(findings, "error", "missing-reference-items", "参考资料部分没有发现编号条目。")

    missing = sorted(set(inline) - reference_set)
    if missing:
        add(findings, "error", "orphan-citations", f"正文编号没有对应文末条目：{missing}")
    unused = sorted(reference_set - set(inline))
    if unused:
        add(findings, "warning", "unused-references", f"文末条目未在正文引用：{unused}")

    if reference_numbers:
        expected = list(range(1, max(reference_numbers) + 1))
        if sorted(set(reference_numbers)) != expected:
            add(findings, "error", "nonsequential-references", "文末来源编号不是从1开始的连续序列。")
        duplicates = sorted({number for number in reference_numbers if reference_numbers.count(number) > 1})
        if duplicates:
            add(findings, "error", "duplicate-references", f"文末来源编号重复：{duplicates}")
        if len(urls) < len(reference_numbers):
            add(
                findings,
                "error",
                "missing-source-links",
                f"参考条目有{len(reference_numbers)}条，但只发现{len(urls)}个HTTP(S)链接。",
            )

    visual_count = markdown_images + mermaid_blocks + visual_placeholders
    if visual_count < 2:
        add(findings, "warning", "few-visuals", f"只识别到{visual_count}个视觉元素或占位符。")
    if not re.search(r"替代文字|alt text|alt：|alt:", text, re.IGNORECASE):
        add(findings, "warning", "missing-alt-plan", "未发现图片替代文字说明；制作发布稿时应补充。")

    if re.search(r"\b(?:TODO|TBD)\b|待补(?:充|链接|来源)|示例链接", text, re.IGNORECASE):
        add(findings, "error", "placeholder-content", "发现TODO、TBD或待补内容。")
    if INTERNAL_TOKEN.search(text):
        add(findings, "error", "internal-token", "发现内部工具引用、file URI或本机绝对路径。")

    text_length = len(re.sub(r"\s+", "", body))
    if text_length < 1800:
        add(findings, "warning", "short-article", f"正文约{text_length}个非空白字符，可能不足以支撑完整入门文章。")
    if text_length > 26000:
        add(findings, "warning", "long-article", f"正文约{text_length}个非空白字符，建议检查阅读密度。")

    counts = {
        "title_h1": h1_count,
        "sections_h2": h2_count,
        "inline_citations": len(inline),
        "reference_items": len(reference_numbers),
        "source_links": len(urls),
        "visuals_or_placeholders": visual_count,
        "body_nonspace_characters": text_length,
        "errors": sum(item["level"] == "error" for item in findings),
        "warnings": sum(item["level"] == "warning" for item in findings),
    }
    return {"counts": counts, "findings": findings}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("article", type=Path, help="Markdown or plain-text article")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of a readable report")
    args = parser.parse_args()

    if not args.article.is_file():
        parser.error(f"file not found: {args.article}")

    result = audit(args.article.read_text(encoding="utf-8"))
    result["file"] = str(args.article)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        counts = result["counts"]
        print(
            f"{args.article}: {counts['errors']} error(s), {counts['warnings']} warning(s), "
            f"{counts['reference_items']} reference(s), {counts['visuals_or_placeholders']} visual(s)"
        )
        for item in result["findings"]:
            print(f"- {item['level'].upper()} [{item['code']}] {item['message']}")

    if result["counts"]["errors"]:
        return 1
    if args.strict and result["counts"]["warnings"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

