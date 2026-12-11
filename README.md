# Interactive CV (.icv) — Open File Format Specification

**Version:** 1.0.0
**Status:** Stable. Additive revisions only within 1.x.
**License:** MIT
**Media type:** `application/vnd.icv` (registration pending with IANA)
**Website:** [interactive-cv.org](https://interactive-cv.org)
**Repository:** [github.com/koalescestudios/interactive-cv](https://github.com/koalescestudios/interactive-cv)
**Discussion:** [GitHub Discussions](https://github.com/koalescestudios/interactive-cv/discussions)

---

## TL;DR

`.icv` is an open file format that attaches portfolio evidence — case studies, images, audio, video, prototypes — to the specific role or project it belongs to, inside a CV.

An `.icv` file **is a PDF**. It opens in any PDF reader, prints correctly, and carries a machine-readable copy of the CV inside it.

- **Opened in any PDF reader** → a complete, readable CV. Nothing to install.
- **Opened in an ICV-aware application** → portfolio evidence rendered in context, beside the claim it supports.
- **Printed** → a QR code beside each work entry, with its destination printed in readable text.
- **Read by software** → structured JSON, so a parser gets the CV exactly as authored instead of guessing at a page layout.

**One sentence:** *Not just what you did. What you made.*

---

## The problem

| Current approach | Problem |
|---|---|
| PDF or Word CV | Claims skills. Does not evidence them. |
| Separate portfolio site | The reader has to do the join between claim and proof. |
| Links in a PDF | Dead on paper. No offline path. |
| Rich media on a hiring platform | Lives on that platform. Not portable, not yours, requires an account to view. |
| Visually complex CV | Frequently mangled by automated résumé parsers, which read layout rather than data. |

`.icv` makes the CV carry its own evidence, and carry its own data.

---

## Design principles

1. **Open.** No company owns the format. Anyone may implement a reader or writer. MIT licensed.
2. **PDF underneath.** An `.icv` file is a conforming PDF. Zero adoption cost for the recipient.
3. **Degrades, never breaks.** A reader that knows nothing about ICV still shows a complete CV.
4. **Print-intelligent.** Evidence remains reachable on paper.
5. **Machine-readable.** The structured CV travels inside the file, so parsing is exact rather than inferred.
6. **Light.** Evidence is referenced by URL, not embedded. Files stay email-safe.
7. **Long-lived.** An `.icv` written today must remain readable in twenty years. That is why the container is PDF and the metadata is plain JSON.
8. **Creatives first, universal by design.** A text-only CV with no evidence is a valid `.icv`.

---

## Conformance

The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT** and **MAY** in this document are to be interpreted as described in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174), when they appear in capitals.

---

## File format

### Identification

| Field | Value |
|---|---|
| Extension | `.icv` |
| Media type | `application/vnd.icv` |
| Container | PDF, ISO 32000-1 (PDF 1.7) or later |
| Encoding | Binary |

Writers **MUST** emit PDF 1.7 or later. Writers **MAY** emit PDF 2.0 (ISO 32000-2). Readers **MUST** accept both.

### Structure

An `.icv` file is a PDF containing three things:

1. **The rendered CV** — text, layout, hyperlinks and QR codes. This is what a generic PDF reader displays.
2. **The ICV header marker** — a comment in the PDF header that identifies the file as an ICV document.
3. **The ICV metadata** — a JSON document carrying the structured CV and its evidence references.

### The header marker

Every PDF begins with the same bytes, so an `.icv` file cannot be distinguished from any other PDF by its header alone. Conforming writers therefore **MUST** emit an ICV marker comment as a third line of the PDF header:

```
%PDF-1.7
%<E2><E3><CF><D3>      <- the conventional binary-content comment
%ICV-1.0               <- required by this specification
```

The marker is a PDF comment. Every conforming PDF reader ignores it, and it is invisible on screen and in print. Its only purpose is detection.

The marker takes the form `%ICV-<major>.<minor>`, matching the major and minor version of `schema_version`.

### The metadata

The ICV metadata **MUST** be stored as a PDF embedded file (an attachment) with:

- **Filename:** `icv.json`
- **Subtype:** `application/json`
- **Content:** a single UTF-8 encoded JSON document conforming to [the ICV schema](schema/icv-1.0.0.schema.json)

Writers **MUST NOT** embed more than one `icv.json`. If a document contains more than one, readers **MUST** use the first and **SHOULD** report the file as non-conforming.

An embedded file was chosen over a custom catalog key because every mainstream PDF library can write one, and because the metadata can be recovered with ordinary tooling:

```bash
pdfdetach -savefile icv.json -o cv.json resume.icv
```

### Detection

A reader determines that a file is an ICV document by checking, in order:

1. The first five octets are `%PDF-`.
2. The octets `%ICV-` appear within the first 1024 octets.
3. An embedded file named `icv.json` is present and parses as JSON conforming to the schema.

A file that satisfies 1 but not 2 and 3 is an ordinary PDF and **MUST** be treated as such.

Readers **MUST NOT** rely on the `.icv` file extension or on a declared media type alone. Generic handlers will usually report `.icv` files as `application/pdf`, because at the byte level that is exactly what they are.

### Magic number

```
25 50 44 46 2D   ("%PDF-")  at offset 0
25 49 43 56 2D   ("%ICV-")  within the first 1024 octets
```

---

## Rendering rules

### Links

Evidence is referenced by URL and is never embedded in the file.

- Writers **SHOULD** use `https` URLs for all evidence.
- Readers **MUST NOT** retrieve a referenced resource without an explicit user action. Automatic retrieval discloses the reader's IP address, user agent and reading time to a server chosen by the document's author.
- Readers **SHOULD** display the origin they are about to contact before contacting it.
- Readers **MUST NOT** automatically open URLs using a scheme other than `https`.

### QR codes

A QR code's destination is not human-readable, and the person scanning it usually does so on a personal device outside the protections of the document viewer. ICV therefore constrains how QR codes may be produced:

- Renderers **MUST** generate QR codes only from `url` values present in the metadata. Never from arbitrary text.
- Renderers **MUST** generate QR codes only from `https` URLs.
- Renderers **MUST** print the destination URL in human-readable text adjacent to every QR code, so a reader can see where it leads before scanning.
- Renderers **SHOULD** place each QR code beside the entry whose evidence it refers to, not in a single block at the end.

### Round-tripping

An `.icv` file opened and re-saved by a PDF tool that is not ICV-aware **may lose its embedded metadata**. The result is still a valid and readable PDF, but it is no longer a conforming `.icv` file.

This is a property of the PDF container, not a defect that the specification can remove. Writers should treat files edited in third-party tools as untrusted for round-tripping, and validators **MUST** report metadata loss. Text edits made in a generic PDF editor will not be reflected in the embedded metadata, which will then disagree with the visible document.

---

## Metadata schema

The full schema is specified in [ADR-001](docs/decisions/ADR-001-json-schema.md) and published as a machine-readable JSON Schema at [`schema/icv-1.0.0.schema.json`](schema/icv-1.0.0.schema.json).

Minimal valid example:

```json
{
  "schema_version": "1.0.0",
  "personal": {
    "name": "Jordan Chen",
    "email": "jordan@example.com"
  },
  "experience": [
    {
      "id": "exp_001",
      "role": "Senior Designer",
      "company": "Studio Lab",
      "start_date": "2022-03",
      "current": true,
      "date_display": "2022 – Present",
      "evidence": [
        {
          "id": "ev_001",
          "title": "Design System Case Study",
          "url": "https://portfolio.example/case-study",
          "evidence_type": "case_study",
          "alt_text": "Component library documentation for twelve products",
          "print_qr": true
        }
      ]
    }
  ]
}
```

Dates are structured rather than free text. `start_date` and `end_date` are ISO 8601 calendar dates at any precision (`2022`, `2022-03`, `2022-03-14`); `date_display` carries whatever the rendered document shows. Machines read the first two. Humans read the third.

---

## Security and privacy

ICV documents carry personal data by design and reference resources controlled by their author. Implementers **MUST** read [SECURITY.md](SECURITY.md) before building a reader.

In brief: ICV adds no executable content, but the PDF container can carry some, and conforming readers must disable it. Evidence URLs and QR codes are author-controlled and must be treated as untrusted. Readers must not fetch remote resources without user action.

---

## What ICV does not claim

Stated plainly, because a format that is vague about this invites misuse:

- ICV provides **no authentication**. The format makes no claim that a document's subject authored it.
- ICV provides **no integrity service** of its own. Documents **MAY** carry PDF digital signatures where provenance matters. A signature covers the document, not the content at the far end of its links, which can change afterwards.
- ICV makes **no claim that the assertions in a document are true**, or that referenced work is the subject's own.

Recipients **MUST NOT** treat an `.icv` file as evidence of identity.

---

## Roadmap

| Version | Scope |
|---|---|
| 1.0.0 | Specification published. Media type registration submitted. |
| 1.1.0 | Reference implementation (Python, JavaScript) and validator |
| 1.2.0 | Print and QR layout templates |
| 1.3.0 | Accessibility profile: tagged PDF requirements, alt text conformance |
| 2.0.0 | Under consideration: optional embedded evidence, encrypted private links |

Within 1.x, changes are additive only. A 1.0 reader will read any 1.x file.

---

## Relationship to existing work

ICV is not the first structured CV format, and says so openly.

- **[JSON Resume](https://jsonresume.org)** — an open resume schema since 2014. ICV's field names map closely to it; a converter is planned. JSON Resume solves the data problem but produces a file no hiring manager can open without a renderer.
- **Europass** — the EU's CV standard, which also embeds structured data inside a PDF. The closest prior art to ICV architecturally. Europass targets cross-border employment mobility and prescribes a layout; ICV targets portfolio evidence and prescribes none.
- **HR Open Standards** — resume exchange between recruitment systems, aimed at system-to-system transfer rather than at a document a person sends.

What ICV adds: evidence bound to the individual entry rather than to the person, a print path that survives, and no platform requirement for either side.

---

## Contributing

| Area | How to help |
|---|---|
| Specification | Review the schema. Open an issue for edge cases it cannot express. |
| Reference implementation | Build an ICV reader or writer in Python, JavaScript or Rust. |
| Validator | A conformance checker for the header marker, embedded metadata and schema. |
| Platform integration | Export plugins for Figma, Notion, Webflow. |
| Accessibility | Tagged PDF and screen reader requirements for the 1.3 profile. |
| Documentation | Examples, tutorials, diagrams. |

Start with the [Contribution Guidelines](CONTRIBUTING.md), then open an [issue](https://github.com/koalescestudios/interactive-cv/issues) or a [discussion](https://github.com/koalescestudios/interactive-cv/discussions).

See also the [FAQ](FAQ.md) and [CHANGELOG](CHANGELOG.md).

---

## Acknowledgements

- **PDF (ISO 32000)** — for a container that outlived the company that made it
- **JSON Resume** — for establishing that a CV is data
- **Europass** — for proving the embedded-metadata-in-PDF approach works at scale

## About

Interactive CV was created by [Tarzine Jackson](https://linkedin.com/in/tarzine), founder of [Koalesce Studios](https://koalescestudios.com). It is an open source project, hosted and supported by Koalesce Studios.

**Contact:** hello+icv@koalescestudios.com
