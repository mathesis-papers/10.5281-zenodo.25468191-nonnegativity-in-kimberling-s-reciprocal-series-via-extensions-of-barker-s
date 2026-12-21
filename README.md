# Nonnegativity in Kimberling's reciprocal series via extensions of Barker's formulas and Genbox's proofs

**Authors:** Haobo Ma, Wenlin Zhang

We prove Kimberling's conjecture that all coefficients in the left limit at 19/21 are nonnegative (OEIS A289923, COMMENTS, revision 2, 18 July 2017) by extending Barker's rational formula (20 July 2017) and the positivity argument of Genbox (28 November 2026, A289923, a_nonneg). A family of such limits increases coefficientwise to an exact reciprocal series. For step ten it connects the conjecture to the companion at 9/10. For each even step all members have the same positive indices, with last zero at 69 for step ten.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25468192](https://doi.org/10.5281/zenodo.25468192)
- Concept DOI: [https://doi.org/10.5281/zenodo.25468191](https://doi.org/10.5281/zenodo.25468191)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [oeis-a289923-left-limit-nonnegativity](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a289923-left-limit-nonnegativity?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Nonnegativity in Kimberling's reciprocal series via extensions of Barker's formulas and Genbox's proofs. Mathesis, version 1. https://doi.org/10.5281/zenodo.25468192

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/79dfe4f731baccd42dd3c56cf6331a0ddd3cafdb/D5/S1/Recurrence/Invariants/A289923LeftLimitNonnegative.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/79dfe4f731baccd42dd3c56cf6331a0ddd3cafdb/D5/S1/Recurrence/Invariants/A289923LeftLimitNonnegative.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/79dfe4f731baccd42dd3c56cf6331a0ddd3cafdb/D5/S1/Recurrence/Invariants/A289923LeftLimitNonnegative.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/79dfe4f731baccd42dd3c56cf6331a0ddd3cafdb/D5/S1/Recurrence/Invariants/A289923LeftLimitNonnegative.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/79dfe4f731baccd42dd3c56cf6331a0ddd3cafdb/D5/S1/Recurrence/Invariants/A289923LeftLimitNonnegative.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
