"""Convert a Markdown page to Confluence storage format (XHTML).

Usage: python md_to_confluence.py address-validation.md

What it does:
1. Reads the page metadata from the comments at the top (Space, Parent, Title).
2. Replaces the Mermaid block with the pre-rendered diagram image,
   because Confluence does not render Mermaid without an extra app.
3. Adds an info panel: "Generated from Git. Do not edit here."
4. Converts Markdown to Confluence storage format with md2cf.
5. Saves <name>.confluence.xhtml next to the source file.

In a real pipeline, the result is uploaded with the Confluence REST API
(for example by md2cf or mark). Here we only save it to a file.
"""
import re
import sys
from pathlib import Path

import mistune
from md2cf.confluence_renderer import ConfluenceRenderer

GENERATED_NOTE = (
    '<ac:structured-macro ac:name="info"><ac:rich-text-body>'
    "<p>This page is generated from Git. Do not edit it in Confluence. "
    "To change it, open a pull request.</p>"
    "</ac:rich-text-body></ac:structured-macro>\n"
)


def convert(source: Path) -> Path:
    text = source.read_text(encoding="utf-8")

    # 1. Read and remove metadata comments
    meta = dict(re.findall(r"<!--\s*(\w+):\s*(.+?)\s*-->", text))
    text = re.sub(r"<!--\s*\w+:.*?-->\n?", "", text).lstrip()

    # 2. Replace the Mermaid block with an image attachment
    image = f"{source.stem}-workflow.png"
    text = re.sub(r"```mermaid.*?```", f"![Workflow]({image})", text, flags=re.S)

    # Remove the first heading: Confluence shows the page title itself
    text = re.sub(r"^# .*\n", "", text, count=1)

    # 4. Convert Markdown to Confluence storage format
    renderer = ConfluenceRenderer(use_xhtml=True)
    body = mistune.Markdown(renderer=renderer)(text)

    # md2cf turns local images into attachment references
    out = source.with_suffix(".confluence.xhtml")
    header = (
        f"<!-- Space: {meta.get('Space')} | Parent: {meta.get('Parent')} | "
        f"Title: {meta.get('Title')} -->\n"
    )
    out.write_text(header + GENERATED_NOTE + body, encoding="utf-8")
    print(f"Saved {out}; attachments: {sorted(renderer.attachments)}")
    return out


if __name__ == "__main__":
    convert(Path(sys.argv[1]))
