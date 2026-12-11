# ADR-001: JSON schema structure for .icv

**Date:** 2026-06-14
**Revised:** 2026-12-10
**Status:** Accepted (v1.0.0)
**Decision makers:** Tarzine Jackson (Koalesce Studios) + community
**Drivers:** Portability, print intelligence, machine readability, extensibility

---

## Context

The `.icv` metadata object must:

1. Represent a CV in machine-readable form
2. Bind portfolio evidence to a specific experience or education entry
3. Carry enough information to generate QR codes for print
4. Be safely extensible without colliding with future official fields
5. Be simple enough that a developer can implement a writer in an afternoon

The format's main technical advantage over a conventional PDF CV is that software reads the data instead of inferring it from a page layout. That advantage is lost if the data is not actually structured, which is the main change in this revision.

---

## Decisions

### D1. Dates are structured, with a separate display string

**Superseded:** a single free-text `dates` field (`"2022–Present"`).

Free text defeats the purpose of embedding data. A parser cannot sort, compute tenure, or compare entries against a date range. It is also the field most likely to be written inconsistently across documents.

Each entry carries:

| Field | Purpose |
|---|---|
| `start_date` | ISO 8601 calendar date, reduced precision allowed |
| `end_date` | Same. Omitted when `current` is true |
| `current` | Boolean. True for an ongoing role or course of study |
| `date_display` | Optional. Exactly what the rendered document shows |

`date_display` keeps the flexibility the free-text field provided — "Summer 2022", "2022 – Present", "Spring term" — without the machine-readable side paying for it. Renderers **SHOULD** use `date_display` when present and derive a string from the structured fields otherwise.

Reduced precision is explicitly allowed. `2022`, `2022-03` and `2022-03-14` are all valid. Most people do not remember the day they started a job, and a schema that demands one invites fabricated precision.

### D2. `media_type` is renamed `evidence_type`

**Superseded:** `media_type`.

"Media type" is the formal name for `application/vnd.icv` and everything else in the IANA registry. Using the same term for an unrelated controlled vocabulary inside a document about registering a media type is a guaranteed source of confusion, in code and in conversation.

Controlled vocabulary: `image`, `video`, `audio`, `case_study`, `prototype`, `document`, `gallery`, `link`.

Unrecognised values **MUST** be treated as `link` rather than rejected, so the vocabulary can grow without breaking older readers.

### D3. `portfolio_links` is renamed `evidence`, and items carry an `id`

**Superseded:** `portfolio_links` without identifiers.

The previous schema declared that QR code mappings live in the metadata but provided nothing to map *to*. Without a stable identifier there is no way to say which rendered QR code corresponds to which reference, which a validator needs and a renderer needs.

Every evidence item carries an `id`, unique within the document.

`root_portfolio` becomes `portfolio`: evidence not tied to any single entry.

### D4. Only `https` URLs may be auto-opened or turned into QR codes

**Superseded:** unrestricted schemes, with `figma://` given as an example.

Two reasons, one security and one practical.

A QR code encoding a custom scheme is scanned by a phone camera that will either ignore it or hand it to an arbitrary registered handler — outside whatever protections the document viewer offers. Printing a machine-readable link to a non-web scheme beside an employment claim is an attractive delivery route for hostile links.

Practically, custom schemes do not work for most readers anyway. Figma, Notion and the rest all expose `https` URLs that resolve to the same resource.

Non-`https` URLs **MAY** appear in `url`. Readers **MUST NOT** auto-open them, and renderers **MUST NOT** encode them into QR codes.

### D5. `qr_fallback_text` becomes optional `qr_caption`

**Superseded:** text required whenever `print_qr` is true.

The specification requires renderers to print the destination URL in readable text beside every QR code. That requirement already covers the case the mandatory fallback text was there to serve, so making a caption compulsory as well produces redundant clutter. It becomes an optional human-friendly label.

### D6. Alt text is a first-class field

Accessibility was scheduled for a later version. Alt text is the one piece that cannot be retrofitted, because it has to be authored by the person who knows what the work shows. Adding the field later means every document written before then is permanently without it.

`alt_text` is **RECOMMENDED** on every evidence item and on every thumbnail.

### D7. Extension fields use an `x_` prefix

**Superseded:** "additional fields are allowed but ignored by strict validators."

Unreserved extension fields collide with official fields added later, and the collision surfaces as silent data corruption. All names not beginning with `x_` are reserved to this specification. Implementations **MUST** ignore unrecognised `x_` fields and **SHOULD** preserve them when rewriting a document.

### D8. Minimal required fields, with ids mandatory

`schema_version` is the only required top-level field, so a near-empty document is valid. Within an entry, `id` is required, plus the fields without which the entry means nothing (`role` and `company`; `degree` and `institution`; `title` and `url`).

### D9. Forward compatibility rule

A reader encountering a `schema_version` with a **major** version it does not implement **MUST** refuse to interpret the metadata and **SHOULD** fall back to presenting the document as an ordinary PDF.

A reader encountering a higher **minor** version **MUST** process the fields it recognises and ignore the rest. This is what makes "1.x is additive only" enforceable rather than aspirational.

---

## Schema v1.0.0

### Top level

| Field | Type | Required | Description |
|---|---|---|---|
| `schema_version` | string | **Yes** | Semantic version of this schema. `"1.0.0"` |
| `lang` | string | No | BCP 47 language tag for the document, e.g. `"en"`, `"pt-BR"` |
| `generator` | string | No | Name and version of the writing tool |
| `personal` | object | No | Contact and identity information |
| `summary` | string | No | Short professional summary |
| `experience` | array | No | Work history |
| `education` | array | No | Academic history |
| `skills` | array | No | Competencies |
| `portfolio` | array | No | Evidence not tied to a specific entry |

### `personal`

| Field | Type | Description |
|---|---|---|
| `name` | string | Full name |
| `title` | string | Current role or headline |
| `email` | string | Contact email |
| `phone` | string | Contact telephone, E.164 recommended |
| `location` | string | City, region or country |
| `website` | string | Personal site |
| `profiles` | array | Named profile links, see below |

`profiles` replaces the fixed `linkedin` and `github` fields, which would have required a schema change for every new platform:

```json
"profiles": [
  { "network": "LinkedIn", "url": "https://linkedin.com/in/jordan" },
  { "network": "GitHub",   "url": "https://github.com/jordan" }
]
```

Writers **SHOULD** include only the contact fields the subject intends to publish. This object is the most sensitive part of the document; see SECURITY.md.

### `experience` item

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | **Yes** | Unique within the document. `^[A-Za-z0-9_-]{1,64}$` |
| `role` | string | **Yes** | Job title |
| `company` | string | **Yes** | Employer |
| `location` | string | No | Where the work was done |
| `start_date` | string | No | ISO 8601, reduced precision allowed |
| `end_date` | string | No | ISO 8601. Omit when `current` is true |
| `current` | boolean | No | Default false |
| `date_display` | string | No | As shown in the rendered document |
| `description` | string | No | Primary responsibilities |
| `achievements` | array | No | Strings |
| `evidence` | array | No | Evidence items attached to this role |

### `education` item

Same shape, with `degree` and `institution` required in place of `role` and `company`.

### `evidence` item

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | **Yes** | Unique within the document |
| `title` | string | **Yes** | Display title |
| `url` | string | **Yes** | Absolute URI. `https` strongly recommended |
| `evidence_type` | string | **Yes** | See D2 |
| `alt_text` | string | Recommended | Description for non-visual access |
| `thumbnail_url` | string | No | Preview image, `https` only |
| `thumbnail_alt` | string | No | Description of the thumbnail |
| `print_qr` | boolean | No | Generate a QR code in print. Default false |
| `qr_caption` | string | No | Optional label beside the code |

Omit optional fields rather than setting them to `null`.

### `skills`

An array of strings in 1.0.

Objects carrying proficiency and category were considered and deferred. Self-reported proficiency levels are weakly meaningful and would have to be a controlled vocabulary to be comparable, which is a larger design question than 1.0 should settle. A future `skills_detail` array can carry structure additively.

---

## Minimal valid example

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
      "role": "Designer",
      "company": "Studio Lab",
      "start_date": "2022-03",
      "current": true,
      "evidence": [
        {
          "id": "ev_001",
          "title": "Design system case study",
          "url": "https://example.com/case-study",
          "evidence_type": "case_study",
          "alt_text": "Component library documentation covering twelve products",
          "print_qr": true
        }
      ]
    }
  ]
}
```

---

## Consequences

**Breaking.** Every field change above breaks the 0.1.0 draft. This is acceptable and deliberate: 0.1.0 was never published, has no implementations, and no files exist in the wild. This is the last opportunity to make these changes for free.

**Mapping to JSON Resume.** ICV uses `snake_case`; JSON Resume uses `camelCase`. Field semantics align closely enough that a converter is mechanical, and both use ISO 8601 dates now that D1 is in place. The converter is a 1.1 deliverable.

**Validator obligations.** A conforming validator must check the header marker, the embedded file, schema conformance, `id` uniqueness, that `end_date` is not earlier than `start_date`, and that no `print_qr` item carries a non-`https` URL.
