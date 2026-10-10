# Structure and editability: audited method comparison

All 74 method/system contributions identified in the fixed 83-work cited corpus: 68 SVG-output entries (including secondary methods in analysis/benchmark papers) plus six contextual methods whose SVG columns are inapplicable. This is corpus-complete, not a claim of field completeness.

Fifteen display lenses and deterministic publication/citation rules are documented in ../literature/audit-protocol.md. Every eligible candidate and its ranking are in ../literature/representative-selection.json; no capability score is used to select rows.

Checked: **2026-10-10**. Declared corpus search cutoff: **2026-07-26**. Checking current primary texts is a capability audit, not a new systematic literature search.

Original paper full texts checked for the five coded aspects; section/figure identifiers refer to the linked version as accessed. Evidence is a reading audit, not rerun experiments or independently validated source-code behavior. Source text hashes identify local extraction snapshots; copyrighted source dumps are not redistributed.

## Six columns

1. **Method (input):** identity and task input; it is not a capability score.
2. **Semantic units:** Meaningful correspondence of output units to objects, parts, foreground/background, or recognized geometry/text. Internal attention, reasoning and tokens alone do not qualify.
3. **Organization:** How output units are separated and related: paths, explicit layers, groups, persistent IDs or reusable components. Generic path order is not semantic hierarchy.
4. **Compactness:** Control or measurement of exported paths, control points, layers, code size, or sparse animation updates. Preprocessing and budgets are identified as such. Internal token compression alone is NR.
5. **Edit operations:** Concrete modification of an existing SVG or extracted SVG component: G geometry, S style, O object addition/deletion/replacement/recomposition, A animation. Prompt-only regeneration is excluded.
6. **Non-target preservation:** Evidence that an edit protects untargeted source or visual content. Fixed source is distinguished from rendered-pixel invariance; complete-image fidelity scores alone do not qualify.

**Evidence:** **M** = Reported representation or mechanism; **D** = Concrete qualitative output/operation demonstration; **Q** = Relevant quantitative evaluation in the original paper; not comparable across protocols; **NR** = Not established for this aspect in the inspected work, not evidence of inability; **N/A** = SVG-output dimension inapplicable to the native output or understanding-only method; not a claim of inability.

I raster image; T text; S SVG; A audio; V video; class glyph label. Slash denotes alternatives, plus denotes combined inputs. This is a task summary, not an exhaustive interface specification. none = unconditional generation; program = symbolic graphics input.

## Complete matrix

* marks the 15 methods selected for the main text. The six context entries use N/A, and the other 68 entries are SVG-applicable. Families describe the pipeline; hybrid methods also appear under relevant taxonomy facets.

| Method (input) | Semantic units | Organization | Compactness | Edit operations | Non-target preservation |
|---|---|---|---|---|---|
| [Bezigon optimization](#e36) (I) | NR | Paths | Initialization [M] | G [M] | NR |
| [Photo2ClipArt](#e02) * (I) | NR | Layers [M] | Layer penalty [M] | S,O [D] | NR |
| [DiffVG](#e01) (I/S) | NR | Paths | Budget [M] | G,S [D] | NR |
| [CLIPasso](#e09) * (I) | NR | Strokes | Budget [M] | NR | NR |
| [CLIPDraw](#e08) * (T) | NR | Strokes | Budget [M] | NR | NR |
| [LIVE](#e03) (I) | NR | Layers [M] | Budget [M] | NR | NR |
| [StyleCLIPDraw](#e38) * (T+I) | NR | Strokes | NR | NR | NR |
| [CLIPascene](#e10) * (I) | FG/BG [M] | Separate sets [M] | Suppression [M] | S [D] | NR |
| [DiffSketcher](#e42) (T) | NR | Strokes | Stroke budget [M] | NR | NR |
| [VectorFusion](#e11) * (T) | NR | Paths | Budget [M] | NR | NR |
| [VectorTalker](#e15) (I+A) | Facial regions [M] | Layers [M] | NR | G,A [D] | Local support [M] |
| [Word-as-Image](#e43) * (S+T) | Letters [M] | Glyph paths | Point budget [M] | G [D] | Other letters [M] |
| [SGLIVE](#e06) (I) | NR | Gradient layers [M] | Budget [M] | NR | NR |
| [SVGDreamer](#e12) (T) | Objects [M] | Path sets [M] | Budget [M] | O [D] | NR |
| [AniClipart](#e50) * (S+T) | Parts (manual) [M] | Layers/keypoints [M] | Motion budget [M] | A [DQ] | NR |
| [CLIPDraw++](#e39) (T) | Geometry [M] | Primitives | Budget/dropout [M] | NR | NR |
| [Depth-aware vectorization](#e04) (I) | NR | Completed layers [M] | Curve fitting [M] | G,O [D] | NR |
| [LayerPeeler](#e07) (I) | Objects [M] | Completed layers [M] | NR | NR | NR |
| [NeuralSVG](#e17) (T) | NR | Ordered shapes [M] | Truncation [M] | NR | NR |
| [Semantic Simplification](#e05) (I) | Objects [MQ] | Layers [M] | Budget [M] | S [D] | NR |
| [SVGDreamer++](#e13) (T) | Objects/parts [M] | Path sets [M] | Pruning [M] | S,O [D] | Recomposition [D] |
| [VectorPainter](#e56) (T+I/I+I) | NR | Strokes | NR | NR | NR |
| [CraftSVG](#e14) (T) | FG/BG [M] | Separate sets [M] | Suppression [M] | NR | NR |
| [LiveSVG](#e16) (S+T) | Motion objects [M] | SVG groups [M] | NR | G,A [D] | NR |
| [SVG-VAE](#e18) (I/class) | NR | Commands | NR | NR | NR |
| [DeepSVG](#e20) (S/class) | NR | Paths | Preprocessing [M] | G,A [D] | NR |
| [Im2Vec](#e19) * (I) | NR | Depth layers [M] | Adaptive points [M] | NR | NR |
| [IconShop](#e21) * (T/S) | NR | Paths | Preprocessing [M] | G,O [D] | Fixed context [M] |
| [DeepIcon](#e44) (I) | Shapes [D] | Paths/commands [M] | Visibility cap [M] | NR | NR |
| [Dual-domain diffusion](#e49) (class) | NR | Paths | NR | NR | NR |
| [StrokeNUWA](#e22) (T) | NR | Paths | NR | NR | NR |
| [SuperSVG](#e45) (I) | NR | Paths | Path budget [Q] | NR | NR |
| [SVGFusion](#e46) (T) | Geom./parts [D] | Ordered shapes [M] | Normalize [M] | G,S,O [D] | NR |
| [VecFusion](#e48) (I+class) | NR | Glyph paths [M] | Point counts [Q] | G,S [D] | NR |
| [CustomSVG](#e54) (T+I) | Path shapes [D] | Ordered paths [M] | NR | NR | NR |
| [Decomate](#e51) (S+T) | Parts [MD] | Groups [M] | NR | A [D] | NR |
| [LLM4SVG](#e25) (T/I) | NR | Native elements | Preprocessing [M] | NR | NR |
| [Math-diagram pipeline](#e52) (T) | Geom./text [D] | SVG code | NR | NR | NR |
| [OmniSVG](#e26) (T/I) | NR | Paths | NR | NR | NR |
| [RLRF](#e53) (I/T) | NR | SVG code | Code length [Q] | NR | NR |
| [StarVector](#e24) * (T/I) | Geom./text [D] | Native elements | Code size [Q] | NR | NR |
| [SVGBuilder](#e23) * (T) | NR | Paths | NR | NR | NR |
| [SVGen](#e27) * (T) | NR | Paths | Count matching [M] | NR | NR |
| [SVGThinker](#e28) (T) | NR | Native elements | File/primitive size [Q] | NR | NR |
| [SwiftSketch](#e55) * (I) | NR | Strokes | Stroke budget [M] | NR | NR |
| [VectorWeaver](#e57) (none) | NR | Paths/commands [M] | Visibility [M] | NR | NR |
| [vHector](#e30) (T) | NR | Paths | NR | NR | NR |
| [CTRL-S](#e61) (I/T/S) | Step/group [M] | Groups [M] | Code length [Q] | G,S [D] | NR |
| [DuetSVG](#e59) (I/T/S) | NR | Commands | NR | G,S,O [D] | NR |
| [HiVG](#e60) (I/T) | NR | SVG code | NR | NR | NR |
| [InternSVG](#e31) (T/I/S/V) | NR | Native elements | Code size [Q] | G,S,O [Q] | NR |
| [LVGM](#e63) (T/S) | Glyph strokes [M] | Stroke sequence [M] | NR | NR | NR |
| [Reason-SVG](#e29) (T) | NR | Native elements | NR | NR | NR |
| [SliDer](#e62) (I) | Text/images [M] | Assets [M] | Text merging [M] | G,S,O [D] | NR |
| [VAnim](#e32) (S+T) | NR | DOM/IDs [M] | Sparse updates [M] | G,A [D] | Fixed fields [M] |
| [VecGlypher](#e64) (T/I+class) | NR | Glyph paths | NR | NR | NR |
| [Vector Calligrapher](#e65) (T) | NR | Glyph paths | NR | NR | NR |
| [Vector Prism](#e66) (S+T) | Parts [Q] | Groups/classes [M] | NR | A [DQ] | Restructuring [M] |
| [VectorArk](#e67) (I) | Shape parts [D] | Ordered paths [M] | Line/arc fit [M] | NR | NR |
| [VectorGym / Gym RL](#e68) (T/I/S) | NR | SVG code | NR | G,S,O [Q] | NR |
| [DeepVecFont](#e37) (I+S+class) | NR | Commands | Commands [Q] | G,S [D] | NR |
| [DiagrammerGPT](#e40) (T) | Objects/text [D] | SVG extension [D] | NR | G,O [D] | NR |
| [T2V-NPR](#e47) (T/I/S) | Path semantics [Q] | Layers [M] | Path budget [Q] | A [D] | NR |
| [Chat2SVG](#e33) * (T/S) | Objects [M] | Labeled paths [M] | NR | G,S,O [D] | Frozen shapes [M] |
| [LayerTracer](#e34) (T/I) | Semantic layers [D] | Layers [M] | Shape count [Q] | NR | NR |
| [SVG-LLM analysis/pipeline](#e41) (I/S) | Geometry [D] | SVG code | Mask budget [M] | G,S [D] | NR |
| [AutoFigure-Edit](#e58) (T+I) | Text/elements [D] | SVG elements [M] | NR | G,S,O [D] | NR |
| [SemLayer](#e35) (I) | Parts [M] | Completed layers [M] | NR | G,S,A [D] | NR |
| [Gradient meshes](#e69) (I) | N/A | N/A | N/A | N/A | N/A |
| [Hierarchical diffusion curves](#e70) (I) | N/A | N/A | N/A | N/A | N/A |
| [FIGR](#e71) (I) | N/A | N/A | N/A | N/A | N/A |
| [SGP-Bench / SIT](#e72) (program) | N/A | N/A | N/A | N/A | N/A |
| [LottieGPT](#e73) (T) | N/A | N/A | N/A | N/A | N/A |
| [OmniLottie](#e74) (T/I/V) | N/A | N/A | N/A | N/A | N/A |

## Evidence by method

<a id="e36"></a>
### E36. Bezigon optimization

[Effective Clipart Image Vectorization through Direct Optimization of Bezigons](https://arxiv.org/html/1602.01913v1) · 2016 · Optimization.

- **Semantic units: NR.** Segmentation and boundary fitting do not establish correspondence to semantic objects or parts. Locator: Sec. 3.
- **Organization: Paths.** Closed bezigons comprise connected cubic Bezier segments; no semantic grouping is claimed. Locator: Sec. 3.
- **Compactness: Initialization [M].** Curve fitting initializes the number of boundary segments before optimizing their positions; this is initialization control, not a measured minimum-size SVG. Locator: Sec. 3 (initialization).
- **Edit operations: G [M].** The described interface lets users drag a control point, then restarts optimization from the modified bezigon. Locator: Sec. 5 (discussion).
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-5.

<a id="e02"></a>
### E02. Photo2ClipArt

[Photo2ClipArt: Image Abstraction and Vectorization Using Layered Linear Gradients](https://www-sop.inria.fr/reves/Basilic/2017/FLB17/photo2clipart.pdf) · 2017 · Optimization.

- **Semantic units: NR.** Regions and gradient layers are not explicitly labeled object or part units. Locator: Method; Fig. 1.
- **Organization: Layers [M].** The representation decomposes appearance into ordered gradient-filled layers. Locator: Layer decomposition; Fig. 1.
- **Compactness: Layer penalty [M].** The simplicity term penalizes unnecessary layers, including excessive semitransparent decomposition. Locator: Energy formulation: simplicity term.
- **Edit operations: S,O [D].** The result is recolored and ladybug dots are replaced with stars. Locator: Fig. 1.
- **Non-target preservation: NR.** Editing examples do not provide an explicit non-target constraint or a dedicated preservation measurement. Locator: Fig. 1.

<a id="e01"></a>
### E01. DiffVG

[Differentiable vector graphics rasterization for editing and learning](https://people.csail.mit.edu/tzumao/diffvg/diffvg.pdf) · 2020 · Optimization.

- **Semantic units: NR.** Optimized paths need not correspond to semantic objects. Locator: Sec. 6.3.
- **Organization: Paths.** Differentiable rasterization operates on supplied vector primitives; generation does not impose semantic grouping. Locator: Secs. 3, 6.3.
- **Compactness: Budget [M].** Raster fitting uses a chosen number of curves; this is budget control, not a learned minimal representation. Locator: Sec. 6.3.
- **Edit operations: G,S [D].** Brush-driven opacity and geometry edits are demonstrated on existing vector graphics. Locator: Sec. 6.2; Fig. 11.
- **Non-target preservation: NR.** Geometry regularizers and preserved topology do not establish unchanged non-target source elements or pixels. Locator: Sec. 6.2.

<a id="e09"></a>
### E09. CLIPasso

[CLIPasso: Semantically-Aware Object Sketching](https://arxiv.org/html/2202.05822v2) · 2022 · Optimization.

- **Semantic units: NR.** Semantic perceptual losses do not imply object-level source grouping. Locator: Sec. 3.
- **Organization: Strokes.** The output is a set of Bezier strokes. Locator: Sec. 3.
- **Compactness: Budget [M].** A specified stroke count controls sketch abstraction. Locator: Secs. 3-4.
- **Edit operations: NR.** The paper evaluates sketch generation and abstraction, not edits to an existing SVG. Locator: Sec. 4.
- **Non-target preservation: NR.** No non-target edit-preservation test is established. Locator: Sec. 4.

<a id="e08"></a>
### E08. CLIPDraw

[CLIPDraw: Exploring Text-To-Drawing Synthesis Through Language-Image Encoders](https://arxiv.org/html/2106.14843v1) · 2022 · Optimization.

- **Semantic units: NR.** Global CLIP alignment does not create identified semantic source units. Locator: Sec. 3.
- **Organization: Strokes.** The representation is a collection of optimized strokes. Locator: Sec. 3.
- **Compactness: Budget [M].** The number of strokes is a user-set abstraction parameter. Locator: Secs. 3, 4.4.
- **Edit operations: NR.** Negative-prompt refinement optimizes the drawing globally; it does not establish a localized SVG operation. Locator: Sec. 4.6.
- **Non-target preservation: NR.** Non-target preservation under local edits is not tested. Locator: Sec. 4.

<a id="e03"></a>
### E03. LIVE

[Towards Layer-wise Image Vectorization](https://arxiv.org/html/2206.04655v1) · 2022 · Optimization.

- **Semantic units: NR.** Connected-component initialization and layer topology do not by themselves identify semantic objects. Locator: Secs. 3.2, 4.2.
- **Organization: Layers [M].** Progressive fitting and the crossing loss support layered paths. Locator: Secs. 3.1, 3.3, 4.2.
- **Compactness: Budget [M].** Paths are progressively added under a selected budget; visual quality is compared across budgets. Locator: Secs. 3.1, 4.1.
- **Edit operations: NR.** Layer visualizations and interpolation do not establish a localized edit to an existing SVG. Locator: Secs. 4.2-4.3.
- **Non-target preservation: NR.** No edit-specific non-target preservation test is established. Locator: Sec. 4.

<a id="e38"></a>
### E38. StyleCLIPDraw

[StyleCLIPDraw: Coupling Content and Style in Text-to-Drawing Translation](https://arxiv.org/html/2202.12362v1) · 2022 · Optimization.

- **Semantic units: NR.** CLIP content/style alignment does not assign semantic object identities to individual strokes. Locator: Sec. 3.
- **Organization: Strokes.** Drawings are sequences of cubic Bezier strokes with color and width. Locator: Sec. 3.
- **Compactness: NR.** The paper studies content/style quality, not a verified exported-source size reduction or compactness evaluation. Locator: Secs. 3-5.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 3-5.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-5.

<a id="e10"></a>
### E10. CLIPascene

[CLIPascene: Scene Sketching with Different Types and Levels of Abstraction](https://arxiv.org/html/2211.17256v2) · 2023 · Optimization.

- **Semantic units: FG/BG [M].** Foreground and background are separated and sketched independently. Locator: Sec. 3.4.
- **Organization: Separate sets [M].** Foreground and background stroke sets are recombined after separate processing. Locator: Sec. 3.4.
- **Compactness: Suppression [M].** Learned stroke selection suppresses strokes to control sketch simplicity. Locator: Sec. 3.3.
- **Edit operations: S [D].** Stroke styles and abstraction levels are modified for foreground/background sketch content. Locator: Fig. 11.
- **Non-target preservation: NR.** The examples do not provide a dedicated non-target preservation evaluation. Locator: Fig. 11.

<a id="e42"></a>
### E42. DiffSketcher

[DiffSketcher: Text Guided Vector Sketch Synthesis through Latent Diffusion Models](https://arxiv.org/html/2306.14685v5) · 2023 · Optimization.

- **Semantic units: NR.** Attention-guided stroke initialization does not export object or part assignments. Locator: Sec. 4.
- **Organization: Strokes.** Output is a set of cubic Bezier strokes optimized in position and opacity. Locator: Sec. 4.
- **Compactness: Stroke budget [M].** The chosen stroke count controls abstraction; adaptive allocation to semantic complexity is listed as a limitation. Locator: Sec. 4; Fig. 1.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 4-5.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 4-5.

<a id="e11"></a>
### E11. VectorFusion

[VectorFusion: Text-to-SVG by Abstracting Pixel-Based Diffusion Models](https://arxiv.org/html/2211.11319v1) · 2023 · Optimization.

- **Semantic units: NR.** Diffusion-guided paths are not explicitly assigned to objects. Locator: Sec. 4.
- **Organization: Paths.** The optimized output consists of vector paths. Locator: Secs. 4.1-4.3.
- **Compactness: Budget [M].** Low-opacity paths are reinitialized within the configured path budget, rather than compressed away. Locator: Sec. 4.3.
- **Edit operations: NR.** Showing selectable paths in an editor is not a demonstrated before/after localized edit. Locator: Fig. 8.
- **Non-target preservation: NR.** No edit-specific preservation protocol is established. Locator: Sec. 5.

<a id="e15"></a>
### E15. VectorTalker

[VectorTalker: SVG Talking Face Generation with Progressive Vectorisation](https://arxiv.org/html/2312.11568v1) · 2023 · Optimization.

- **Semantic units: Facial regions [M].** Foreground and local semantic regions guide facial vectorization. Locator: Sec. 3.1.
- **Organization: Layers [M].** Vector regions are merged in back-to-front order. Locator: Sec. 3.1.
- **Compactness: NR.** The animation parameterization does not itself establish compact output code. Locator: Sec. 3.
- **Edit operations: G,A [D].** Audio-driven facial animation deforms curves through a triangle-based affine parameterization. Locator: Sec. 3.2; Fig. 4.
- **Non-target preservation: Local support [M].** Changing one control location affects curves in its specified triangle; this is local geometric support, not a rendered-pixel guarantee. Locator: Sec. 3.2; Fig. 4.

<a id="e43"></a>
### E43. Word-as-Image

[Word-As-Image for Semantic Typography](https://arxiv.org/html/2303.01818v2) · 2023 · Optimization.

- **Semantic units: Letters [M].** Selected letter outlines remain the identifiable units of the word illustration. Locator: Secs. 4.1-4.2.
- **Organization: Glyph paths.** Each letter is represented by closed Bezier paths; the method modifies selected glyph geometry. Locator: Sec. 4.1.
- **Compactness: Point budget [M].** The number of letter control points is adjusted explicitly and ablated. Locator: Sec. 4.1; Fig. 11.
- **Edit operations: G [D].** Deforms an input letter to depict a target concept. Locator: Secs. 4-5; Figs. 1, 10.
- **Non-target preservation: Other letters [M].** Optimization is defined for the chosen letter while other letters are placed unchanged in the word. Legibility/style losses constrain the target, not non-target pixels. Locator: Sec. 4.2.

<a id="e06"></a>
### E06. SGLIVE

[Segmentation-Guided Layer-Wise Image Vectorization with Gradient Fills](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/01546.pdf) · 2024 · Optimization.

- **Semantic units: NR.** Gradient-aware regions support initialization without semantic object labels. Locator: Secs. 3.2-3.3.
- **Organization: Gradient layers [M].** The method progressively adds radial-gradient-filled paths to form a layered representation. Locator: Secs. 3.1-3.4.
- **Compactness: Budget [M].** The schedule controls added path counts; gradients reduce the need for many flat-color paths. Locator: Secs. 3.1, 4.
- **Edit operations: NR.** The experiments concern vectorization rather than downstream edits to an existing SVG. Locator: Sec. 4.
- **Non-target preservation: NR.** No edit-specific non-target preservation test is established. Locator: Sec. 4.

<a id="e12"></a>
### E12. SVGDreamer

[SVGDreamer: Text Guided SVG Generation with Diffusion Model](https://arxiv.org/html/2312.16476v7) · 2024 · Optimization.

- **Semantic units: Objects [M].** SIVE assigns paths to attention-derived foreground, background and object regions. Locator: Sec. 3.1; Sec. 4.3.1.
- **Organization: Path sets [M].** Semantic region masks separate optimized path sets. Locator: Sec. 3.1.
- **Compactness: Budget [M].** Vectorization uses configured path numbers; semantic separation is not a compactness metric. Locator: Implementation details.
- **Edit operations: O [D].** Generated vector elements are recombined for poster composition; this is asset recomposition, not instruction editing. Locator: Sec. 4.4; Fig. 4.
- **Non-target preservation: NR.** The composition example does not establish preservation under a localized edit to one existing scene. Locator: Sec. 4.4.

<a id="e50"></a>
### E50. AniClipart

[AniClipart: Clipart Animation with Text-to-Video Priors](https://arxiv.org/html/2404.12347v2) · 2025 · Optimization.

- **Semantic units: Parts (manual) [M].** The multi-layer variant manually groups paths into meaningful moving parts; automatic semantic decomposition is not claimed. Locator: Sec. 4: layered animation; Fig. 12.
- **Organization: Layers/keypoints [M].** Per-layer meshes and keypoints drive coherent vector deformation. Locator: Secs. 3-4; Fig. 12.
- **Compactness: Motion budget [M].** Bezier trajectories parameterize keypoint motion with a chosen number of control points; this is motion parameterization, not static SVG simplification. Locator: Sec. 3; Fig. 13.
- **Edit operations: A [DQ].** Demonstrates and evaluates text-guided animation of existing vector clipart. Locator: Secs. 3-4; Figs. 9, 12.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e39"></a>
### E39. CLIPDraw++

[CLIPDraw++: Text-to-Sketch Synthesis with Simple Primitives](https://arxiv.org/html/2312.02345v2) · 2025 · Optimization.

- **Semantic units: Geometry [M].** Constrains construction to lines, circles and semicircles; these are geometric primitives, not object-level semantic segmentation. Locator: Sec. 3.
- **Organization: Primitives.** Optimizes individual primitive transforms and opacity without a demonstrated semantic source hierarchy. Locator: Sec. 3.
- **Compactness: Budget/dropout [M].** Uses a primitive budget and primitive-level dropout; neither establishes minimal exported code. Locator: Sec. 3; Sec. 4 ablations.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 3-4.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e04"></a>
### E04. Depth-aware vectorization

[Image Vectorization with Depth: Convexified Shape Layers with Depth Ordering](https://arxiv.org/html/2409.06648v1) · 2025 · Optimization.

- **Semantic units: NR.** Automatic semantic grouping is not established; the paper discusses the need for additional prior knowledge. Locator: Sec. 6.5.
- **Organization: Completed layers [M].** A depth graph and occlusion-aware shape completion organize colored regions into layers. Locator: Secs. 2.1-2.4.
- **Compactness: Curve fitting [M].** Boundary curves are fitted to the reconstructed shapes; this controls geometric representation, not semantic complexity. Locator: Sec. 2.4.
- **Edit operations: G,O [D].** Deletion, insertion, translation and rotation are illustrated on reconstructed layers. Locator: Sec. 6.2; Figs. 12-13.
- **Non-target preservation: NR.** Occluded geometry improves exposed regions after manipulation, but does not constitute a non-target preservation score. Locator: Sec. 6.2.

<a id="e07"></a>
### E07. LayerPeeler

[LayerPeeler: Autoregressive Peeling for Layer-wise Image Vectorization](https://arxiv.org/html/2505.23740v3) · 2025 · Optimization.

- **Semantic units: Objects [M].** A VLM-derived instance and occlusion graph guides decomposition and per-layer vectorization. Locator: Secs. 3.1-3.3.
- **Organization: Completed layers [M].** Raster peeling reconstructs occluded content before layers are converted to vector paths. Locator: Secs. 3.2-3.3.
- **Compactness: NR.** Layer extraction is not by itself a source compactness constraint. Locator: Secs. 3-4.
- **Edit operations: NR.** Removing objects during intermediate raster peeling is not a demonstrated edit to the final SVG. Locator: Secs. 3.2, 4.
- **Non-target preservation: NR.** Final-SVG edit preservation is not separately established. Locator: Sec. 4.

<a id="e17"></a>
### E17. NeuralSVG

[NeuralSVG: An Implicit Representation for Text-to-Vector Generation](https://arxiv.org/html/2501.03992v1) · 2025 · Optimization.

- **Semantic units: NR.** Coarse-to-fine shape importance does not explicitly identify object or part units. Locator: Sec. 4.3.
- **Organization: Ordered shapes [M].** Shape dropout induces an ordered, truncatable representation; this is not a semantic layer hierarchy. Locator: Sec. 4.3.
- **Compactness: Truncation [M].** A learned representation can be rendered using fewer shapes. Locator: Sec. 4.3; Figs. 15-16.
- **Edit operations: NR.** Palette, background and aspect conditioning generate variants rather than establishing local edits to fixed SVG source. Locator: Secs. 4.4, 5.4.
- **Non-target preservation: NR.** No edit-specific non-target preservation test is established. Locator: Sec. 5.

<a id="e05"></a>
### E05. Semantic Simplification

[Layered Image Vectorization via Semantic Simplification](https://arxiv.org/html/2406.05404v2) · 2025 · Optimization.

- **Semantic units: Objects [MQ].** Macro-layer semantic masks associate primitives with objects; VeC measures path containment within those masks. Locator: Secs. 5.1, 7.2; Table 1.
- **Organization: Layers [M].** Structure construction precedes visual refinement of the layered representation. Locator: Secs. 5.1-5.2.
- **Compactness: Budget [M].** Comparisons use specified path budgets. VeC is a containment metric, not a file-size or path-count metric. Locator: Sec. 7.2; Figs. 11-12.
- **Edit operations: S [D].** Selected upper-layer primitives are recolored while retaining shading and texture. Locator: Sec. 7.2; Fig. 13.
- **Non-target preservation: NR.** The recoloring example does not separately score non-target content. Locator: Sec. 7.2.

<a id="e13"></a>
### E13. SVGDreamer++

[SVGDreamer++: Advancing Editability and Diversity in Text-Guided SVG Generation](https://arxiv.org/html/2411.17832v2) · 2025 · Optimization.

- **Semantic units: Objects/parts [M].** HIVE uses object and part masks to reduce cross-object path coupling. Locator: Sec. IV-A; Fig. 10.
- **Organization: Path sets [M].** Paths are aggregated by mask-aligned semantic units. Locator: Sec. IV-A.
- **Compactness: Pruning [M].** Adaptive control prunes low-opacity paths and also splits/clones paths; it does not monotonically minimize size. Locator: Sec. IV-B.
- **Edit operations: S,O [D].** Examples recolor clothing, replace weapons and recompose foreground objects with backgrounds. Locator: Sec. VI-A3; Fig. 9.
- **Non-target preservation: Recomposition [D].** Edited foreground objects are returned to existing backgrounds; this is qualitative evidence, without an isolated preservation score. Locator: Sec. VI-A3; Fig. 9.

<a id="e56"></a>
### E56. VectorPainter

[VectorPainter: Advanced Stylized Vector Graphics Synthesis Using Stroke-Style Priors](https://arxiv.org/html/2405.02962v4) · 2025 · Optimization.

- **Semantic units: NR.** Style strokes encode reference appearance, not semantic object identities. Locator: Sec. III.
- **Organization: Strokes.** Extracted quadratic Bezier strokes initialize the vector synthesis. Locator: Sec. III.
- **Compactness: NR.** Style and content losses are evaluated, without an exported-size compactness comparison. Locator: Secs. III-IV.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Sec. III; Sec. IV.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Sec. III; Sec. IV.

<a id="e14"></a>
### E14. CraftSVG

[CraftSVG: Multi-Object Text-to-SVG Synthesis via Layout Guided Diffusion](https://arxiv.org/html/2404.00412v3) · 2026 · Optimization.

- **Semantic units: FG/BG [M].** Separate foreground and background stroke abstractions are constructed; instance-level boxes are intermediate guidance. Locator: Sec. 3.4.
- **Organization: Separate sets [M].** Foreground and background abstractions are combined before final SVG refinement; exported nested groups are not established. Locator: Sec. 3.4.
- **Compactness: Suppression [M].** Low-probability background strokes are hidden by reducing their widths; physical deletion from code is not established. Locator: Sec. 3.4.
- **Edit operations: NR.** Generation at different budgets does not demonstrate a localized edit of an existing SVG. Locator: Sec. 4.
- **Non-target preservation: NR.** No edit-specific preservation test is established. Locator: Sec. 4.

<a id="e16"></a>
### E16. LiveSVG

[LiveSVG: Zero-Shot SVG Animation via Video Generation](https://arxiv.org/html/2605.30174v1) · 2026 · Optimization.

- **Semantic units: Motion objects [M].** An LLM assigns existing elements to semantic motion groups. Locator: Sec. 3.2.1.
- **Organization: SVG groups [M].** The input SVG is rewritten with flat group tags and consistent layer ordering. Locator: Sec. 3.2.1.
- **Compactness: NR.** Retaining source paths and adding animation is not a size-minimization objective. Locator: Secs. 3.2, 3.4.
- **Edit operations: G,A [D].** Group homographies and path offsets produce animation from an existing SVG. Locator: Secs. 3.4, 4.
- **Non-target preservation: NR.** Appearance consistency metrics do not separately evaluate unrelated non-target content. Locator: Sec. 4.

<a id="e18"></a>
### E18. SVG-VAE

[A Learned Representation for Scalable Vector Graphics](https://arxiv.org/html/1904.02632v1) · 2019 · Generative.

- **Semantic units: NR.** Glyph identity and global style conditioning do not identify editable subparts. Locator: Secs. 3.1-3.2.
- **Organization: Commands.** An image-derived font-style latent and class label condition an SVG command decoder. Locator: Secs. 3.1-3.2.
- **Compactness: NR.** Filtering training examples to fewer than 50 commands is not an output simplification mechanism. Locator: Sec. 3.1.
- **Edit operations: NR.** Style propagation and latent analogies generate whole glyphs rather than localized changes to fixed SVG source. Locator: Secs. 4.2-4.3.
- **Non-target preservation: NR.** Non-target content within an edited glyph is not separately evaluated. Locator: Sec. 4.

<a id="e20"></a>
### E20. DeepSVG

[DeepSVG: A Hierarchical Generative Network for Vector Graphics Animation](https://arxiv.org/html/2007.11301v3) · 2020 · Generative.

- **Semantic units: NR.** The path/command hierarchy is neural architecture, not explicit semantic object grouping in the exported SVG. Locator: Sec. 3.3.
- **Organization: Paths.** Paths are decoded independently within the two-level model; nested SVG groups are not established. Locator: Sec. 3.3.
- **Compactness: Preprocessing [M].** Path simplification is applied during dataset preparation, not guaranteed by a downstream edit. Locator: Sec. 3.1.
- **Edit operations: G,A [D].** Keyframe interpolation and path-latent translations are demonstrated on SVGs. Locator: Secs. 4.2-4.3; appendix Fig. 17.
- **Non-target preservation: NR.** Path manipulation examples do not separately quantify preservation of non-target source or pixels. Locator: Fig. 17; Sec. 4.2.

<a id="e19"></a>
### E19. Im2Vec

[Im2Vec: Synthesizing Vector Graphics without Vector Supervision](https://arxiv.org/html/2102.02798v3) · 2021 · Generative.

- **Semantic units: NR.** Decoded paths are not guaranteed to align with semantic parts. Locator: Sec. 3.1.3.
- **Organization: Depth layers [M].** An RNN predicts paths with scalar depths for back-to-front compositing. Locator: Sec. 3.1.3.
- **Compactness: Adaptive points [M].** The decoder predicts the number of control points required for each path. Locator: Sec. 3.2.
- **Edit operations: NR.** Interpolation and shape correspondences do not establish a localized edit task. Locator: Secs. 3.4, 4.
- **Non-target preservation: NR.** No edit-specific preservation test is established. Locator: Sec. 4.

<a id="e21"></a>
### E21. IconShop

[IconShop: Text-Guided Vector Icon Synthesis with Autoregressive Transformers](https://arxiv.org/html/2304.14400v4) · 2023 · Generative.

- **Semantic units: NR.** Path spans need not correspond to semantic object or part labels. Locator: Sec. 3.
- **Organization: Paths.** The representation is an SVG path-command sequence. Locator: Secs. 3.1-3.3.
- **Compactness: Preprocessing [M].** The training SVGs are simplified and normalized; this is preprocessing evidence. Locator: Sec. 4.1.
- **Edit operations: G,O [D].** Causal masking supports replacing selected path spans with random or text-guided completions. Locator: Sec. 5.1; Fig. 7.
- **Non-target preservation: Fixed context [M].** Left/right source context is retained while the masked span is generated; changed paths may still affect rendered non-target regions. Locator: Sec. 3.3.

<a id="e44"></a>
### E44. DeepIcon

[DeepIcon: A Hierarchical Network for Layer-Wise Icon Vectorization](https://arxiv.org/html/2410.15760v1) · 2024 · Generative.

- **Semantic units: Shapes [D].** Qualitative path decomposition recovers complete overlapping shapes; this is demonstrated shape correspondence, not a semantic grouping guarantee. Locator: Sec. IV; Fig. 4.
- **Organization: Paths/commands [M].** The structure decoder predicts path embeddings and visibility; a second decoder emits commands. This neural hierarchy does not establish exported XML groups. Locator: Sec. III-B.
- **Compactness: Visibility cap [M].** Predicts visibility for up to eight paths, controlling the number of active output paths. Locator: Sec. III-B.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. III-IV.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. III-IV.

<a id="e49"></a>
### E49. Dual-domain diffusion

[Vector Graphics Generation via Mutually Impulsed Dual-domain Diffusion](https://openaccess.thecvf.com/content/CVPR2024/papers/Zhao_Vector_Graphics_Generation_via_Mutually_Impulsed_Dual-domain_Diffusion_CVPR_2024_paper.pdf) · 2024 · Generative.

- **Semantic units: NR.** Cross-domain feature alignment and shape priors do not assign semantic part labels. Locator: Sec. 3.
- **Organization: Paths.** Represents vector images with drawing commands and coordinate parameters. Locator: Sec. 3.1.
- **Compactness: NR.** Shape-prior regularization controls geometry; no exported path/code-size reduction is established. Locator: Secs. 3-4.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 3-4.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e22"></a>
### E22. StrokeNUWA

[StrokeNUWA: Tokenizing Strokes for Vector Graphic Synthesis](https://arxiv.org/html/2401.17093v1) · 2024 · Generative.

- **Semantic units: NR.** Learned stroke tokens do not establish object or part correspondence. Locator: Sec. 3.2.
- **Organization: Paths.** Compressed latent tokens decode into SVG paths; they are not exported reusable SVG components. Locator: Secs. 3.1-3.2.
- **Compactness: NR.** Reported compression concerns internal token sequences, not demonstrated source-level path or file simplification. Locator: Sec. 3.2; Table 2.
- **Edit operations: NR.** Text-to-SVG evaluation does not establish a local editing operation. Locator: Sec. 4.
- **Non-target preservation: NR.** No edit-specific non-target preservation test is established. Locator: Sec. 4.

<a id="e45"></a>
### E45. SuperSVG

[SuperSVG: Superpixel-Based Scalable Vector Graphics Synthesis](https://openaccess.thecvf.com/content/CVPR2024/papers/Hu_SuperSVG_Superpixel-based_Scalable_Vector_Graphics_Synthesis_CVPR_2024_paper.pdf) · 2024 · Generative.

- **Semantic units: NR.** Superpixels reflect low-level color/texture similarity rather than semantic objects or parts. Locator: Sec. 3.1.
- **Organization: Paths.** Vectorizes superpixels separately and assembles predicted paths. Locator: Secs. 3.1-3.3.
- **Compactness: Path budget [Q].** Reports reconstruction under multiple explicit output-path budgets; this is a fidelity/budget comparison. Locator: Sec. 4.2; Fig. 6.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 3-4.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e46"></a>
### E46. SVGFusion

[SVGFusion: A VAE-Diffusion Transformer for Vector Graphic Generation](https://arxiv.org/html/2412.10437v3) · 2024 · Generative.

- **Semantic units: Geom./parts [D].** Native geometric primitives and extracted clock components support recognizable geometric/part-level manipulation in examples. Locator: Appendix; Fig. S6.
- **Organization: Ordered shapes [M].** Models ordered primitives and occlusion; evidence does not establish a universal semantic XML hierarchy. Locator: Sec. 3; rendering-sequence modeling.
- **Compactness: Normalize [M].** Canonicalizes equivalent primitives before learning; latent compression alone is not exported-source compression. Locator: Appendix; Fig. S4.
- **Edit operations: G,S,O [D].** Demonstrates fill changes, clock-hand coordinate edits and recomposition of extracted components. Locator: Appendix; Fig. S6.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4; Appendix.

<a id="e48"></a>
### E48. VecFusion

[VecFusion: Vector Font Generation with Diffusion](https://arxiv.org/html/2312.10540v2) · 2024 · Generative.

- **Semantic units: NR.** Font class/style conditions do not label semantic subparts in exported glyphs. Locator: Sec. 3.
- **Organization: Glyph paths [M].** Path-membership indices assign control points to reconstructed vector contours. Locator: Sec. 3.
- **Compactness: Point counts [Q].** Evaluates the difference between predicted and artist-made control-point counts; this is not a common cross-paper metric. Locator: Sec. 4; Tables 1-2.
- **Edit operations: G,S [D].** Interpolates source-font style embeddings to vary glyph geometry and style; this does not preserve local source identities. Locator: Sec. 4; Fig. 9.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e54"></a>
### E54. CustomSVG

[Style Customization of Text-to-Vector Generation with Image Diffusion Priors](https://arxiv.org/html/2505.10558v1) · 2025 · Generative.

- **Semantic units: Path shapes [D].** Qualitative outputs exhibit meaningful complete path shapes; path-FID is not treated as semantic-label accuracy. Locator: Sec. 6.1; Figs. 4, 9.
- **Organization: Ordered paths [M].** Path latents retain per-path color, geometry and drawing order, without proof of exported semantic groups. Locator: Sec. 4.1.
- **Compactness: NR.** Path-level latent compactness is not a verified decrease in exported SVG size. Style customization generates new SVGs rather than editing fixed source elements. Locator: Secs. 4-6.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 4-6.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 4-6.

<a id="e51"></a>
### E51. Decomate

[Decomate: Leveraging Generative Models for Co-Creative SVG Animation](https://arxiv.org/html/2511.06297v1) · 2025 · Generative.

- **Semantic units: Parts [MD].** An MLLM restructures SVGs into named animation-relevant parts, refined through user feedback. Locator: Sec. 3; Figs. 1-2.
- **Organization: Groups [M].** Explicit semantic groups are passed to the animation-generation stage. Locator: Sec. 3.
- **Compactness: NR.** No path, control-point or exported-code compactness analysis is established. Locator: Secs. 3-4.
- **Edit operations: A [D].** The system produces HTML/CSS/JS animation for existing SVG groups and supports iterative user refinement. Locator: Secs. 3-4; Fig. 2.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e25"></a>
### E25. LLM4SVG

[Empowering LLMs to Understand and Generate Complex Vector Graphics](https://arxiv.org/html/2412.11102v3) · 2025 · Generative.

- **Semantic units: NR.** Group-related training tasks do not demonstrate reliable semantic grouping in generated output. Locator: Sec. 3.
- **Organization: Native elements.** The model handles SVG tags and attributes. Locator: Sec. 3.
- **Compactness: Preprocessing [M].** Lossless cleaning removes redundant source attributes and unused content in training data. Locator: Sec. 3.
- **Edit operations: NR.** Iterative language editing is discussed as future work rather than a validated existing-SVG editing task. Locator: Conclusion and experiments.
- **Non-target preservation: NR.** No edit-specific preservation evaluation is established. Locator: Experiments.

<a id="e52"></a>
### E52. Math-diagram pipeline

[From Text to Visuals: Using LLMs to Generate Math Diagrams with Vector Graphics](https://arxiv.org/html/2503.07429v1) · 2025 · Generative.

- **Semantic units: Geom./text [D].** Generated math diagrams use recognizable circles, rectangles and labels; the evidence concerns diagram entities, not arbitrary-object grouping. Locator: Sec. 6; Figs. 3-4.
- **Organization: SVG code.** Prompting emits SVG code for mathematical hint diagrams. Locator: Sec. 3.
- **Compactness: NR.** No exported-source compactness control or measurement is established. Locator: Secs. 3-6.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 3-6.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-6.

<a id="e26"></a>
### E26. OmniSVG

[OmniSVG: A Unified Scalable Vector Graphics Generation Model](https://arxiv.org/html/2504.06263v3) · 2025 · Generative.

- **Semantic units: NR.** Colored path tokens do not explicitly represent semantic groups. Locator: Secs. 3-4.
- **Organization: Paths.** SVGs are normalized to path commands and colors. Locator: Secs. 3-4.
- **Compactness: NR.** Coordinate-pair tokenization shortens internal sequences; this alone does not reduce decoded path complexity. Locator: Sec. 4.
- **Edit operations: NR.** Text/image-conditioned generation is not an existing-SVG editing task. Locator: Experiments.
- **Non-target preservation: NR.** No edit-specific preservation evaluation is established. Locator: Experiments.

<a id="e53"></a>
### E53. RLRF

[Rendering-Aware Reinforcement Learning for Vector Graphics Generation](https://arxiv.org/html/2505.20793v2) · 2025 · Generative.

- **Semantic units: NR.** Rendering-aware rewards improve visual agreement but do not directly verify semantic source decomposition. Locator: Secs. 3-5.
- **Organization: SVG code.** VLMs emit SVG program tokens and receive rendering feedback. Locator: Sec. 3.
- **Compactness: Code length [Q].** A length-deviation reward and code-efficiency measurement compare generated SVG token lengths with references. Locator: Sec. 3.2; Table 1.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 3-5.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-5.

<a id="e24"></a>
### E24. StarVector

[StarVector: Generating Scalable Vector Graphics Code from Images and Text](https://arxiv.org/html/2312.11556v4) · 2025 · Generative.

- **Semantic units: Geom./text [D].** Recognizable geometric shapes and text are mapped to corresponding native SVG primitives; object grouping is not established. Locator: Fig. 2; Sec. 4.
- **Organization: Native elements.** The model generates SVG markup, including shape and text elements. Locator: Sec. 4.
- **Compactness: Code size [Q].** Output code length is reported alongside reconstruction metrics; values are protocol-dependent. Locator: Sec. 6; Table 1.
- **Edit operations: NR.** Native editable primitives alone do not establish an editing experiment. Locator: Sec. 6.
- **Non-target preservation: NR.** No edit-specific non-target preservation evaluation is established. Locator: Sec. 6.

<a id="e23"></a>
### E23. SVGBuilder

[SVGBuilder: Component-Based Colored SVG Generation with Text-Guided Autoregressive Transformers](https://arxiv.org/html/2412.10488v4) · 2025 · Generative.

- **Semantic units: NR.** A component is a normalized path, not necessarily a semantic object or part. Locator: Methodology: Component Library Construction.
- **Organization: Paths.** SVG groups are flattened during preparation; library identifiers are not proof of exported SVG reuse or groups. Locator: Appendix B: Remove <g> Tags.
- **Compactness: NR.** Deduplicating the internal path library reduces vocabulary redundancy, not necessarily the generated SVG source. Locator: Methodology: Component Library Construction.
- **Edit operations: NR.** Composition from a library is not a demonstrated edit of an existing SVG. Locator: Experiments.
- **Non-target preservation: NR.** No edit-specific preservation test is established. Locator: Experiments.

<a id="e27"></a>
### E27. SVGen

[SVGen: Interpretable Vector Graphics Generation with Large Language Models](https://arxiv.org/html/2508.09168v1) · 2025 · Generative.

- **Semantic units: NR.** Reasoning plans and integrity rewards do not establish semantic correspondence of output paths. Locator: Sec. 3.
- **Organization: Paths.** The dataset is normalized to SVG path representations. Locator: Sec. 3.
- **Compactness: Count matching [M].** A path-quantity reward matches reference counts; it does not simply minimize path count. Locator: Sec. 4.3.
- **Edit operations: NR.** The paper establishes text-to-SVG generation rather than localized editing of input SVGs. Locator: Experiments.
- **Non-target preservation: NR.** No edit-specific preservation test is established. Locator: Experiments.

<a id="e28"></a>
### E28. SVGThinker

[SVGThinker: Instruction-Aligned and Reasoning-Driven Text-to-SVG Generation](https://arxiv.org/html/2509.24299v1) · 2025 · Generative.

- **Semantic units: NR.** Sequential visual reasoning does not by itself establish semantic object grouping in output code. Locator: Secs. 3-4.
- **Organization: Native elements.** The generated SVG uses several native primitive types. Locator: Sec. 4; Table 1.
- **Compactness: File/primitive size [Q].** File size and primitive counts are reported; different primitive types are not equivalent units of complexity. Locator: Table 1.
- **Edit operations: NR.** The illustrated changes modify generation prompts; fixed existing-SVG source is not established as input. Locator: Sec. 4; Fig. 5.
- **Non-target preservation: NR.** Prompt variations do not establish preservation of non-target source. Locator: Fig. 5.

<a id="e55"></a>
### E55. SwiftSketch

[SwiftSketch: A Diffusion Model for Image-to-Vector Sketch Generation](https://arxiv.org/html/2502.08642v1) · 2025 · Generative.

- **Semantic units: NR.** Image-conditioned stroke generation does not assign object/part IDs. Locator: Sec. 4.
- **Organization: Strokes.** Diffusion predicts cubic Bezier stroke control points. Locator: Sec. 4.
- **Compactness: Stroke budget [M].** The output is parameterized as a fixed-size set of strokes; fast inference is not source compactness. Locator: Sec. 4.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 4-6.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 4-6.

<a id="e57"></a>
### E57. VectorWeaver

[VectorWeaver: Transformers-Based Diffusion Model for Vector Graphics Generation](https://www.scitepress.org/Papers/2025/131851/131851.pdf) · 2025 · Generative.

- **Semantic units: NR.** The VAE/diffusion representation does not establish semantic output parts. Locator: Sec. 3.
- **Organization: Paths/commands [M].** Hierarchical decoders predict path embeddings, visibility and commands; no exported semantic hierarchy is established. Locator: Secs. 3.3-3.4.
- **Compactness: Visibility [M].** Path visibility flags determine which predicted paths are rendered. Locator: Sec. 3.4; Fig. 4.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 3-4.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e30"></a>
### E30. vHector

[vHector and HeisenVec: Scalable Vector Graphics Generation Through Large Language Models](https://proceedings.neurips.cc/paper_files/paper/2025/file/20b5750c81b8ef055bd99b4915fe29a3-Paper-Datasets_and_Benchmarks_Track.pdf) · 2025 · Generative.

- **Semantic units: NR.** Normalized paths have no explicit semantic part labels. Locator: Preprocessing; Fig. 5.
- **Organization: Paths.** Shape primitives are converted to paths with inline styles and transforms. Locator: Fig. 5.
- **Compactness: NR.** A dedicated vocabulary shortens model sequences, not necessarily the decoded source. Locator: Tokenization section.
- **Edit operations: NR.** The evaluated task is text-to-SVG generation, not editing an existing SVG. Locator: Experiments.
- **Non-target preservation: NR.** No edit-specific preservation test is established. Locator: Experiments.

<a id="e61"></a>
### E61. CTRL-S

[Reliable Reasoning in SVG-LLMs via Multi-Task Multi-Reward Reinforcement Learning](https://arxiv.org/html/2603.16189v1) · 2026 · Generative.

- **Semantic units: Step/group [M].** Training aligns each reasoning step with an SVG group; semantic correctness of every grouping is not separately verified. Locator: Sec. 3: SFT.
- **Organization: Groups [M].** The model is trained to emit explicit group-level SVG blocks. Locator: Sec. 3.
- **Compactness: Code length [Q].** Code-efficiency rewards and reward ablations track generated output length. Locator: Sec. 3; Table 3.
- **Edit operations: G,S [D].** Demonstrates corrections to malformed geometry and appearance in existing SVG code; global reconstruction scores do not isolate non-target preservation. Locator: Sec. 4; Fig. 3(c).
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e59"></a>
### E59. DuetSVG

[DuetSVG: Unified Multimodal SVG Generation with Internal Visual Guidance](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_DuetSVG_Unified_Multimodal_SVG_Generation_with_Internal_Visual_Guidance_CVPR_2026_paper.pdf) · 2026 · Generative.

- **Semantic units: NR.** Internal visual guidance is not evidence of semantic identities in the exported SVG. Locator: Sec. 3.
- **Organization: Commands.** Generates SVG tokens coupled to image tokens; the backbone is a multimodal autoregressive generator. Locator: Sec. 3.1.
- **Compactness: NR.** Token representation and resampling gains do not establish an exported-source compactness result. Locator: Secs. 3-4.
- **Edit operations: G,S,O [D].** A downstream fine-tuned extension demonstrates SVG completion and instruction editing, including content changes. Locator: Sec. 4.4; Fig. 8.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e60"></a>
### E60. HiVG

[Hierarchical SVG Tokenization: Learning Compact Visual Programs for Scalable Vector Graphics Modeling](https://arxiv.org/html/2604.05072v2) · 2026 · Generative.

- **Semantic units: NR.** Geometry-constrained segment tokens are not object/part annotations. Locator: Sec. 3.
- **Organization: SVG code.** A hierarchical tokenizer groups executable command/parameter sequences, then decodes to SVG source. Locator: Sec. 3.
- **Compactness: NR.** Measured token reduction concerns the model tokenizer, not a reduction in decoded SVG paths or source size. Locator: Sec. 4; Fig. 1.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 3-4.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e31"></a>
### E31. InternSVG

[InternSVG: Towards Unified SVG Tasks with Multimodal Large Language Models](https://arxiv.org/html/2510.11341v4) · 2026 · Generative.

- **Semantic units: NR.** Preserving group markup in data does not establish semantic object alignment in generated outputs. Locator: Sec. 3.1.
- **Organization: Native elements.** The representation retains SVG tags, attributes and group structure. Locator: Sec. 3.1.
- **Compactness: Code size [Q].** The image-to-SVG comparison reports output code length; internal tokenizer compression is a separate mechanism. Locator: Sec. 5.2; Table 2.
- **Edit operations: G,S,O [Q].** An input SVG and instruction define edits to color, geometry, quantity and semantics, evaluated on SArena-Icon. Locator: Secs. 3.1.1, 3.2.1; Table 2.
- **Non-target preservation: NR.** DINO, SSIM, LPIPS and PSNR compare complete edited images, not isolated non-target regions. Locator: Sec. 3.2.1; Table 2.

<a id="e63"></a>
### E63. LVGM

[Stroke Modeling Enables Vectorized Character Generation with Large Vectorized Glyph Model](https://openaccess.thecvf.com/content/WACV2026/papers/Zhang_Stroke_Modeling_Enables_Vectorized_Character_Generation_with_Large_Vectorized_Glyph_WACV_2026_paper.pdf) · 2026 · Generative.

- **Semantic units: Glyph strokes [M].** The representation explicitly models strokes within Chinese glyphs, beyond treating a glyph as one image. Locator: Sec. 3.2.
- **Organization: Stroke sequence [M].** Stroke embeddings decode into vector parameters and are assembled into characters/verses; this does not establish semantic XML groups. Locator: Sec. 3; Fig. 2.
- **Compactness: NR.** Stroke-embedding compression is internal; exported SVG compactness is not separately established. Locator: Secs. 3-4.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 3-4.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e29"></a>
### E29. Reason-SVG

[Reason-SVG: Enhancing Structured Reasoning for Vector Graphics Generation with Reinforcement Learning](https://arxiv.org/html/2505.24499v2) · 2026 · Generative.

- **Semantic units: NR.** Drawing-with-Thought structures the rationale, not necessarily the generated source units. Locator: Sec. 4.1.
- **Organization: Native elements.** The model produces SVG code following a rationale. Locator: Secs. 3.1, 4.
- **Compactness: NR.** Format, renderability, alignment and aesthetic rewards do not directly establish source compactness. Locator: Sec. 4.2.
- **Edit operations: NR.** Generation quality is evaluated without a localized input-SVG edit protocol. Locator: Sec. 5.
- **Non-target preservation: NR.** No edit-specific non-target preservation test is established. Locator: Sec. 5.

<a id="e62"></a>
### E62. SliDer

[Semantic Document Derendering: SVG Reconstruction via Vision-Language Modeling](https://arxiv.org/html/2511.13478v1) · 2026 · Generative.

- **Semantic units: Text/images [M].** Reconstructs document text and image assets as separate entities; image assets remain raster crops. Locator: Secs. 3-4.
- **Organization: Assets [M].** SVG contains text objects and references to extracted PNG assets. Locator: Secs. 3-4; Fig. 2.
- **Compactness: Text merging [M].** Preprocessing merges text fragments into coherent text objects. This is a data-normalization step, not an output-size evaluation. Locator: Sec. 5: asset grouping.
- **Edit operations: G,S,O [D].** Shows downstream slide editing such as figure placement and text changes on the reconstructed asset-based SVG. Locator: Fig. 1.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-6.

<a id="e32"></a>
### E32. VAnim

[VAnim: Rendering-Aware Sparse State Modeling for Structure-Preserving Vector Animation](https://arxiv.org/html/2605.01517v1) · 2026 · Generative.

- **Semantic units: NR.** Persistent node IDs identify input elements; automatic semantic object grouping is not established. Locator: Secs. 3.1-3.3.
- **Organization: DOM/IDs [M].** Animation states refer to existing source elements by persistent identifiers. Locator: Secs. 3.1-3.3.
- **Compactness: Sparse updates [M].** Only changing animation fields are encoded; this concerns animation updates, not static-SVG minimization. Locator: Sec. 2.2; Secs. 3.2-3.3.
- **Edit operations: G,A [D].** Instructions animate and deform an existing static SVG through predicted sparse states. Locator: Sec. 4.3.
- **Non-target preservation: Fixed fields [M].** Fields not participating in an update are retained; global identity metrics are not non-target pixel guarantees. Locator: Sec. 2.2; Secs. 3.2-3.3.

<a id="e64"></a>
### E64. VecGlypher

[VecGlypher: Unified Vector Glyph Generation with Language Models](https://openaccess.thecvf.com/content/CVPR2026/papers/Huang_VecGlypher_Unified_Vector_Glyph_Generation_with_Language_Models_CVPR_2026_paper.pdf) · 2026 · Generative.

- **Semantic units: NR.** Language/style attributes condition glyph generation without identifying sub-glyph semantic units. Locator: Sec. 3.
- **Organization: Glyph paths.** Directly decodes SVG path outlines. Locator: Sec. 3.
- **Compactness: NR.** Direct generation without a raster intermediary or simplifier does not itself establish compact exported outlines. Locator: Secs. 3-4.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 3-4.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e65"></a>
### E65. Vector Calligrapher

[Vector Calligrapher: Generating Scalable Vector Graphics via Structured Linguistic Supervision](https://aclanthology.org/2026.acl-long.511.pdf) · 2026 · Generative.

- **Semantic units: NR.** Linguistic style axes guide font appearance; they do not label exported glyph subparts. Locator: Sec. 4.
- **Organization: Glyph paths.** Uses serialized SVG path commands with resolution-independent tokens. Locator: Sec. 4.1.
- **Compactness: NR.** The characters-per-token/information-density comparison measures tokenization, not compactness of the final SVG source. Locator: Sec. 6.3.2.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 4-6.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 4-6.

<a id="e66"></a>
### E66. Vector Prism

[Vector Prism: Animating Vector Graphics by Stratifying Semantic Structure](https://openaccess.thecvf.com/content/CVPR2026/papers/Yun_Vector_Prism_Animating_Vector_Graphics_by_Stratifying_Semantic_Structure_CVPR_2026_paper.pdf) · 2026 · Generative.

- **Semantic units: Parts [Q].** Infers semantic labels for primitives and evaluates grouping coherence with a clustering measure. Locator: Sec. 3.3; Sec. 5.2.
- **Organization: Groups/classes [M].** Assigns classes and regroups primitives by semantic label while preserving paint order and checking overlap. Locator: Sec. 3.3.
- **Compactness: NR.** CSS animation is described as compact, but a source-size control or quantitative compactness comparison is not established. Locator: Secs. 3-5.
- **Edit operations: A [DQ].** Generates and evaluates CSS animation on the restructured input SVG. Locator: Secs. 3.4, 4.
- **Non-target preservation: Restructuring [M].** The regrouping algorithm propagates attributes and checks overlaps to retain the initial appearance. This covers restructuring, not a guarantee that later animation preserves all non-target pixels. Locator: Sec. 3.3.

<a id="e67"></a>
### E67. VectorArk

[VectorArk: Learning Practical Image Vectorization with Rounded Polygon Representation](https://openaccess.thecvf.com/content/CVPR2026/papers/Gehlaut_VectorArk_Learning_Practical_Image_Vectorization_with_Rounded_Polygon_Representation_CVPR_2026_paper.pdf) · 2026 · Generative.

- **Semantic units: Shape parts [D].** Qualitative examples decompose recognizable components (e.g. the water-gun shell); no object-label guarantee is provided. Locator: Sec. 4.3 (qualitative ablation).
- **Organization: Ordered paths [M].** Rounded polygons are converted to SVG, followed by recoloring and z-order post-processing. Locator: Sec. 3.
- **Compactness: Line/arc fit [M].** Near-lossless line/arc fitting reduces geometric representation complexity; internal tokenization efficiency is not counted as exported-code size. Locator: Sec. 3.1; Figs. 4-5.
- **Edit operations: NR.** The inspected method/results do not establish an operation on an existing SVG or extracted component; generation or conditioning alone does not qualify. Locator: Secs. 3-4.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e68"></a>
### E68. VectorGym / Gym RL

[VectorGym: A Multitask Benchmark for SVG Code Generation, Sketching, and Editing](https://arxiv.org/html/2603.29852v2) · 2026 · Generative.

- **Semantic units: NR.** Multi-task rewards do not directly verify semantic source decomposition. Locator: Sec. 3.4.
- **Organization: SVG code.** The Gym RL baseline emits SVG code using a multimodal language model. Locator: Sec. 3.4.
- **Compactness: NR.** Rendering and task rewards do not establish explicit compactness of exported source. Locator: Secs. 3.4-3.5.
- **Edit operations: G,S,O [Q].** The Gym model is evaluated on instruction-based SVG edits. Reported whole-image and judge scores do not isolate non-target regions. Locator: Sec. 5.2; Table 2.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-5.

<a id="e37"></a>
### E37. DeepVecFont

[DeepVecFont: Synthesizing High-quality Vector Fonts via Dual-modality Learning](https://arxiv.org/html/2110.06688v1) · 2021 · Hybrid.

- **Semantic units: NR.** Glyph class and style condition generation; no semantic decomposition of an individual glyph is established. Locator: Sec. 3.1.
- **Organization: Commands.** Move, line and curve commands encode multiple closed glyph contours. Locator: Secs. 3.1, 3.5.
- **Compactness: Commands [Q].** Counts generated drawing commands against human-designed fonts, directly measuring outline compactness. Locator: Sec. 4.5; Fig. 15.
- **Edit operations: G,S [D].** Interpolation between source-font embeddings changes the geometry and style of reconstructed glyph outlines; this is latent interpolation, not source-local editing. Locator: Sec. 4.6.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e40"></a>
### E40. DiagrammerGPT

[DiagrammerGPT: Generating Open-Domain, Open-Platform Diagrams via LLM Planning](https://arxiv.org/html/2310.12128v2) · 2024 · Hybrid.

- **Semantic units: Objects/text [D].** The Inkscape extension renders object, relation and label plans as vector diagrams; the main DiagramGLIGEN pipeline remains raster. Locator: Sec. 5.4; Fig. 7.
- **Organization: SVG extension [D].** Plans can be translated into Inkscape code. This is evidence for the SVG extension, not a claim about raster DiagramGLIGEN outputs. Locator: Sec. 5.4; Fig. 7.
- **Compactness: NR.** No SVG source-size or primitive-count evaluation is reported for the vector extension. Locator: Sec. 5.4.
- **Edit operations: G,O [D].** Users alter object positions and diagram plans through vector platforms and regenerate diagrams; the workflow is demonstrated, but source identity is not tracked. Locator: Sec. 5.4; Fig. 8.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Sec. 5.4.

<a id="e47"></a>
### E47. T2V-NPR

[Text-to-Vector Generation with Neural Path Representation](https://arxiv.org/html/2405.10317v2) · 2024 · Hybrid.

- **Semantic units: Path semantics [Q].** Reports a path/layer semantic-quality measure; this is an author-defined proxy, not object-ID accuracy. Locator: Sec. 6.1; Table 1.
- **Organization: Layers [M].** A second layer-wise vectorization stage organizes the generated neural paths. Locator: Sec. 5.2.
- **Compactness: Path budget [Q].** Measures path-count simplicity and demonstrates explicit path budgets. Locator: Secs. 6.1, 7.1; Table 1; Fig. 11.
- **Edit operations: A [D].** Animates an initial SVG through temporal path optimization. Exemplar-conditioned regeneration in Sec. 7.3 is not counted as source-local editing. Locator: Sec. 7.5.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 5-7.

<a id="e33"></a>
### E33. Chat2SVG

[Chat2SVG: Vector Graphics Generation with Large Language Models and Image Diffusion Models](https://arxiv.org/html/2411.16602v2) · 2025 · Hybrid.

- **Semantic units: Objects [M].** The initial SVG template attaches semantic identifiers to its shapes. Locator: Sec. 3.1.
- **Organization: Labeled paths [M].** Shape identifiers support selecting source units for iterative editing. Locator: Secs. 3.1, 3.3.
- **Compactness: NR.** Curvature regularization and increased control-point density do not directly minimize output size. Locator: Sec. 3.2.
- **Edit operations: G,S,O [D].** Multi-round instructions modify, delete and add shapes in an existing SVG. Locator: Secs. 3.3, 4.3.
- **Non-target preservation: Frozen shapes [M].** Only changed shapes are optimized during an edit; unchanged source shapes are preserved, without guaranteeing unchanged occluded pixels. Locator: Sec. 3.3.

<a id="e34"></a>
### E34. LayerTracer

[LayerTracer: Cognitive-Aligned Layered SVG Synthesis via Diffusion Transformer](https://arxiv.org/html/2502.01105v3) · 2025 · Hybrid.

- **Semantic units: Semantic layers [D].** Examples show separated semantic content in generated construction sequences and final layers. Locator: Sec. 4.2; Figs. 3-5.
- **Organization: Layers [M].** Differential raster layers are separately vectorized and merged into one SVG. Locator: Sec. 3.6.
- **Compactness: Shape count [Q].** Generated shape counts are reported; fewer shapes alone do not establish semantic correctness. Locator: Sec. 4.3; Tables 1-2.
- **Edit operations: NR.** Layered outputs and editability claims are not a demonstrated before/after editing protocol. Locator: Secs. 4.2-4.3.
- **Non-target preservation: NR.** No edit-specific non-target preservation test is established. Locator: Sec. 4.

<a id="e41"></a>
### E41. SVG-LLM analysis/pipeline

[An Investigation on LLMs' Visual Understanding Ability Using SVG for Image-Text Bridging](https://arxiv.org/html/2306.06094v2) · 2025 · Hybrid.

- **Semantic units: Geometry [D].** Synthetic SVG primitives correspond to recognizable shapes in the visual-prompting examples; this does not prove semantic decomposition of arbitrary images. Locator: Figs. 1, 5.
- **Organization: SVG code.** Existing LLMs process and transform SVG code; raster-to-SVG bridging uses segmentation/vectorization. Locator: Secs. 3-5.
- **Compactness: Mask budget [M].** The segmentation path keeps the twenty largest masks; this is an input-abstraction budget, not general SVG output compression. Locator: Appendix: raster-to-SVG conversion.
- **Edit operations: G,S [D].** Visual prompting applies demonstrated shape, color and size transformations to a query SVG. Locator: Sec. 5; Fig. 5.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-5; Appendix.

<a id="e58"></a>
### E58. AutoFigure-Edit

[AutoFigure-Edit: Generating Editable Scientific Illustrations via Reference-Guided Styling](https://arxiv.org/html/2603.06674v1) · 2026 · Hybrid.

- **Semantic units: Text/elements [D].** The SVG conversion and editor expose illustration elements and text for manipulation; complex artwork need not have complete semantic segmentation. Locator: Sec. 3; system demonstration.
- **Organization: SVG elements [M].** Generated native SVG is loaded into an interactive editor. Locator: Sec. 3.
- **Compactness: NR.** Reported generation/evaluation results do not establish exported-source compactness. Locator: Secs. 3-4.
- **Edit operations: G,S,O [D].** The embedded editor supports modifying layout, visual attributes and diagram elements; deployment feedback evaluates usability. Locator: Sec. 3; system demonstration.
- **Non-target preservation: NR.** The inspected method/results do not establish preservation of untargeted source or visual content during an edit; whole-output reconstruction or style scores do not establish this property. Locator: Secs. 3-4.

<a id="e35"></a>
### E35. SemLayer

[SemLayer: Semantic-aware Generative Segmentation and Layer Construction for Abstract Icons](https://arxiv.org/html/2603.24039v1) · 2026 · Hybrid.

- **Semantic units: Parts [M].** Semantic segmentation identifies icon parts, followed by amodal completion. Locator: Secs. 3.2-3.4.
- **Organization: Completed layers [M].** Completed parts are assigned stacking order and assembled as layered SVGs. Locator: Secs. 3.3-3.4.
- **Compactness: NR.** Layer construction does not itself establish source-size minimization. Locator: Secs. 3, 5.
- **Edit operations: G,S,A [D].** Applications show recoloring, rotation, rescaling and animation of recovered components. Locator: Sec. 5.5; Fig. 6.
- **Non-target preservation: NR.** Editing examples are shown without a separate non-target preservation measurement or constraint. Locator: Sec. 5.5.

<a id="e69"></a>
### E69. Gradient meshes

[Image vectorization using optimized gradient meshes](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/imagevectorization_siggraph07.pdf) · 2007 · Context.

- **Semantic units: N/A.** Optimizes gradient meshes for image vectorization; the mesh renderer is not an SVG path representation. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.
- **Organization: N/A.** Optimizes gradient meshes for image vectorization; the mesh renderer is not an SVG path representation. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.
- **Compactness: N/A.** Optimizes gradient meshes for image vectorization; the mesh renderer is not an SVG path representation. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.
- **Edit operations: N/A.** Optimizes gradient meshes for image vectorization; the mesh renderer is not an SVG path representation. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.
- **Non-target preservation: N/A.** Optimizes gradient meshes for image vectorization; the mesh renderer is not an SVG path representation. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.

<a id="e70"></a>
### E70. Hierarchical diffusion curves

[Hierarchical diffusion curves for accurate automatic image vectorization](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/12/siggraphasia_dcv.pdf) · 2014 · Context.

- **Semantic units: N/A.** Constructs hierarchical diffusion curves for automatic vectorization; this PDE-based representation is not standard SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.
- **Organization: N/A.** Constructs hierarchical diffusion curves for automatic vectorization; this PDE-based representation is not standard SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.
- **Compactness: N/A.** Constructs hierarchical diffusion curves for automatic vectorization; this PDE-based representation is not standard SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.
- **Edit operations: N/A.** Constructs hierarchical diffusion curves for automatic vectorization; this PDE-based representation is not standard SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.
- **Non-target preservation: N/A.** Constructs hierarchical diffusion curves for automatic vectorization; this PDE-based representation is not standard SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.

<a id="e71"></a>
### E71. FIGR

[FIGR: Few-Shot Image Generation with Reptile](https://arxiv.org/html/1901.02199v1) · 2019 · Context.

- **Semantic units: N/A.** Introduces Reptile-trained GAN image generation and FIGR-8; the evaluated generator outputs raster images, not SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.
- **Organization: N/A.** Introduces Reptile-trained GAN image generation and FIGR-8; the evaluated generator outputs raster images, not SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.
- **Compactness: N/A.** Introduces Reptile-trained GAN image generation and FIGR-8; the evaluated generator outputs raster images, not SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.
- **Edit operations: N/A.** Introduces Reptile-trained GAN image generation and FIGR-8; the evaluated generator outputs raster images, not SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.
- **Non-target preservation: N/A.** Introduces Reptile-trained GAN image generation and FIGR-8; the evaluated generator outputs raster images, not SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; Secs. 3-5.

<a id="e72"></a>
### E72. SGP-Bench / SIT

[Can Large Language Models Understand Symbolic Graphics Programs?](https://arxiv.org/html/2408.08313v4) · 2025 · Context.

- **Semantic units: N/A.** Contributes SGP-Bench and Symbolic Instruction Tuning; SIT produces semantic answers, so SVG-output structure/editing columns are inapplicable. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; benchmark construction; Symbolic Instruction Tuning.
- **Organization: N/A.** Contributes SGP-Bench and Symbolic Instruction Tuning; SIT produces semantic answers, so SVG-output structure/editing columns are inapplicable. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; benchmark construction; Symbolic Instruction Tuning.
- **Compactness: N/A.** Contributes SGP-Bench and Symbolic Instruction Tuning; SIT produces semantic answers, so SVG-output structure/editing columns are inapplicable. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; benchmark construction; Symbolic Instruction Tuning.
- **Edit operations: N/A.** Contributes SGP-Bench and Symbolic Instruction Tuning; SIT produces semantic answers, so SVG-output structure/editing columns are inapplicable. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; benchmark construction; Symbolic Instruction Tuning.
- **Non-target preservation: N/A.** Contributes SGP-Bench and Symbolic Instruction Tuning; SIT produces semantic answers, so SVG-output structure/editing columns are inapplicable. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; benchmark construction; Symbolic Instruction Tuning.

<a id="e73"></a>
### E73. LottieGPT

[LottieGPT: Tokenizing Vector Animation for Autoregressive Generation](https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_LottieGPT_Tokenizing_Vector_Animation_for_Autoregressive_Generation_CVPR_2026_paper.pdf) · 2026 · Context.

- **Semantic units: N/A.** Introduces Lottie tokenization/modeling, LottieAnimation data and LottieBench. Even the static SVG-data evaluation predicts Lottie JSON, so native SVG-source columns are not applied. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; representation and dataset sections.
- **Organization: N/A.** Introduces Lottie tokenization/modeling, LottieAnimation data and LottieBench. Even the static SVG-data evaluation predicts Lottie JSON, so native SVG-source columns are not applied. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; representation and dataset sections.
- **Compactness: N/A.** Introduces Lottie tokenization/modeling, LottieAnimation data and LottieBench. Even the static SVG-data evaluation predicts Lottie JSON, so native SVG-source columns are not applied. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; representation and dataset sections.
- **Edit operations: N/A.** Introduces Lottie tokenization/modeling, LottieAnimation data and LottieBench. Even the static SVG-data evaluation predicts Lottie JSON, so native SVG-source columns are not applied. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; representation and dataset sections.
- **Non-target preservation: N/A.** Introduces Lottie tokenization/modeling, LottieAnimation data and LottieBench. Even the static SVG-data evaluation predicts Lottie JSON, so native SVG-source columns are not applied. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; representation and dataset sections.

<a id="e74"></a>
### E74. OmniLottie

[OmniLottie: Generating Vector Animations via Parameterized Lottie Tokens](https://openaccess.thecvf.com/content/CVPR2026/papers/Yang_OmniLottie_Generating_Vector_Animations_via_Parameterized_Lottie_Tokens_CVPR_2026_paper.pdf) · 2026 · Context.

- **Semantic units: N/A.** Generates parameterized Lottie animations and contributes MMLottie data/evaluation; the output format is not SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; representation and dataset sections.
- **Organization: N/A.** Generates parameterized Lottie animations and contributes MMLottie data/evaluation; the output format is not SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; representation and dataset sections.
- **Compactness: N/A.** Generates parameterized Lottie animations and contributes MMLottie data/evaluation; the output format is not SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; representation and dataset sections.
- **Edit operations: N/A.** Generates parameterized Lottie animations and contributes MMLottie data/evaluation; the output format is not SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; representation and dataset sections.
- **Non-target preservation: N/A.** Generates parameterized Lottie animations and contributes MMLottie data/evaluation; the output format is not SVG. The SVG-output comparison dimension is inapplicable; this is not a negative result about its native representation. Locator: Abstract; representation and dataset sections.

## Temporal coverage

Counts cover the 68 SVG-output method/system entries only; contextual N/A rows are excluded. A positive row has evidenced semantic units, explicit layers/groups/IDs beyond generic path order, or an operation on existing SVG content. This describes the cited corpus and cannot establish field-wide trends.

| Year | Audited | Documented structure or edit |
|---|---:|---:|
| 2016 | 1 | 1 |
| 2017 | 1 | 1 |
| 2019 | 1 | 0 |
| 2020 | 2 | 2 |
| 2021 | 2 | 2 |
| 2022 | 4 | 1 |
| 2023 | 6 | 4 |
| 2024 | 10 | 7 |
| 2025 | 24 | 14 |
| 2026 | 17 | 13 |

This citation-defined corpus cannot establish a field-wide trend. The explicit row-level inclusion flags and all cell evidence are available in [the JSON ledger](method-evidence.json).
