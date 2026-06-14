# Interactive CV (.icv) — Open File Format Specification

**Version:** 0.1.0 (Draft for Community Review)  
**Status:** Proposal / Pre-Release  
**License:** MIT  
**Website:** [interactive-cv.org](https://interactive-cv.org)  
**Repository:** [GitHub](https://github.com/[your-username]/interactive-cv)  
**Discussion:** Coming soon

---

## TL;DR

`.icv` is an open file format for creative professionals. It combines a traditional CV/resume with inline portfolio evidence — case studies, images, audio, video, Figma files, or embedded posts — attached directly to each relevant role or project.

- **Online** → Interactive, clickable links and embedded media.
- **Printed** → QR codes next to each work entry, scannable to the specific example.
- **Portable** → Standard PDF under the hood. Opens anywhere. Editable in existing tools (Acrobat, Word, Preview).
- **Native experience** → Opens with full interactivity on .icv-aware platforms.

**One sentence:** *Not just what you did. What you made.*

---

## The Problem We Are Solving

| Current Approach | Problem |
|------------------|---------|
| PDF/Doc resume | Static. Claims skills but doesn't prove them. |
| Separate portfolio site | Hiring managers must cross-reference. Fragmented. |
| Links in a PDF | Broken in print. No offline fallback. |
| Creative fields (design, music, fashion, art) | Portfolio is *everything*. Resumes alone are insufficient. |

**.icv solves this by making the CV the portfolio.**

---

## Guiding Principles (Will Outlive Us)

1. **Open Standard** — No single company owns it. Anyone can implement an .icv reader/writer.
2. **Backward Compatibility** — An .icv file must remain readable 20+ years from now.
3. **PDF-Compatible** — Under the hood, it's a standard PDF. Opens in any PDF viewer today.
4. **Print-Intelligent** — QR codes auto-generate for offline/print contexts.
5. **Lightweight & Portable** — Media is linked (not embedded) unless explicitly chosen. Email-safe.
6. **Editable in Existing Tools** — Users can modify text in Acrobat, Word, or Preview without breaking the .icv schema.
7. **Creatives First, But Universal** — Supports traditional text-only CVs too.

---

## File Format Specification (v0.1)

### Extension & MIME Type

| Field | Value |
|-------|-------|
| Extension | `.icv` |
| MIME Type | `application/icv` (to be registered with IANA) |
| Underlying format | Standard PDF (ISO 32000-2) |

### Structure

An `.icv` file is a PDF with:

1. **Visible PDF content** (text, layout, links, QR codes)
2. **Embedded JSON metadata** (invisible to PDF viewers) containing:
   - Structured CV data (experience, education, skills)
   - Media references (URLs, captions, fallback text)
   - QR code mappings (which link goes to which QR code)
   - Schema version

### JSON Schema (Minimal Example)

```json
{
  "schema_version": "0.1.0",
  "personal": {
    "name": "Jordan Chen",
    "title": "Product Designer",
    "email": "jordan@example.com"
  },
  "experience": [
    {
      "role": "Senior Designer",
      "company": "Studio Lab",
      "dates": "2022–Present",
      "description": "Led design system migration.",
      "portfolio_links": [
        {
          "title": "Design System Case Study",
          "url": "https://portfolio.example/case-study",
          "type": "case_study",
          "print_qr": true
        },
        {
          "title": "Figma Prototype",
          "url": "figma://file/123",
          "type": "figma",
          "print_qr": true
        }
      ]
    }
  ]
}
