"""
Build PSS/E API reference files from API.pdf for Antigravity integration.

Usage:
    python build_reference.py

This script:
1. Parses API.pdf using PyMuPDF
2. Extracts function documentation using TOC structure
3. Generates organized Markdown reference files by chapter/category
4. Creates a function_index.json for quick lookup
"""

import fitz
import json
import os
import re
import sys
from collections import defaultdict

# Configuration
PDF_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "API.pdf")
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reference")

# Font sizes observed in the PDF
HEADER_FOOTER_MAX_SIZE = 9.5  # Headers/footers are size 8-9
FUNCTION_HEADING_SIZE = 17.0   # Bold function headings are size 17


def sanitize_filename(name: str) -> str:
    """Convert chapter/section name to a safe filename."""
    name = re.sub(r'[^\w\s-]', '', name.lower())
    name = re.sub(r'[\s]+', '_', name.strip())
    # Remove leading chapter numbers like "chapter_1_"
    name = re.sub(r'^chapter_\d+_', '', name)
    return name


def extract_page_text_clean(page) -> str:
    """Extract text from a page, removing headers/footers."""
    blocks = page.get_text("dict")["blocks"]
    lines = []
    for block in blocks:
        if "lines" not in block:
            continue
        for line in block["lines"]:
            text = ""
            max_size = 0
            for span in line["spans"]:
                text += span["text"]
                max_size = max(max_size, span["size"])
            text = text.strip()
            if not text:
                continue
            # Skip headers/footers (small font, copyright text, page numbers)
            if max_size <= HEADER_FOOTER_MAX_SIZE:
                continue
            if "proprietary to Siemens" in text:
                continue
            # Skip standalone page numbers
            if re.match(r'^\d+$', text):
                continue
            lines.append(text)
    return "\n".join(lines)


def build_toc_structure(doc):
    """
    Build a structured TOC from the PDF.
    Returns list of dicts: {level, title, page, func_name, chapter, section}
    """
    toc = doc.get_toc()
    entries = []
    current_chapter = ""
    current_section = ""

    for level, title, page in toc:
        # Clean up title (remove NBSP characters)
        title = title.replace('\xa0', ' ').strip()

        if level == 1:
            if "Chapter" in title or "chapter" in title:
                current_chapter = title
                current_section = ""
            elif title not in ["Table of Contents", "Preface",
                               "Application Program Interface (API)"]:
                current_chapter = title
                current_section = ""
        elif level == 2:
            current_section = title

        # Level 3 entries are individual functions
        if level == 3:
            # Extract function name from pattern like "1.1.1. FUNCTION_NAME"
            match = re.match(r'[\d.]+\s*(.+)', title)
            func_name = match.group(1).strip() if match else title.strip()
            entries.append({
                'level': level,
                'title': title,
                'page': page,
                'func_name': func_name,
                'chapter': current_chapter,
                'section': current_section,
            })

    return entries


def extract_function_content(doc, func_entry, next_page_start):
    """
    Extract the full content of a function from its start page
    to the page before the next function starts.
    """
    start_page = func_entry['page'] - 1  # 0-indexed
    end_page = next_page_start - 1  # 0-indexed, exclusive

    if end_page <= start_page:
        end_page = start_page + 1

    content_parts = []
    for pg_idx in range(start_page, min(end_page, doc.page_count)):
        page_text = extract_page_text_clean(doc[pg_idx])
        if page_text.strip():
            content_parts.append(page_text)

    full_text = "\n".join(content_parts)

    # Remove the repeated header lines (chapter name, function name at top)
    lines = full_text.split("\n")
    cleaned_lines = []
    skip_count = 0
    for i, line in enumerate(lines):
        # Skip first few lines that are just chapter/function name headers
        if i < 3 and (line.strip() == func_entry['chapter'].replace('Chapter ', '').split('.')[-1].strip()
                       or line.strip() == func_entry['func_name']
                       or re.match(r'^[\d.]+\s+' + re.escape(func_entry['func_name']), line)):
            skip_count += 1
            continue
        cleaned_lines.append(line)

    return "\n".join(cleaned_lines).strip()


def format_function_markdown(func_entry, content: str) -> str:
    """Format a function entry as Markdown."""
    md = f"## {func_entry['func_name']}\n\n"

    # Try to extract Python syntax line for a quick reference
    python_match = re.search(
        r'(?:Python command syntax:|Python syntax:)\s*\n\s*(.+)',
        content, re.IGNORECASE
    )
    if python_match:
        python_syntax = python_match.group(1).strip()
        md += f"**Python syntax**: `{python_syntax}`\n\n"

    # Add the full content
    md += content + "\n\n"
    md += "---\n\n"
    return md


def extract_python_syntax(content: str) -> str:
    """Extract just the Python syntax line from content."""
    match = re.search(
        r'(?:Python command syntax:|Python syntax:)\s*\n\s*(.+)',
        content, re.IGNORECASE
    )
    return match.group(1).strip() if match else ""


def extract_description(content: str) -> str:
    """Extract the first description line(s) from content."""
    lines = content.split('\n')
    desc_lines = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        # Stop at syntax sections
        if any(kw in line.lower() for kw in ['batch command syntax',
                                               'python command syntax',
                                               'fortran command syntax',
                                               'python syntax:',
                                               'where:']):
            break
        # Skip the heading line
        if re.match(r'^[\d.]+\s+[A-Z_]+', line):
            continue
        desc_lines.append(line)

    return " ".join(desc_lines[:3]).strip()


def main():
    print(f"Opening PDF: {PDF_PATH}")
    if not os.path.exists(PDF_PATH):
        print(f"ERROR: PDF file not found: {PDF_PATH}")
        sys.exit(1)

    doc = fitz.open(PDF_PATH)
    print(f"Total pages: {doc.page_count}")

    # Build TOC structure
    print("Building TOC structure...")
    func_entries = build_toc_structure(doc)
    print(f"Found {len(func_entries)} function entries in TOC")

    # Create output directory
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Group functions by chapter
    chapters = defaultdict(list)
    for entry in func_entries:
        chapters[entry['chapter']].append(entry)

    print(f"Found {len(chapters)} chapters")
    for ch, funcs in chapters.items():
        print(f"  {ch}: {len(funcs)} functions")

    # Process each chapter
    function_index = {}
    all_functions_quick = []

    for chapter_name, chapter_funcs in chapters.items():
        chapter_filename = sanitize_filename(chapter_name)
        if not chapter_filename:
            chapter_filename = "misc"
        md_path = os.path.join(OUTPUT_DIR, f"{chapter_filename}.md")

        print(f"\nProcessing: {chapter_name} -> {chapter_filename}.md ({len(chapter_funcs)} functions)")

        md_content = f"# {chapter_name}\n\n"
        md_content += f"Total functions: {len(chapter_funcs)}\n\n---\n\n"

        for i, func_entry in enumerate(chapter_funcs):
            # Determine end page (start of next function or end of chapter)
            if i + 1 < len(chapter_funcs):
                next_page = chapter_funcs[i + 1]['page']
            else:
                # Find next chapter start from all entries
                found = False
                for other_chapter, other_funcs in chapters.items():
                    if other_chapter == chapter_name:
                        continue
                    if other_funcs and other_funcs[0]['page'] > func_entry['page']:
                        next_page = other_funcs[0]['page']
                        found = True
                        break
                if not found:
                    next_page = func_entry['page'] + 5  # fallback: assume max 5 pages

            content = extract_function_content(doc, func_entry, next_page)
            md_content += format_function_markdown(func_entry, content)

            # Build index entry
            python_syntax = extract_python_syntax(content)
            description = extract_description(content)
            function_index[func_entry['func_name']] = {
                'file': f"{chapter_filename}.md",
                'chapter': chapter_name,
                'section': func_entry['section'],
                'page': func_entry['page'],
                'python_syntax': python_syntax,
                'description': description[:200],
            }

            all_functions_quick.append(
                f"- **{func_entry['func_name']}**: {description[:100]}"
            )

            if (i + 1) % 50 == 0:
                print(f"  Processed {i + 1}/{len(chapter_funcs)} functions...")

        # Write chapter markdown file
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
        print(f"  Written: {md_path}")

    # Write function index JSON
    index_path = os.path.join(OUTPUT_DIR, "function_index.json")
    with open(index_path, 'w', encoding='utf-8') as f:
        json.dump(function_index, f, indent=2, ensure_ascii=False)
    print(f"\nFunction index: {index_path} ({len(function_index)} entries)")

    # Write quick reference file
    quick_ref_path = os.path.join(OUTPUT_DIR, "_all_functions.md")
    with open(quick_ref_path, 'w', encoding='utf-8') as f:
        f.write("# PSS/E API - All Functions Quick Reference\n\n")
        f.write(f"Total functions: {len(all_functions_quick)}\n\n")
        for line in sorted(all_functions_quick):
            f.write(line + "\n")
    print(f"Quick reference: {quick_ref_path}")

    doc.close()
    print(f"\n✅ Done! Generated {len(function_index)} function references.")
    print(f"   Output directory: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
