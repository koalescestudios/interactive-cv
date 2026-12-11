"""Conformance tests for the ICV metadata schema.

    pip install jsonschema
    python tests/test_schema.py

Exits non-zero if any case behaves unexpectedly, so it can be wired
straight into CI.
"""

import json
import os
import sys

from jsonschema import Draft202012Validator, FormatChecker

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA_PATH = os.path.join(HERE, "..", "schema", "icv-1.0.0.schema.json")


def evidence(**kw):
    item = {
        "id": "ev_1",
        "title": "Design system case study",
        "url": "https://example.com/case-study",
        "evidence_type": "case_study",
    }
    item.update(kw)
    return item


def experience(**kw):
    item = {"id": "exp_1", "role": "Designer", "company": "Studio Lab"}
    item.update(kw)
    return item


def doc(**kw):
    d = {"schema_version": "1.0.0"}
    d.update(kw)
    return d


# (should_validate, label, document)
CASES = [
    (True, "minimal document", doc()),
    (True, "current role has no end_date",
     doc(experience=[experience(start_date="2022-03", current=True)])),
    (True, "past role has end_date",
     doc(experience=[experience(start_date="2019-06", end_date="2023-02")])),
    (True, "end_date with current explicitly false",
     doc(experience=[experience(end_date="2023-02", current=False)])),
    (True, "year-only date precision",
     doc(experience=[experience(start_date="2019")])),
    (True, "full date precision",
     doc(experience=[experience(start_date="2019-06-01")])),
    (True, "x_ extension field is allowed",
     doc(x_internal_ref={"ats_id": 1})),
    (True, "unrecognised evidence_type is accepted, treated as link",
     doc(portfolio=[evidence(evidence_type="hologram")])),
    (True, "non-https url without a QR code",
     doc(portfolio=[evidence(url="figma://file/123")])),
    (True, "profiles array",
     doc(personal={"name": "Jordan Chen",
                   "profiles": [{"network": "GitHub",
                                 "url": "https://github.com/jordan"}]})),

    (False, "end_date together with current=true",
     doc(experience=[experience(end_date="2023-02", current=True)])),
    (False, "QR code requested on a non-https url",
     doc(portfolio=[evidence(url="figma://file/123", print_qr=True)])),
    (False, "month 13",
     doc(experience=[experience(start_date="2022-13")])),
    (False, "free-text date",
     doc(experience=[experience(start_date="Summer 2022")])),
    (False, "evidence item missing url",
     doc(portfolio=[{"id": "e1", "title": "T", "evidence_type": "link"}])),
    (False, "experience missing company",
     doc(experience=[{"id": "e1", "role": "Designer"}])),
    (False, "id with illegal characters",
     doc(experience=[experience(id="exp 1!")])),
    (False, "unknown field without the x_ prefix",
     doc(nickname="JC")),
    (False, "major version this schema does not implement",
     doc(schema_version="2.0.0")),
    (False, "plaintext http thumbnail",
     doc(portfolio=[evidence(thumbnail_url="http://example.com/t.jpg")])),
    (False, "null in place of an omitted field",
     doc(portfolio=[evidence(thumbnail_url=None)])),
]


def main():
    with open(SCHEMA_PATH, encoding="utf-8") as fh:
        schema = json.load(fh)

    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())

    failures = 0
    for should_validate, label, document in CASES:
        errors = list(validator.iter_errors(document))
        validated = not errors
        if validated != should_validate:
            failures += 1
            wanted = "accept" if should_validate else "reject"
            print("FAIL  %-50s expected schema to %s" % (label, wanted))
            if errors:
                print("      %s" % errors[0].message)
        else:
            print("ok    %s" % label)

    print("\n%d cases, %d failures" % (len(CASES), failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
