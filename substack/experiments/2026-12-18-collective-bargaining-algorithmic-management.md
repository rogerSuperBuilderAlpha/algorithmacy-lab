# A union without a bargaining table isolates workers; only customer solidarity binds the whole five-party system

*18 December 2026 · study: `org_frontier/studies/collective_bargaining_union_triad_n5/`*

When gig workers organize against an algorithmic platform, does forming a union pull the whole workplace
into tighter coordination, or does it split the system into rival camps? We built a five-party model—two
workers, a union, a platform, and a customer—and measured exactly which group forms the tightly bound core
under four institutional setups and platform retaliation.

## What we did

We tested 72 five-party setups across three decision rules (all-must-agree `AND`, majority vote `MAJ`,
and disagreement-sensitive `XOR`), four levels of union solidarity, and four levels of platform
retaliation (where the platform suppresses both workers whenever the union activates). We compared:

1. **Atomized:** the union is disconnected; workers and customers reach each other only through the platform.
2. **Worker solidarity only:** workers coordinate with the union, with no formal union-platform bargaining table.
3. **Formal bargaining:** the union also sits at a two-way bargaining table with the platform.
4. **Tripartite with boycott:** customers also link directly with the union through solidarity or boycotts.

We wrote down six falsifiable predictions before running a single calculation, and computed every
five-party and sub-group score exactly using Integrated Information Theory (PyPhi 4.0).

## What we found

- **Solidarity without a bargaining table hands the core to the platform and customer.** When workers
  organize with a union that has no formal seat with the platform, the full five-party system wins the core
  only **1.04%** of the time. Worker-union groups win **10.84%**, while the platform-customer pair captures
  **55.20%** of positive states (up from **20.83%** when workers are atomized)—and **90.63%** under `XOR`.
  Worker inclusion in the core drops from **79.17%** to **44.80%**.
- **A formal bargaining table restores worker voice, but still rarely binds all five parties.** Adding a
  two-way union-platform table raises five-party tightness by **20.3%** (from `0.0441` to `0.0530` bits),
  more than doubles union inclusion (**14.1%** to **37.1%**), and cuts platform-customer capture nearly in
  half (**55.2%** to **29.9%**). Yet the full five-party system still wins the core only **1.39%** of the
  time.
- **Customer solidarity and boycotts are what unlock five-party integration.** Adding a direct union-customer
  link multiplies full five-party wins nearly **tenfold** (from **1.39%** to **13.18%**, reaching **100%**
  under full-solidarity `XOR`), pushes platform-customer capture down to **15.92%**, and lifts worker
  inclusion to **62.65%**. It also boosts monotone `AND` and `MAJ` tightness by **2.27x** and **1.42x**,
  though it dilutes `XOR` parity tightness—refuting our prediction that it would lead pooled average
  tightness across all rules.
- **Platform retaliation breaks whole-system integration and expels workers.** Escalating retaliation from
  `0` to `1` cuts five-party tightness by **30.36%**, drops worker inclusion by **12.86 percentage points**
  (**52.0%** to **39.2%**), and under formal bargaining more than doubles platform-customer capture
  (**18.2%** to **38.1%**).

## What this does not show

These are clean, five-node binary models with symmetric workers and a single customer node. Real labor
disputes involve heterogeneous workers, legal institutions, and multi-period bargaining dynamics not
captured here. Still, the structural pattern is sharp: internal worker solidarity alone risks leaving
workers outside the platform's operational core, whereas external customer leverage is what forces all
five parties into a single irreducible whole.

*Every number above is in `org_frontier/studies/collective_bargaining_union_triad_n5/results/summary.json` and `configs_summary.csv`.*
