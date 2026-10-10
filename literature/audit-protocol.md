# Corpus coding and main-table selection protocol

Protocol fixed on 2026-10-10 before examining the batch citation results or selecting a new main-table roster. The starting corpus is the 83 actively cited entries currently labelled SVG literature in the manuscript inventory; this is a citation-defined corpus, not 83 search hits. Related non-SVG contributions remain visible and are explicitly identified.

## Contribution coding

Every work receives one primary role, chosen from its main research question and validated contribution, plus non-exclusive secondary contribution tags:

- **Method**: introduces a generation, reconstruction, editing, rendering, or representation algorithm/model.
- **System**: primarily contributes an interactive/end-to-end application or authoring workflow.
- **Dataset**: primarily contributes a reusable corpus or annotation resource.
- **Benchmark**: primarily contributes evaluation tasks, protocols, metrics, or a test suite.
- **Survey**: synthesizes prior literature rather than introducing a new evaluated method.
- **Analysis**: primarily characterizes capabilities or behavior of existing systems.

Secondary tags use the same six categories. Running baselines alone does not make a benchmark paper a new-method contribution; constructing training data alone is recorded as Dataset only when a reusable dataset is an explicit contribution. Types, output formats, comparison eligibility, publication status, and evidence availability are separate fields. Primary roles are exclusive for counting; multi-label totals must not be summed as paper counts.

All works contributing a method or system are represented in the appendix method ledger, including contextual non-SVG methods in a clearly separated block. N/A denotes an inapplicable SVG-specific comparison (e.g. raster-only generation, gradient meshes, diffusion curves, or Lottie-only output); NR denotes an applicable property not established by the available evidence. Missing evidence never excludes an otherwise in-scope method.

## Fifteen display slots

The main table is a coverage-constrained display, not a top-15 leaderboard. One work is selected from each predeclared lens:

1. Raster fitting / differentiable vector rendering
2. Layered geometric vectorization
3. Semantic object/part decomposition and construction
4. Text-driven stroke/sketch optimization
5. Text-driven filled-path optimization
6. Reference-style vector generation
7. Font and glyph generation
8. VAE / latent reconstruction of general graphics
9. Vector-native diffusion generation
10. Autoregressive path-command generation
11. Compressed or component-token generation
12. Native SVG-code generation and document reconstruction
13. Reasoning / reinforcement-learning post-training
14. Instruction-based editing of existing SVG content
15. Vector animation

Each eligible method receives one primary display lens based on its central contribution, independently of citation count. Specialized task contributions (instruction editing, animation, font, reference style, semantic decomposition) take precedence over a generic backbone label. General-purpose methods are assigned by their central representation/training contribution. The ledger records the assignment and rationale. Contextual non-SVG methods are not eligible for the main SVG table.

Within each lens, select lexicographically by:

1. Verified archival journal or full conference paper (rank 2), then archival workshop/demo/short paper (rank 1), then preprint/unverified publication (rank 0). Venue names and official source links remain visible; no invented numerical prestige ranking is used.
2. OpenAlex citation count divided by max(1, age in years), using the matched record's publication date and the common snapshot date 2026-10-10.
3. Raw OpenAlex citations, then earlier publication date, then BibTeX key.

Only identity-verified OpenAlex records count. Published/preprint records for one contribution are not added together: retain a verified formal DOI record when identifiable, otherwise the exact-title matching record with greatest cited_by_count; record all candidates and the choice. Missing counts are null, never zero. If any candidate within a lens lacks a verified count/date, citation ranking is disabled for that entire lens; after publication rank, use earlier verified publication date (or bibliography year if no full date), then key. Report which lenses used the fallback.

Citation rates are an age-adjusted visibility proxy, not a quality measurement. Publication status is an auditable tie-break/ordering criterion, not a claim that every paper at one venue is better than another. No selection uses the number of positive capability cells. The complete candidate pool and selection reasons are published, so readers can inspect every inclusion and omission.

## Evidence and reproducibility

Record primary source URL, exact version where available, checked date, source locators, coding rationale, output format, publication evidence, and comparison disposition. Retain citation metadata snapshots separately from capability evidence. Use a generated script to apply the above selection rule; do not hand-adjust its final roster. These audits do not reconstruct missing historical search logs and do not extend the declared search cutoff without an actual new search.

## Re-run the frozen selection

Run `python3 select-representatives.py` in this directory. The [standalone script](select-representatives.py) reads the two JSON snapshots, checks the complete published ranking, and prints it without network access. Multiple verified formal records are ordered by full-paper versus short/workshop status and then citation count; duplicate counts are never summed. Indexed publication dates may be year-imputed and should not be interpreted as independently verified first-public-release dates.
