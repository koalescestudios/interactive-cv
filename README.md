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
    "email": "jordan@example.com",
    "phone": "+1 555 123 4567",
    "location": "Brooklyn, NY",
    "website": "https://jordan.design",
    "linkedin": "https://linkedin.com/in/jordan",
    "github": "https://github.com/jordan"
  },
  "summary": "Product designer with 8+ years of experience in SaaS and creative tools.",
  "experience": [
    {
      "id": "exp_001",
      "role": "Senior Designer",
      "company": "Studio Lab",
      "location": "New York, NY",
      "dates": "2022–Present",
      "description": "Led design system migration across 12 products.",
      "achievements": [
        "Reduced design debt by 40%",
        "Launched component library used by 50+ designers"
      ],
      "portfolio_links": [
        {
          "title": "Design System Case Study",
          "url": "https://portfolio.example/case-study",
          "media_type": "case_study",
          "thumbnail_url": "https://portfolio.example/thumb.jpg",
          "print_qr": true,
          "qr_fallback_text": "Scan to view design system case study"
        },
        {
          "title": "Figma Prototype",
          "url": "figma://file/123",
          "media_type": "figma",
          "thumbnail_url": null,
          "print_qr": true,
          "qr_fallback_text": "Scan to open Figma prototype"
        }
      ]
    }
  ],
  "education": [
    {
      "id": "edu_001",
      "degree": "BFA in Graphic Design",
      "institution": "Rhode Island School of Design",
      "location": "Providence, RI",
      "dates": "2014–2018",
      "portfolio_links": []
    }
  ],
  "skills": [
    "Figma",
    "Adobe Creative Suite",
    "Design Systems",
    "User Research"
  ],
  "root_portfolio": [
    {
      "title": "Selected Commercial Work",
      "url": "https://portfolio.example/commercial",
      "media_type": "gallery",
      "thumbnail_url": "https://portfolio.example/thumb.jpg",
      "print_qr": true,
      "qr_fallback_text": "Scan to view commercial portfolio"
    }
  ]
}
```

## Roadmap (Community-Determined)
- **v0.1.0** — Initial spec published for feedback
- **v0.2.0** — Reference implementation (Python/JS)
- **v0.3.0** — Print/QR layout templates
- **v1.0.0** — IANA MIME type registration
- **v1.1+** — Accessibility (screen reader support)
- **Future** — Encrypted / private portfolio links

## Acknowledgments
Inspired by:
- **PDF (ISO 32000)** — Adobe, open-sourced to the world
- **JSON Resume** — Community-driven CV data standard
- **Markdown** — Simplicity and portability

## About the Creator
Interactive CV was created by [Tarzine Jackson](https://linkedin.com/in/tarzine), founder of [Koalesce Studios](https://koalescestudios.com). It is an open source project hosted and supported by Koalesce Studios.

## Contact & Discussion
- **GitHub Issues:** https://github.com/koalescestudios/interactive-cv/issues
- **Website:** interactive-cv.org
- **Email:** icv@koalescestudios.com

## How to Contribute
We welcome all forms of contribution:

| Area | How to Help |
|------|--------------|
| Specification | Review the JSON schema. Suggest edge cases. |
| Reference Implementation | Build an .icv reader/writer in Python, JS, or Rust. |
| Platform Integration | Build plugins for Figma, Notion, Webflow, etc. |
| Documentation | Improve examples, tutorials, visual diagrams. |
| Advocacy | Share with creative communities, HR tech forums. |

**Get started:**

1. Read the [Contribution Guidelines](CONTRIBUTING.md) (coming soon)
2. Watch this repository for updates
3. Open an [issue](https://github.com/koalescestudios/interactive-cv/issues) or [discussion](https://github.com/koalescestudios/interactive-cv/discussions)

### Frequently Asked Questions
See FAQ.md
