# Changelog

All notable changes to the Interactive CV (`.icv`) specification are recorded here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the specification follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Within a major version, changes to the metadata schema are additive only: a 1.0 reader will read any 1.x file.

---

## [1.0.0] — 2026-12-11

First published version. The specification is stable and the media type registration has been submitted.

Version 0.1.0 was a working draft that was never published, had no implementations and produced no files. Everything below is therefore described against that draft for the record, but nothing in the wild is affected.

### Added

- **ICV header marker.** Conforming writers must emit `%ICV-<major>.<minor>` as a comment in the PDF header. Without it an `.icv` file is indistinguishable from any other PDF, which left the format with no detection signature and no registrable magic number.
- **PDF binding.** The metadata location is now specified: a PDF embedded file named `icv.json`, subtype `application/json`. Recoverable with ordinary tooling (`pdfdetach`).
- **Detection algorithm.** Ordered checks a reader performs to decide whether a file is an ICV document, and the requirement not to rely on file extension or declared media type alone.
- **Conformance language.** RFC 2119 and RFC 8174 keywords throughout.
- **Rendering rules** for links and QR codes, including the requirement to print a QR code's destination URL in human-readable text beside it.
- **Structured dates.** `start_date`, `end_date`, `current` and `date_display` on experience and education entries.
- **`id` on evidence items**, so QR codes have a stable target to map to.
- **`alt_text` and `thumbnail_alt`** for non-visual access.
- **Top-level `lang` and `generator`.**
- **`profiles` array** on `personal`.
- **Extension namespace.** Field names beginning `x_` are available for extensions; all other names are reserved.
- **Forward compatibility rule.** An unknown major version falls back to plain PDF; an unknown minor version ignores unrecognised fields.
- **Machine-readable JSON Schema** at `schema/icv-1.0.0.schema.json`, with a conformance test suite.
- **SECURITY.md**, the normative security and privacy analysis referenced by the media type registration.

### Changed

- **Media type** is `application/vnd.icv`, not `application/icv`. The standards tree requires IESG approval or publication by a recognised standards body; the vendor tree is the correct and available path.
- **Container baseline** is ISO 32000-1 (PDF 1.7) rather than ISO 32000-2 (PDF 2.0). PDF 2.0 remains acceptable. A 1.7 baseline is what "opens anywhere" actually requires.
- `media_type` renamed **`evidence_type`**, to stop colliding with the IANA sense of "media type".
- `portfolio_links` renamed **`evidence`**; `root_portfolio` renamed **`portfolio`**.
- `qr_fallback_text` renamed **`qr_caption`** and is now optional, since renderers must print the destination URL regardless.
- Auto-opening and QR generation are **restricted to `https` URLs**. Other schemes may appear in `url` but must not be auto-opened or encoded into a QR code.

### Removed

- **Free-text `dates`.** Replaced by structured fields. A string like `"2022–Present"` cannot be sorted, filtered or used to compute tenure, which defeated the purpose of embedding data at all.
- **Fixed `linkedin` and `github` fields.** Replaced by `profiles`, so a new platform does not require a schema revision.
- **The claim that `.icv` files can be edited in Acrobat, Word or Preview without breaking the schema.** This is not true of the PDF container: a non-ICV-aware editor may drop the embedded metadata or leave it disagreeing with the visible document. The round-tripping section documents the real behaviour.

### Security

- Readers must not retrieve referenced resources without explicit user action. Automatic retrieval discloses the reader's IP address, user agent and reading time to a server chosen by the document's author.
- Server-side processors must treat evidence URLs as attacker-controlled, restricting retrieval to `https` and to publicly routable addresses.
- Writers must not emit JavaScript or launch actions; readers must disable them at render time.
- QR codes may be generated only from `https` URLs present in the metadata, never from arbitrary text.

---

## [0.1.0] — 2026-06-14 (unreleased draft)

Initial working draft. Never published; no implementations; superseded by 1.0.0.
