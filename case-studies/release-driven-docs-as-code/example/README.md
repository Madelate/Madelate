# Example: one page in Markdown, published to Confluence

This folder shows **Option C** from the case study in practice: the page is written once in Markdown, reviewed in a pull request, and converted to Confluence automatically. Nobody edits the Confluence copy by hand.

```mermaid
flowchart LR
    A[address-validation.md<br/>written and reviewed in Git] --> B[md_to_confluence.py<br/>or mark in CI]
    B --> C[address-validation.confluence.xhtml<br/>Confluence storage format]
    C --> D[Confluence page<br/>read-only copy]
```

## Files

| File | What it is |
|---|---|
| [`address-validation.md`](address-validation.md) | **Source.** The page in Markdown — the only place where people edit it. The comments at the top tell the publishing tool which Confluence space, parent page and title to use. |
| [`address-validation-workflow.png`](address-validation-workflow.png) | The workflow diagram as an image. Confluence does not render Mermaid without an extra app, so the diagram is attached as a picture. |
| [`md_to_confluence.py`](md_to_confluence.py) | Conversion script (uses the open-source library md2cf). |
| [`address-validation.confluence.xhtml`](address-validation.confluence.xhtml) | **Result.** The same page in Confluence storage format, produced by the script. |
| [`publish-to-confluence.yml`](publish-to-confluence.yml) | Sample CI workflow that publishes changed pages after each merge. |

## What changes during conversion

| In Markdown | In Confluence |
|---|---|
| Metadata comments (`Space`, `Parent`, `Title`) | Used to find or create the page; removed from the text |
| `# Title` heading | Removed — Confluence shows the page title |
| Mermaid diagram | Image attachment |
| ```` ```json ```` code blocks | Confluence *code* macro with syntax highlighting |
| Tables, headings, bold, inline code | Native Confluence formatting |
| — | Info panel added at the top: "Generated from Git. Do not edit here." |

## Try it

```bash
pip install md2cf
python md_to_confluence.py address-validation.md
```
