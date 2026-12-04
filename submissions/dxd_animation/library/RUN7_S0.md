# Run 7 (`dxda-lib-2026-12e`), S0: owed list and duplicate check

Lead (Claude Opus 5.5), 2026-12-04. Registry rebuilt with `tools/build_registry.py` today. Each named work from the
4 Dec gap list (plan: `~/.claude/plans/agile-prancing-flamingo-…md`) is matched by title or author pattern against
`registry.tsv`. Rule for run 7: a work held **full_text** in another lab library with verbatim loci is a
**pointer** (POINTERS.md, run 7), and any sentence the papers take from it is checked by the lead against that
library's copy; a work held at metadata, abstract or partial depth, or not held, is a **card or upgrade** here.
Topics with no named work are searched in S2. Already carded here and uncited (pointers only):
`dogruel2021development`, `zarouali2021recommended`, `cotter2022practical`, `klein2007flexecution`,
`kim2026discoverllm`, `ruddell2008from`, `stanton2006distributed`, `abdollahpouri2020multistakeholder`.

Depth upgrades here: `thomas1981illusion`, `silvio2019puppets`, `silvio2010animation`, `norman1986cognitive`,
`lamarre2009anime`, plus `zacks2009` (Spaces note, not a card; copy in `~/phd1750-litreview/texts/`).

## Registry matches (pattern match; "—" = not held anywhere)

| facet | work | key | library | depth |
|---|---|---|---|---|
| F23 | Rayner et al. 2016 speed reading | — | — | — |
| F23 | Masson 1983 RSVP | — | — | — |
| F23 | Kang & Muter 1989 scrolling | — | — | — |
| F23 | Tversky Morrison Betrancourt 2002 | — | — | — |
| F23 | Berney & Betrancourt 2016 | — | — | — |
| F23 | Spanjers 2012 segmenting | — | — | — |
| F23 | Zacks Speer Reynolds 2009 reading | zacks2009 | spaces |  |
| F23 | Ford Forlizzi Ishizaki 1997 kinetic type | — | — | — |
| F23 | position bias ranked lists | — | — | — |
| F24 | Mathur 2019 dark patterns | mathur2019 | research | full_text |
| F24 | Mathur 2019 dark patterns | mathuretal2019 | research |  |
| F24 | Mathur 2019 dark patterns | mathurkshirsagar2021 | research | abstract_only |
| F24 | Mathur 2019 dark patterns | mathur2019dark | dxdfound | full_text |
| F24 | Ben-Shahar & Schneider 2014 | benshahar2011failure | dxdfound | full_text |
| F24 | Bernheim & Whinston 1986 | bernheimwhinston1986 | research | abstract_only |
| F24 | Inderst & Ottaviani 2012 | — | — | — |
| F24 | Kellogg 2020 algorithms at work | adamsprassl2022algorithms | research | abstract_only |
| F24 | Kellogg 2020 algorithms at work | kellogg2020 | research | full_text |
| F24 | Kellogg 2020 algorithms at work | kellogg2020algorithms | monograph | full_text |
| F24 | Kellogg 2020 algorithms at work | kellogg2020algorithms | dxdfound | full_text |
| F24 | Rahman 2021 invisible cage | rahman2021 | research | full_text |
| F24 | Rahman 2021 invisible cage | rahman2021invisible | monograph | full_text |
| F24 | Rahman 2021 invisible cage | rahman2019invisible | dxdfound | partial: |
| F24 | Rahman 2021 invisible cage | rahman2021 | lima | full_text |
| F24 | Jarrahi & Sutherland 2019 | jarrahietal2020 | research | abstract_only |
| F24 | Jarrahi & Sutherland 2019 | jarrahisutherland2019 | research | abstract_plus_reviews |
| F24 | Jarrahi & Sutherland 2019 | jarrahi2019algorithmic | monograph | full_text |
| F24 | Jarrahi & Sutherland 2019 | jarrahi2021algorithmic | monograph | full_text |
| F25 | Sarter & Woods 1995 | sarterwoods1995 | designeth | abstract_only |
| F25 | Lee & See 2004 | lee2004trust; leesee2004 | dxdfound; designeth | full_text (corrected at S1: S0's title pattern missed it) |
| F25 | Endsley 1995 | — | — | — |
| F25 | Wickens MRT 2002 | — | — | — |
| F25 | Wickens SEEV | — | — | — |
| F25 | Parasuraman Sheridan Wickens 2000 | parasuraman2000types | dxdfound | full_text |
| F25 | Parasuraman Sheridan Wickens 2000 | parasuraman2000 | designeth | full_text |
| F25 | Vicente & Rasmussen 1992 | vicente1992ecological | dxdfound | full_text |
| F25 | Green & Swets SDT | — | — | — |
| F26 | Thomas & Johnston 1981 | thomas1981illusion | dxdanimator | partial |
| F26 | Thomas & Johnston 1981 | thomas1981illusion | dxda | metadata |
| F26 | Thomas & Johnston 1981 | thomas1981illusion | ptanim | metadata |
| F26 | Silvio 2019 | — | — | — |
| F26 | Silvio 2010 | — | — | — |
| F26 | Saenger 1997 | saenger1997space | monograph | abstract |
| F26 | Saenger 1997 | garrett1998saenger | dxdfound | full_text |
| F26 | Saenger 1997 | odonnell2000saenger | dxdfound | full_text |
| F26 | Saenger 1997 | saenger1997space | dxdfound | partial: |
| F26 | Rayner Fischer Pollatsek 1998 | ozkan2026wordinitial | dxdfound | full_text |
| F26 | Rayner Fischer Pollatsek 1998 | rayner1998unspaced | dxdfound | partial: |
| F26 | Lachman 1997 | — | — | — |
| F26 | Stark & Vanden Broeck 2024 | stark2024 | research | full_text |
| F26 | Stark & Vanden Broeck 2024 | stark2024principles | monograph | full_text |
| F26 | Stark & Vanden Broeck 2024 | starkvandenbroeck2024 | lima | full_text |
| F26 | Stark & Vanden Broeck 2024 | stark2024principles | coordsov | abstract |
| F26 | Burrell 2016 | burrell2016 | research | abstract_only |
| F26 | Burrell 2016 | burrell2016how | monograph | full_text |
| F26 | Burrell 2016 | burrell2016 | lima | abstract_only |
| F26 | Burrell 2016 | burrell2016 | designeth | full_text |
| F26 | Kaplin 1999 | kaplin1999puppet | ptanim | abstract |
| F26 | Lamarre 2009 | lamarre2009anime | dxdanimator | partial |
| F26 | Lamarre 2009 | lamarre2009anime | dxda | metadata |
