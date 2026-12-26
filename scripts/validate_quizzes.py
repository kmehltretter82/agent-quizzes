#!/usr/bin/env python3
"""Validate all quiz Markdown files under quizzes/."""

from __future__ import annotations

import glob
import os
import re
import sys


def github_slug(heading_text: str) -> str:
    """Compute a GitHub-compatible Markdown heading anchor slug."""
    text = heading_text.strip().lower()
    # Remove inline markdown formatting markers and punctuation GitHub strips
    out = []
    for ch in text:
        if ch.isalnum() or ch in (" ", "-", "_"):
            out.append(ch)
    slug = "".join(out).replace(" ", "-")
    return slug


def validate_file(path: str) -> list[str]:
    errors: list[str] = []
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()

    in_fence = False
    in_details = False
    details_open_line = 0
    headings_slugs: set[str] = set()
    slug_counts: dict[str, int] = {}
    internal_links: list[tuple[int, str]] = []
    question_headings: list[tuple[int, str]] = []
    details_count = 0

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()

        if stripped.startswith("```"):
            in_fence = not in_fence
            continue

        if in_fence:
            continue

        # Collect headings
        m_head = re.match(r"^(#{1,6})\s+(.+)$", line)
        if m_head:
            level = len(m_head.group(1))
            title = m_head.group(2).strip()
            base_slug = github_slug(title)
            count = slug_counts.get(base_slug, 0)
            slug_counts[base_slug] = count + 1
            slug = base_slug if count == 0 else f"{base_slug}-{count}"
            headings_slugs.add(slug)

            if level == 3 and re.match(r"^(F|Q)\d+\.\d+\s+`\[[^\]]+\]`", title):
                question_headings.append((idx, title))

        # Collect internal anchor links [text](#anchor)
        for m_link in re.finditer(r"\[[^\]]+\]\(#([^)]+)\)", line):
            internal_links.append((idx, m_link.group(1)))

        # Validate <details> and <summary> blocks
        if stripped == "<details>":
            if in_details:
                errors.append(f"{path}:{idx}: nested or unclosed <details> (previous at line {details_open_line})")
            in_details = True
            details_open_line = idx
            details_count += 1
            if idx >= len(lines) or not lines[idx].strip().startswith("<summary>"):
                errors.append(f"{path}:{idx}: <details> must be immediately followed by <summary>...</summary>")
        elif stripped.startswith("<summary>") and stripped.endswith("</summary>"):
            if idx < len(lines) and lines[idx].strip() != "":
                errors.append(f"{path}:{idx}: <summary> must be followed by a blank line for clean Markdown rendering")
        elif stripped == "</details>":
            if not in_details:
                errors.append(f"{path}:{idx}: unexpected </details> without matching <details>")
            in_details = False
            if idx >= 2 and lines[idx - 2].strip() != "":
                errors.append(f"{path}:{idx}: </details> must be preceded by a blank line for clean Markdown rendering")

    if in_fence:
        errors.append(f"{path}: unclosed fenced code block (```)")
    if in_details:
        errors.append(f"{path}: unclosed <details> block opened at line {details_open_line}")

    for line_no, anchor in internal_links:
        if anchor not in headings_slugs:
            errors.append(f"{path}:{line_no}: broken internal anchor link '#{anchor}'")

    if question_headings and details_count != len(question_headings):
        errors.append(
            f"{path}: question count ({len(question_headings)}) != <details> block count ({details_count})"
        )

    print(
        f"Checked {path}: {len(question_headings)} questions, "
        f"{details_count} solution blocks, {len(internal_links)} anchor links, "
        f"{len(errors)} error(s)."
    )
    return errors


def main() -> int:
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    quiz_files = sorted(
        p
        for p in glob.glob(os.path.join(repo_root, "quizzes", "**", "*.md"), recursive=True)
        if os.path.basename(p).lower() != "readme.md"
    )
    if not quiz_files:
        print("No quiz files found under quizzes/.")
        return 1

    all_errors: list[str] = []
    for qf in quiz_files:
        all_errors.extend(validate_file(qf))

    if all_errors:
        print("\nValidation FAILED:")
        for err in all_errors:
            print("  -", err)
        return 1

    print("\nAll quiz files passed validation!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
