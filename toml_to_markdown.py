#!/usr/bin/env python3
"""
Convert 1689 Confession TOML files to Markdown for Pandoc processing.

Reads per-paragraph TOML files from src/ and generates a single Markdown
document that Pandoc can convert to PDF via LaTeX.
"""
from __future__ import annotations
import glob
import argparse
import re
import urllib.parse
try:
    import tomllib
except ImportError:
    import tomli as tomllib
from dataclasses import dataclass
from typing import List, Dict, Optional
from collections import OrderedDict


@dataclass
class Section:
    text: str
    verses: str


@dataclass
class Paragraph:
    chapter: str
    chapter_title: str
    paragraph: str
    sections: List[Section]


def create_bible_url(verses: str) -> str:
    """Create a BibleGateway URL for the given verse references."""
    encoded = urllib.parse.quote(verses, safe='')
    return f"https://www.biblegateway.com/passage/?search={encoded}&version=ESV"


def load_toml_file(file_path: str) -> Optional[Paragraph]:
    """Load a single TOML file into a Paragraph object."""
    try:
        with open(file_path, 'rb') as f:
            data = tomllib.load(f)

        sections = []
        for s in data.get('sections', []):
            sections.append(Section(
                text=s.get('text', '').strip(),
                verses=s.get('verses', '').strip()
            ))

        return Paragraph(
            chapter=data.get('chapter', ''),
            chapter_title=data.get('chapter_title', ''),
            paragraph=data.get('paragraph', ''),
            sections=sections
        )
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return None


def load_all_paragraphs(source_dir: str) -> OrderedDict[str, List[Paragraph]]:
    """Load all TOML files and group by chapter.

    Returns an OrderedDict keyed by chapter number (as string),
    with values being lists of Paragraphs sorted by paragraph number.
    """
    files = sorted(glob.glob(f'{source_dir}/*.toml'))
    chapters: Dict[str, List[Paragraph]] = {}

    for fp in files:
        para = load_toml_file(fp)
        if para is None:
            continue
        chapters.setdefault(para.chapter, []).append(para)

    # Sort chapters numerically and paragraphs within each chapter
    sorted_chapters = OrderedDict()
    for ch_num in sorted(chapters.keys(), key=lambda x: int(x)):
        sorted_chapters[ch_num] = sorted(
            chapters[ch_num], key=lambda p: int(p.paragraph)
        )

    return sorted_chapters


def escape_latex(text: str) -> str:
    """Escape special LaTeX characters in text."""
    replacements = {
        '&': r'\&',
        '%': r'\%',
        '$': r'\$',
        '#': r'\#',
        '_': r'\_',
        '{': r'\{',
        '}': r'\}',
        '~': r'\textasciitilde{}',
        '^': r'\textasciicircum{}',
    }
    for char, replacement in replacements.items():
        text = text.replace(char, replacement)
    return text


def generate_reference_box(references: List[tuple]) -> str:
    """Generate a raw LaTeX reference box like the BLC style.

    references is a list of (number, verses_string) tuples.
    """
    lines = []
    lines.append("```{=latex}")
    lines.append(r"\begin{refbox}")
    lines.append(r"\setlength{\columnsep}{2em}")
    lines.append(r"\setlength{\parindent}{0pt}")
    lines.append(r"\begin{multicols}{2}")
    lines.append(r"\footnotesize\color[RGB]{0, 0, 150}")

    for num, verses in references:
        escaped = escape_latex(verses)
        url = create_bible_url(verses)
        lines.append(f"$^{{{num}}}$ \\href{{{url}}}{{{escaped}}}\\\\")

    lines.append(r"\end{multicols}")
    lines.append(r"\end{refbox}")
    lines.append("```")
    return "\n".join(lines)


def generate_markdown(chapters: OrderedDict[str, List[Paragraph]]) -> str:
    """Generate Markdown content from the chapter/paragraph structure."""
    lines: List[str] = []

    lines.append("---")
    lines.append('title: "The Baptist Confession of Faith (1689)"')
    lines.append('subtitle: "Put forth by the Elders and Brethren of many Congregations of Christians, baptized upon Profession of their Faith, in London and the Country"')
    lines.append("---")
    lines.append("")

    for ch_num, paragraphs in chapters.items():
        chapter_title = paragraphs[0].chapter_title

        # Chapter heading (Pandoc section)
        lines.append(f"# Chapter {ch_num}: {chapter_title}")
        lines.append("")

        for para in paragraphs:
            # Paragraph heading
            lines.append(f"## Paragraph {para.paragraph}")
            lines.append("")

            # Build the paragraph text with inline superscript markers
            references: List[tuple] = []  # (number, verses)
            ref_counter = 1
            text_parts: List[str] = []

            for section in para.sections:
                if not section.text:
                    continue

                if section.verses:
                    # Use raw LaTeX for superscript markers
                    text_parts.append(
                        f"{section.text}`\\textsuperscript{{{ref_counter}}}`{{=latex}}"
                    )
                    references.append((ref_counter, section.verses))
                    ref_counter += 1
                else:
                    text_parts.append(section.text)

            # Join sections into flowing text
            full_text = " ".join(text_parts)
            lines.append(full_text)
            lines.append("")

            # Add reference box beneath the paragraph
            if references:
                lines.append(generate_reference_box(references))
                lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description='Convert 1689 Confession TOML files to Markdown'
    )
    parser.add_argument(
        '-s', '--source', default='src',
        help='Source directory containing TOML files'
    )
    parser.add_argument(
        '-o', '--output', default='dist/1689-confession.md',
        help='Output Markdown file'
    )
    args = parser.parse_args()

    chapters = load_all_paragraphs(args.source)
    if not chapters:
        print(f"No TOML files found in {args.source}")
        return

    total_paragraphs = sum(len(paras) for paras in chapters.values())
    print(f"Loaded {len(chapters)} chapters, {total_paragraphs} paragraphs")

    md = generate_markdown(chapters)

    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(md)
    print(f"Markdown written to {args.output}")


if __name__ == "__main__":
    main()
