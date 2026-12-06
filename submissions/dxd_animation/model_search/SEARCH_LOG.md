# Search log: model-paper search

Every query of the run, with its date, source and count. The full returns are in
`~/iit-playground/dxd_animation_local/model_search/raw/<channel>/`, one file a query, and each channel's
`_log.tsv` there holds its filter strings. They stay outside the repository because they hold publishers'
abstracts.

## Before the spec was frozen (6 Dec 2026, OpenAlex, planning)

| What | Query | Result |
|---|---|---|
| Control records | title search for nine known papers, one request each | 9 of 9 found; citation counts in SPEC §4 |
| Pilot, bare phrase | title "lessons from", ≥ 150 citations, articles and reviews | 2,300 works; the top eight are biomedical or general |
| Pilot, phrase with fence | title "lessons from" and abstract (design OR designers OR designing) AND (practice OR practitioners OR craft) | 65 works; none of the top twelve carries a craft to another field |
| Pilot, craft in title | title "jazz" and abstract (lessons OR implications OR metaphor), ≥ 150 citations | 8 works; 5 on target, control 1 among them |
| Pilot, loose craft words | title (magic OR magicians OR conjuring) AND (design OR interface OR science OR lessons), ≥ 100 citations | 37 works; the top eight are off target ("magic lenses", "magic bullets") |
| Control abstracts | `_controls/records.tsv` in the raw folder: the nine DOIs in one request | 9 records; 7 abstracts |

The pilots shaped the channels (SPEC §5): a craft named in the title is sharp, and a bare phrase is not.
