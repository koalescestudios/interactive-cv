# ADR-001: JSON Schema Structure for .icv

**Date:** 2026-06-14  
**Status:** Draft (v0.1.0)  
**Decision Makers:** Tarzine Jackson (Koalesce Studios) + Community  
**Drivers:** Portability, print intelligence, extensibility, creative professional needs

---

## Context

The `.icv` file format requires embedded JSON metadata that:

1. Represents a human CV/resume in machine-readable form
2. Maps portfolio evidence to specific work experiences
3. Supports QR code generation for print fallback
4. Is extensible for future needs (encryption, accessibility, etc.)
5. Is simple enough for developers to implement

---

## Decision

Use the JSON schema defined below as v0.1.0.

### Core Principles

| Principle | Implementation |
|-----------|----------------|
| Minimal required fields | Only `schema_version` is required. Everything else optional. |
| Unique IDs | Every `experience` and `education` entry has an `id` for linking. |
| Extensibility | Additional fields are allowed but ignored by strict validators. |
| Human-readable | Field names are plain English (not abbreviated). |
| Print-aware | Every `portfolio_link` can specify `print_qr` and `qr_fallback_text`. |

---

## Full Schema (v0.1.0)

### Top-Level Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `schema_version` | string | **Yes** | Must be "0.1.0" for this version |
| `personal` | object | No | Contact and identity information |
| `summary` | string | No | Short professional bio or headline |
| `experience` | array | No | Work history entries |
| `education` | array | No | Academic history entries |
| `skills` | array | No | List of competencies |
| `root_portfolio` | array | No | Standalone portfolio items not tied to experience |

### `personal` Object

| Field | Type | Description |
|-------|------|-------------|
| `name` | string | Full name |
| `title` | string | Current role or headline |
| `email` | string | Contact email |
| `phone` | string | Contact phone |
| `location` | string | City, state, or region |
| `website` | string | Personal portfolio URL |
| `linkedin` | string | LinkedIn profile URL |
| `github` | string | GitHub profile URL |

### `experience` Array Item

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | string | **Yes** | Unique identifier (e.g., "exp_001") |
| `role` | string | **Yes** | Job title |
| `company` | string | **Yes** | Employer name |
| `location` | string | No | Job location |
| `dates` | string | No | Date range (free text) |
| `description` | string | No | Primary responsibilities |
| `achievements` | array | No | Bullet points of key accomplishments |
| `portfolio_links` | array | No | Evidence attached to this role |

### `education` Array Item

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | string | **Yes** | Unique identifier (e.g., "edu_001") |
| `degree` | string | **Yes** | Degree or certification name |
| `institution` | string | **Yes** | School or organization name |
| `location` | string | No | Institution location |
| `dates` | string | No | Date range (free text) |
| `portfolio_links` | array | No | Evidence attached to this education |

### `portfolio_links` Array Item

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `title` | string | **Yes** | Display title for the link |
| `url` | string | **Yes** | Full URL (http, https, figma://, etc.) |
| `media_type` | string | **Yes** | Controlled vocabulary: `image`, `video`, `audio`, `figma`, `case_study`, `link`, `pdf`, `gallery` |
| `thumbnail_url` | string | No | Preview image URL |
| `print_qr` | boolean | No | If true, generates QR code on print (default: false) |
| `qr_fallback_text` | string | Conditional | Required if `print_qr: true`. Text to display near QR code. |

### `skills` Array

Simple list of strings. Example: `["Figma", "Python", "Project Management"]`

### `root_portfolio` Array

Same structure as `portfolio_links` above. Used for standalone work not tied to a specific job or degree.

---

## Minimal Valid Example

```json
{
  "schema_version": "0.1.0",
  "personal": {
    "name": "Jordan Chen",
    "email": "jordan@example.com"
  },
  "experience": [
    {
      "id": "exp_001",
      "role": "Designer",
      "company": "Studio Lab",
      "portfolio_links": [
        {
          "title": "Portfolio",
          "url": "https://example.com",
          "media_type": "link",
          "print_qr": true,
          "qr_fallback_text": "Scan to view portfolio"
        }
      ]
    }
  ]
}
