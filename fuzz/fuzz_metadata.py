"""Coverage-guided fuzz harness for the repository's metadata files.

This standalone harness exercises the parsing and schema checks behind the
repository's machine-readable metadata: `codemeta.json`,
`ro-crate-metadata.json`, `.zenodo.json`, and `CITATION.cff`. It uses only the
Python standard library plus Atheris (https://github.com/google/atheris) and
never imports or executes research code.

Run it locally (Atheris is not installed by CI):

    python3 -m pip install atheris
    python3 fuzz/fuzz_metadata.py -atheris_runs=10000
"""

import json
import sys

import atheris

MAX_INPUT = 1 << 20  # Ignore inputs larger than 1 MiB.

CODEMETA_KEYS = ("@context", "@type", "name", "license", "author", "codeRepository")
ZENODO_KEYS = ("title", "upload_type", "license", "creators")
CFF_REQUIRED = ("cff-version", "message", "title", "authors")
CFF_LIST_KEYS = ("authors", "contact", "identifiers", "keywords", "references")


def check_codemeta(doc):
    """Validate the CodeMeta top-level shape and required keys."""
    if not isinstance(doc, dict):
        return False
    if "@context" in doc and not isinstance(doc["@context"], (str, dict, list)):
        return False
    if "identifier" in doc and not isinstance(doc["identifier"], (str, list, dict)):
        return False
    if "author" in doc and not isinstance(doc["author"], (dict, list)):
        return False
    return all(doc.get(key) not in (None, "", [], {}) for key in CODEMETA_KEYS)


def check_ro_crate(doc):
    """Validate the RO-Crate shape: @context plus a @graph of entities with @id."""
    if not isinstance(doc, dict) or "@context" not in doc:
        return False
    graph = doc.get("@graph")
    if not isinstance(graph, list):
        return False
    ids = set()
    for entity in graph:
        if not isinstance(entity, dict) or not isinstance(entity.get("@id"), str):
            return False
        ids.add(entity["@id"])
    return "ro-crate-metadata.json" in ids and "./" in ids


def check_zenodo(doc):
    """Validate the Zenodo deposit metadata shape and required keys."""
    if not isinstance(doc, dict):
        return False
    if "creators" in doc:
        creators = doc["creators"]
        if not isinstance(creators, list):
            return False
        if not all(isinstance(c, dict) and isinstance(c.get("name"), str) for c in creators):
            return False
    for key in ("title", "upload_type", "license"):
        if key in doc and not isinstance(doc[key], str):
            return False
    return all(doc.get(key) not in (None, "", [], {}) for key in ZENODO_KEYS)


def check_citation_cff(text):
    """Validate top-level CITATION.cff keys and value types without a YAML parser.

    Only column-zero `key: value` lines are inspected; nested list items and
    continuation lines are skipped. Returns True when every required key is
    present and the inspected values have the expected scalar or list type.
    """
    seen = {}
    current = None
    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw[0] in (" ", "\t"):
            if current in CFF_LIST_KEYS and raw.lstrip().startswith("- "):
                seen[current] = "list"
            continue
        if ":" not in raw:
            return False
        key, _, value = raw.partition(":")
        key = key.strip()
        value = value.strip()
        if not key or " " in key:
            return False
        current = key
        if value in ("", "|", ">", "|-", ">-"):
            seen[key] = "block"
        elif value.startswith("["):
            seen[key] = "list"
        else:
            seen[key] = "scalar"
    if not all(key in seen for key in CFF_REQUIRED):
        return False
    for key in CFF_LIST_KEYS:
        if key in seen and seen[key] not in ("list", "block"):
            return False
    return True


def TestOneInput(data):
    """Feed one fuzz input to each metadata parser and schema check."""
    if len(data) < 2 or len(data) > MAX_INPUT:
        return
    target = data[0] % 4
    try:
        text = data[1:].decode("utf-8")
    except UnicodeDecodeError:
        return
    if target == 3:
        check_citation_cff(text)
        return
    try:
        doc = json.loads(text)
    except (ValueError, RecursionError):
        return
    if target == 0:
        check_codemeta(doc)
    elif target == 1:
        check_ro_crate(doc)
    else:
        check_zenodo(doc)


def main():
    atheris.Setup(sys.argv, TestOneInput)
    atheris.Fuzz()


if __name__ == "__main__":
    main()
