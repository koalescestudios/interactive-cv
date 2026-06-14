# Frequently Asked Questions — .icv Format

## General

### Is this just a PDF with extra steps?

Yes, intentionally. PDF is ubiquitous, well-understood, and future-proof. We add a thin layer of structure (embedded JSON) and print intelligence (QR codes). This means `.icv` files open anywhere today.

### Why not use JSON Resume, Schema.org, or HR-XML?

Those are data standards, not file formats. They don't solve portability, printing, or embedded visual media. `.icv` can *include* those schemas inside the JSON metadata.

### Can I embed video or audio directly in the .icv file?

No — not in v1.0. Media remains linked. This keeps files lightweight and email-safe. QR codes provide offline/print access.

### Will this work with Applicant Tracking Systems (ATS)?

We need community help here. ATS parsers expect plain text. We will publish best practices for generating an ATS-friendly plain text layer inside the PDF.

### Do I need special software to open an .icv file?

No. Any PDF viewer (Adobe Acrobat, Preview, Chrome, Edge) will open it as a normal document. To get the full interactive experience, you'll need an .icv-aware platform (coming soon).

---

## Technical

### What's under the hood?

A standard PDF (ISO 32000-2) with:

- Embedded JSON metadata in a PDF document-level dictionary
- Visible links and QR codes in the PDF content stream

### How do I edit an .icv file?

- **Simple text edits** → Open in Adobe Acrobat, Microsoft Word, or Preview. Edit normally.
- **Preserving the .icv schema** → Re-save as PDF. The JSON metadata should persist. Some editors may strip metadata — we are researching solutions.

### Can I convert .icv back to plain PDF?

Yes. Simply rename `.icv` to `.pdf`. You lose the structured metadata but keep the visible content.

### Is the JSON schema stable?

Not yet. v0.1.0 is a draft for community feedback. v1.0.0 will be locked.

---

## Community & Governance

### Who owns the .icv specification?

The community, via an open source foundation (TBD). No single company. Koalesce Studios is the initial steward.

### Can I build commercial software that reads/writes .icv files?

Yes. The spec is MIT licensed. No royalties, no permission needed.

### How do I propose a major change?

Open a GitHub Discussion. If there's consensus, submit a pull request with an ADR (Architectural Decision Record).

---

## Future

### Will there be encryption / private portfolio links?

Planned for v1.1 or v2.0. We need community input on security and authentication.

### Will there be a validator?

Yes — reference implementation will include a validator.

### Can I use .icv for non-creative professions?

Yes. The format supports traditional text-only CVs. The "creative" positioning is a focus, not a limitation.

---

**Still have questions?** Open an issue at `https://github.com/koalescestudios/interactive-cv/issues`
