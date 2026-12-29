# A map of the qubit stabilizer code table up to 256 qubits

**Publisher:** Steven Joseph Johnson
**Version:** 1.0.0, 2026-12-29

## What this is

A dataset of the **33152 places** `(n, k)` with `n` up to 256 of the table of best-known qubit stabilizer codes
at [codetables.de](https://www.codetables.de/) (M. Grassl). For each place it gives **our own fields and verdicts**:
whether the place is closed, whether the table's lower bound is already beaten by a published or derived code, whether
we hold a code there and its status, and which of our searches covered it. It was built to decide where a search for
better codes could still contribute, and to keep searches from repeating published work.

**What is not here: the table itself.** The table's lower and upper bounds are not reproduced. Only where a claim
about one of our codes needs it (our code is above the table's lower bound) does a place carry one cited value, the
table's lower bound (`table_lower_cited`, 550 places), as listed at codetables.de (M. Grassl, *Bounds on the minimum distance of additive quantum codes*) in Marin Girard's snapshot of codetables.de taken 4 November 2026 (`comparison/codetables-2026-11-04.csv` in his repository [MarinAndreGirard/qubit-stabilizer-codes-2026](https://github.com/MarinAndreGirard/qubit-stabilizer-codes-2026), which accompanies [arXiv:2611.08744](https://arxiv.org/abs/2611.08744) and is MIT for code and CC BY 4.0 for his own codes and data; the snapshot itself is Markus Grassl's published data and is not covered by those licences). The whole live table, all 33,152 cells, matched that snapshot when it was read on 28 December 2026 and again on 29 December 2026. For every other place, read the bounds on the cell page,
`https://www.codetables.de/QECC.php?q=4&n=<n>&k=<k>`. Values from public sources outside the table (boards, deposits,
papers) are given, one per place and only where a verdict rests on one, with their source in
`public_source_outside_table`; the short source names are defined in `data/sources.csv`. In `targets.csv`, `need_d`
is left blank where it is simply one more than the table's lower bound.

**Credit.** Steven Joseph Johnson is the publisher and directed the work; the ideas, constructions, programs, computations and writing were done almost entirely by AI systems (Anthropic's Claude, OpenAI's Codex, Google's Gemini), named per item where the record shows who did what. Exception stated as fact: some starting ideas were Steven Joseph Johnson's: the Mobius strip, the piano pattern (search tracks CHORD1 and CHORD2) and Brennan's 1905 twin-gyrostat linkage as a gear pair (track GEAR1); every code from those tracks says so in its row, while the constructions, searches and proofs are credited to the AI systems. Earlier published work is credited wherever it is used. The Claude models are Claude Opus 5.5 (the helpers' work of 28-29 December 2026, among them VERIFY-ALL, LONG1 and the checks, and the coordinating session from the evening of 28 December; earlier on 28 December the coordinating session ran on Claude Fable 5.2 and briefly Claude Opus 5.6) and, for the earlier work of 24-27 December 2026 (the [[171,158,4]] and [[172,159,4]] codes among it), most likely Claude Fable 5.2, which is not recorded with certainty; Gemini's model is recorded for the final sweep (gemini-4-carbon). Where the record does not show which system or model did a part, the tables say "not recorded".

## Verdicts

| Verdict | Places |
|---|---:|
| closed | 3804 |
| room, table already beaten by a published or derived code | 4224 |
| candidate on hold | 86 |
| follows from our own code | 115 |
| room, searched | 10988 |
| room, never searched | 13935 |

- **closed**: the best published or derived distance meets the upper bound (the table's, or a tighter published one).
- **room, table already beaten by a published or derived code**: a code above the table's lower bound is public, or
  follows from public codes by standard rules (CRSS 1998 Theorem 6, Rains 1999 Theorem 3, Construction X), so beating
  the table there is not new.
- **candidate on hold** and **follows from our own code**: we hold a code above the table and found none in public
  sources (see the release possibly-new-qubit-stabilizer-codes).
- **room, searched** / **room, never searched**: room is left and one of the recorded searches did or did not cover the
  place. "Searched" does not mean exhaustive: see `data/searches.csv`.

Our codes, by status (each place counted once). "possibly new, on hold" and "not published, not new" are the codes of
the two companion releases (possibly-new-qubit-stabilizer-codes and derived-qubit-stabilizer-codes; the cited table
value is given at these places). "published": we hold a code here, but its parameters are already public, in the
publisher's two earlier releases or in others' work.

| Status | Places |
|---|---:|
| not published, not new | 349 |
| possibly new, on hold | 201 |
| published | 561 |

## Files

| File | Rows | What it is |
|---|---:|---|
| `data/places.csv` | 33152 | one row per place: verdict, our code and status, derived distance, outside values with source, searches |
| `data/targets.csv` | 29346 | the places where a new code would beat the best public, derived or own distance, ranked; `need_d` is the distance a new code would need (blank where it is one more than the table's lower bound; `need_d_rule` says which) |
| `data/sources.csv` | | the short source names used in `places.csv`, with the address given in the record |
| `data/searches.csv` | 169 | the searches recorded: family, ranges, whether exhaustive, what was found, and what not to repeat |
| `data/counts.json` | | the counts in this README |
| `verify.py` | | checks the checksums, the row counts, the verdict counts and the consistency of the three files |

**How the targets are ranked.** Each target is a place where a new code would need one more than the best public,
derived or own distance. Places are left out where that exceeds the upper bound, and closed places. The order: places
where every known routine route (shortening, added checks, Construction X) is proved absent come first (none at
present), then the smallest gap between the needed distance and the upper bound, then the fewest checks, then the
smallest `n`. 29,348 places are not closed; the two of them that are not targets are 171/158 and 172/159, where
the [[171,158,4]] and [[172,159,4]] of the companion release meet the upper bound 4, so no better code is possible.

Columns of `targets.csv`: `parents_at_goal` counts public parents that could reach the goal by one routine step;
the `*_absent` and `*_untested` columns count those proved not to reach it, or not yet tested, for shortening, added
checks and Construction X; `class` is C (some route untested) or D (no known parent).

## Method

The map was built by the project's map program from: the frozen copy of the table (4 November 2026); public listings
read by our sweeps (QEC Challenge, QArena, CertBounds, VerifyHash, OpenRSI, Zenodo, GitHub, arXiv and the sources they
cite); the standard rules applied to every public parent we could rebuild (fixed qubits added, checks added, sites
removed from pure codes, shortening by the puncture code, Construction X); and the record of our own codes and
searches. A calibration (28 December 2026) asked whether the map would have warned before each of 68 earlier finds
that turned out to be published or derived: it warned for 67 (98.5%); the miss, 242/216/6, follows from the table's
own [[241,217,5]] by a published one-site extension that is not one of the map's rules. That test uses the finds the
map was built from, so it says little about the next search.
The search labels in `searched_by` are the names of the project's search tracks (with machine names replaced by
`LX`); `data/searches.csv` describes each, and its column `starting_idea` names the tracks whose starting idea was
Steven Joseph Johnson's.

## Limits

- **What "not found" rests on.** The searches read free public material only: codetables.de, arXiv (listings and full
  text), Zenodo (keyword search), GitHub (search), the QEC Challenge index, QArena, CertBounds, VerifyHash and OpenRSI
  boards, open journals and theses, and the sources these cite. They were run with AI assistants between 24 and 29 December 2026.
  Coverage is incomplete: above all for work behind paywalls, for files that search engines do not index, and for
  anything posted after the last sweep. The places of our 349 derived parameter sets were last checked against public sources by the prior-art sweep and credit search of 28 December 2026 (the 25 at n = 241-247 again on 29 December 2026). The final sweep of material posted 24-29 December 2026 covered the 201 possibly new sizes of the companion release and found none.
- **The table copy.** Comparisons with the table use Marin Girard's snapshot of 4 November 2026 (credited above); the
  whole live table matched it in all 33,152 cells on 28 and on 29 December 2026.
- **Sources not read in full** (behind paywalls; read only as free abstracts, catalogue entries or later free
  descriptions): K. Feng and Z. Ma, IEEE Trans. Inform. Theory 50 (2004) 3323-3325 (used as restated in
  arXiv:1403.4060, arXiv:2601.18590 and arXiv:2610.14192); P. Lisonek and V. Singh, *Quantum codes from nearly self-orthogonal quaternary linear codes*, Des.
  Codes Cryptogr. 73 (2014) 417-424; J. Bierbrauer and Y. Edel, *Quantum twisted codes*, J. Combin. Des. 8 (2000)
  174-188; R. Dastbasteh and P. Lisonek, *Additive twisted codes: new distance bounds and infinite families of quantum
  codes*, Des. Codes Cryptogr. (2025), doi:10.1007/s10623-024-01552-1 (their WCC 2024 version was read); the 2026
  IEEE Trans. Inform. Theory paper on Construction X4, doi:10.1109/TIT.2026.3727257; S. Ling, J. Luo and C. Xing,
  IEEE Trans. Inform. Theory 56 (2010) 4080-4084, doi:10.1109/TIT.2010.2050828; J. Lv, R. Li and Q. Fu, *Quantum codes
  derived from quasi-twisted codes of index 2 with Hermitian inner product*, IEICE Trans. Fundamentals E102-A (2019)
  1411-1415; R. Li, Q. Fu, L. Guo and X. Li, Quantum Inf. Process. 15 (2016) (body); V. D. Tonchev, *Quantum codes
  from caps*, Discrete Math. 308 (2008); and three further distance-4 papers cited in the literature report (Li and
  Li 2004, Fu et al. 2015, Guo et al. 2017). The 1975 paper of Gevorkyan, Avetisyan and Tigranyan, cited by Dumer and
  Zinov'ev, was not located. The IEEE versions of CRSS 1998 and Rains 1999 were read as their free arXiv preprints
  (theorem numbers are from the preprints).

- **No priority claim.** No claim of publication priority is made. A matching parameter set found later in an earlier
  source will be credited here; please open an issue.

## How to check

```
python verify.py
```

Standard library only.

## Licence and citation

[CC BY 4.0](LICENSE-CC-BY-4.0.txt) (that file is a short summary with a link to the full legal text) for the data and this text; [MIT](LICENSE-MIT.txt) for `verify.py`. Cite as:
Steven Joseph Johnson, *A map of the qubit stabilizer code table up to 256 qubits*, version 1.0.0,
https://github.com/stevej52/qubit-stabilizer-code-map. When you use a value from `public_source_outside_table`, cite
its source; for table values, cite codetables.de.

Review before release: Reviewed before release on 29 December 2026 by an independent Claude Opus 5.5 instance that did not build the package: a full review (counts traced to their sources, credits, licences, privacy, a fresh clone with every check run, and several distances reproved by a separate program), then a recheck after the fixes.
