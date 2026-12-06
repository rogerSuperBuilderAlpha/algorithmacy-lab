#!/usr/bin/env python3
"""Fetch records and open copies for the model-paper search with the library's fetch.py. Run with -I.

  python3 -I tools/fetch_ms.py [fetch.py arguments] DOI [DOI ...]

It is the library tool unchanged, pointed at this run's folders: copies go to
~/iit-playground/dxd_animation_local/pdfs/model_search/<key>/ and the log to model_search/FETCH_LOG.tsv, so
the library's own FETCH_LOG.tsv is not touched.
"""
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "library", "tools"))
import fetch  # noqa: E402

fetch.PDF_ROOT = os.path.expanduser("~/iit-playground/dxd_animation_local/pdfs/model_search")
fetch.LOG_PATH = os.path.join(HERE, "FETCH_LOG.tsv")
# The library tool names its project in the client string; this run sends a generic one.
fetch.API_HEADERS["User-Agent"] = "lit-search/1.0"
fetch.CSL_HEADERS["User-Agent"] = "lit-search/1.0"

if __name__ == "__main__":
    sys.exit(fetch.main(sys.argv[1:]))
