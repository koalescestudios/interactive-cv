# Security and privacy considerations

This document is normative. It is the security analysis referenced by the `application/vnd.icv` media type registration, and implementers are expected to read it before building an ICV reader.

The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT** and **MAY** are to be interpreted as described in RFC 2119 and RFC 8174.

ICV files are PDF documents and inherit the security considerations of [RFC 8118, section 7](https://www.rfc-editor.org/rfc/rfc8118#section-7) in full. What follows is in addition to those.

---

## 1. Active and executable content

The ICV format defines no executable content. Its metadata is declarative data and is never evaluated as code.

The PDF container, however, can carry JavaScript actions, launch actions and embedded files of arbitrary type.

- Writers **MUST NOT** emit JavaScript actions, launch actions or embedded executable content.
- Readers **MUST** disable JavaScript and launch actions when rendering ICV documents.
- Readers **MUST NOT** execute or open embedded files other than `icv.json`.

A file received from a third party may not have been produced by a conforming writer. Readers must enforce these restrictions at render time rather than trusting the producer.

---

## 2. Personal data

ICV documents are curricula vitae and are dense in personal data by design: legal name, postal location, telephone number, email address, employment history, education history, and often a photograph. A single file is usually sufficient to identify and locate a natural person.

Disclosure also reveals that the subject is seeking employment, which is sensitive in itself and may put a current job at risk.

**For writers and authoring tools**

- Include only the contact fields the subject intends to publish. A city is usually sufficient; a street address rarely is.
- Make it easy to produce variants with different levels of contact detail for different recipients.

**For recipients and systems that store ICV files**

- ICV files are personal data under GDPR, UK GDPR, CCPA and comparable regimes. Handle them accordingly.
- Do not place ICV files in publicly reachable or search-indexed storage. A misconfigured bucket of CVs is a breach.
- Apply your normal retention limits. A CV from a rejected applicant should not live forever.

---

## 3. Confidentiality and integrity

ICV provides neither.

- **Confidentiality in transit** must come from the transport: TLS for HTTP, and the usual message-level mechanisms for email.
- **Integrity and provenance**, where needed, come from PDF digital signatures as defined by ISO 32000. ICV neither adds to nor subtracts from that mechanism.

A signature covers the rendered document. It does **not** cover the content at the far end of any referenced link, which the author can change after signing.

---

## 4. Underlying formats

**PDF** — see RFC 8118, section 7.

**JSON** — the considerations of [RFC 8259, section 12](https://www.rfc-editor.org/rfc/rfc8259#section-12) apply. The metadata originates with the document's author and **MUST** be treated as untrusted input.

- Bound document size and nesting depth before parsing.
- Do not use parser implementations that evaluate input as code.
- Apply a consistent, documented rule for duplicate names rather than relying on parser-specific behaviour.
- Treat every string as hostile when rendering. Field values appear in user interfaces and are a cross-site scripting vector in web-based readers.

**Compression** — PDF stream objects are compressed, commonly with Flate. A hostile document can declare streams whose decompressed size is orders of magnitude larger than the file, exhausting memory in a reader. Readers **MUST** bound total decompressed size and abort rather than allocate without limit.

**Container** — PDF can embed files of arbitrary media type. ICV uses one embedded file for its metadata. A reader extracting it **MUST** treat it as untrusted data, **MUST NOT** dispatch any other embedded file to a handler based on its declared type, and **MUST NOT** write embedded content to the filesystem without explicit user action.

---

## 5. Referenced links

This is the consideration most specific to ICV, because evidence is referenced rather than embedded.

### 5.1 Remote retrieval discloses the reader

Rendering an ICV document fully requires retrieving resources from servers chosen by the document's author. Retrieval discloses the reader's IP address, user agent and reading time to those servers.

The author is typically a job applicant and the reader a prospective employer. This amounts to a read receipt on a hiring process, and it is a meaningful privacy exposure for the reader, who did not opt into it.

- Readers **MUST NOT** retrieve referenced resources automatically.
- Retrieval **MUST** follow an explicit user action.
- Readers **SHOULD** display the origin they are about to contact before contacting it.

This is a deliberate constraint on the format's own convenience. It is not negotiable in a conforming reader.

### 5.2 Server-side retrieval is a request forgery vector

Implementations that process ICV documents on a server, such as applicant tracking systems, **MUST** treat referenced URIs as attacker-controlled.

- Restrict retrieval to the `https` scheme.
- Resolve and check addresses before connecting; refuse private, loopback and link-local ranges.
- Re-check after redirects. A permitted host can redirect to an internal one.
- Apply timeouts and response size limits.

Without this, an ICV file is a way for anyone who can send you a CV to make requests from inside your trust boundary.

### 5.3 QR codes

QR codes are printed beside work entries so that paper copies remain actionable. They carry a distinct risk.

A QR code's destination is not human-readable, and the person scanning it typically uses a personal mobile device, outside whatever protections the document viewer provides. An otherwise unremarkable CV is therefore an effective delivery vehicle for hostile links, aimed at a reader who has every reason to scan.

- Renderers **MUST** generate QR codes only from `url` values present in the metadata, never from arbitrary text.
- Renderers **MUST** generate QR codes only from `https` URLs.
- Renderers **MUST** print the destination URL in human-readable text adjacent to every QR code.

The last rule is what makes the others meaningful: it lets a person decide whether to scan before scanning.

### 5.4 Link targets are mutable

The target of any link or QR code remains under the author's control and may be changed after the document has been sent. Content shown to a reader today is not necessarily the content shown to a reader last week. Recipients who need a fixed record should capture the referenced material at the time of review.

---

## 6. Metadata and visible document can disagree

An ICV file carries the CV twice: once rendered for people, once structured for machines. A document edited in a PDF tool that is not ICV-aware will have its visible text changed while its metadata is unchanged, or will lose the metadata entirely.

Software that relies on the metadata — an applicant tracking system, for instance — is therefore reading a copy that **MAY** not match what a human reviewer sees on screen. This is a route to misrepresentation, deliberate or accidental.

- Validators **MUST** report metadata loss.
- Systems making decisions from ICV metadata **SHOULD** surface the rendered document alongside it rather than treating the metadata as authoritative.

---

## 7. What ICV does not claim

ICV makes **no claim** that the assertions in a document are true, that the subject authored it, or that referenced work is the subject's own. Recipients **MUST NOT** treat an ICV file as evidence of identity.

---

## Reporting a vulnerability

Report security issues in the specification or in Koalesce Studios' reference implementations to **hello+icv@koalescestudios.com**.

Please do not open a public issue for a vulnerability in the first instance. We aim to acknowledge reports within 5 working days and to agree a disclosure timeline with the reporter.