# Structure and editability: audited method comparison

All 31 entries of the previous method matrix, plus SGLIVE, NeuralSVG, LayerTracer and SemLayer. This 35-method audited comparison is a purposive subset of the survey corpus, not all cited works or all taxonomy entries.

The main text selects 15 methods to span differentiable optimization, layered reconstruction, semantic separation, neural path hierarchies, token compression, native code, instruction editing, animation and hybrid pipelines; this is not a leaderboard.

Checked: **2026-10-10**. Declared corpus search cutoff: **2026-07-26**. Checking current primary texts is a capability audit, not a new systematic literature search.

Original paper full texts checked for the five coded aspects; section/figure identifiers refer to the linked version as accessed. Evidence is a reading audit, not rerun experiments or independently validated source-code behavior. Source text hashes identify local extraction snapshots; copyrighted source dumps are not redistributed.

## Six columns

1. **Method (input):** identity and task input; it is not a capability score.
2. **Semantic units:** Meaningful correspondence of output units to objects, parts, foreground/background, or recognized geometry/text. Internal attention, reasoning and tokens alone do not qualify.
3. **Organization:** How output units are separated and related: paths, explicit layers, groups, persistent IDs or reusable components. Generic path order is not semantic hierarchy.
4. **Compactness:** Control or measurement of exported paths, control points, layers, code size, or sparse animation updates. Preprocessing and budgets are identified as such. Internal token compression alone is NR.
5. **Edit operations:** Concrete modification of an existing SVG or extracted SVG component: G geometry, S style, O object addition/deletion/replacement/recomposition, A animation. Prompt-only regeneration is excluded.
6. **Non-target preservation:** Evidence that an edit protects untargeted source or visual content. Fixed source is distinguished from rendered-pixel invariance; complete-image fidelity scores alone do not qualify.

**Evidence:** **M** = Reported representation or mechanism; **D** = Concrete qualitative output/operation demonstration; **Q** = Relevant quantitative evaluation in the original paper; not comparable across protocols; **NR** = Not established for this aspect in the inspected work, not evidence of inability.

I raster image; T text; S SVG; A audio; V video; class glyph label. Slash denotes alternatives, plus denotes combined inputs. This is a task summary, not an exhaustive interface specification.

## Complete matrix

* marks the 15 methods selected for the main text. Families describe the pipeline; hybrid methods also appear under relevant taxonomy facets.

| Method (input) | Semantic units | Organization | Compactness | Edit operations | Non-target preservation |
|---|---|---|---|---|---|
| [DiffVG](#e01) * (I/S) | NR | Paths | Budget [M] | G,S [D] | NR |
| [Photo2ClipArt](#e02) (I) | NR | Layers [M] | Layer penalty [M] | S,O [D] | NR |
| [LIVE](#e03) * (I) | NR | Layers [M] | Budget [M] | NR | NR |
| [Depth-aware vectorization](#e04) * (I) | NR | Completed layers [M] | Curve fitting [M] | G,O [D] | NR |
| [Semantic Simplification](#e05) * (I) | Objects [MQ] | Layers [M] | Budget [M] | S [D] | NR |
| [SGLIVE](#e06) (I) | NR | Gradient layers [M] | Budget [M] | NR | NR |
| [LayerPeeler](#e07) (I) | Objects [M] | Completed layers [M] | NR | NR | NR |
| [CLIPDraw](#e08) (T) | NR | Strokes | Budget [M] | NR | NR |
| [CLIPasso](#e09) (I) | NR | Strokes | Budget [M] | NR | NR |
| [CLIPascene](#e10) * (I) | FG/BG [M] | Separate sets [M] | Suppression [M] | S [D] | NR |
| [VectorFusion](#e11) (T) | NR | Paths | Budget [M] | NR | NR |
| [SVGDreamer](#e12) (T) | Objects [M] | Path sets [M] | Budget [M] | O [D] | NR |
| [SVGDreamer++](#e13) * (T) | Objects/parts [M] | Path sets [M] | Pruning [M] | S,O [D] | Recomposition [D] |
| [CraftSVG](#e14) (T) | FG/BG [M] | Separate sets [M] | Suppression [M] | NR | NR |
| [VectorTalker](#e15) (I+A) | Facial regions [M] | Layers [M] | NR | G,A [D] | Local support [M] |
| [LiveSVG](#e16) (S+T) | Motion objects [M] | SVG groups [M] | NR | G,A [D] | NR |
| [NeuralSVG](#e17) (T) | NR | Ordered shapes [M] | Truncation [M] | NR | NR |
| [SVG-VAE](#e18) (I/class) | NR | Commands | NR | NR | NR |
| [Im2Vec](#e19) (I) | NR | Depth layers [M] | Adaptive points [M] | NR | NR |
| [DeepSVG](#e20) * (S/class) | NR | Paths | Preprocessing [M] | G,A [D] | NR |
| [IconShop](#e21) * (T/S) | NR | Paths | Preprocessing [M] | G,O [D] | Fixed context [M] |
| [StrokeNUWA](#e22) * (T) | NR | Paths | NR | NR | NR |
| [SVGBuilder](#e23) (T) | NR | Paths | NR | NR | NR |
| [StarVector](#e24) * (T/I) | Geom./text [D] | Native elements | Code size [Q] | NR | NR |
| [LLM4SVG](#e25) (T/I) | NR | Native elements | Preprocessing [M] | NR | NR |
| [OmniSVG](#e26) (T/I) | NR | Paths | NR | NR | NR |
| [SVGen](#e27) (T) | NR | Paths | Count matching [M] | NR | NR |
| [SVGThinker](#e28) (T) | NR | Native elements | File/primitive size [Q] | NR | NR |
| [Reason-SVG](#e29) (T) | NR | Native elements | NR | NR | NR |
| [vHector](#e30) (T) | NR | Paths | NR | NR | NR |
| [InternSVG](#e31) * (T/I/S/V) | NR | Native elements | Code size [Q] | G,S,O [Q] | NR |
| [VAnim](#e32) * (S+T) | NR | DOM/IDs [M] | Sparse updates [M] | G,A [D] | Fixed fields [M] |
| [Chat2SVG](#e33) * (T/S) | Objects [M] | Labeled paths [M] | NR | G,S,O [D] | Frozen shapes [M] |
| [LayerTracer](#e34) * (T/I) | Semantic layers [D] | Layers [M] | Shape count [Q] | NR | NR |
| [SemLayer](#e35) * (I) | Parts [M] | Completed layers [M] | NR | G,S,A [D] | NR |

## Evidence by method

<a id="e01"></a>
### E01. DiffVG

[Differentiable vector graphics rasterization for editing and learning](https://people.csail.mit.edu/tzumao/diffvg/diffvg.pdf) · 2020 · Optimization.

- **Semantic units: NR.** Optimized paths need not correspond to semantic objects. Locator: Sec. 6.3.
- **Organization: Paths.** Differentiable rasterization operates on supplied vector primitives; generation does not impose semantic grouping. Locator: Secs. 3, 6.3.
- **Compactness: Budget [M].** Raster fitting uses a chosen number of curves; this is budget control, not a learned minimal representation. Locator: Sec. 6.3.
- **Edit operations: G,S [D].** Brush-driven opacity and geometry edits are demonstrated on existing vector graphics. Locator: Sec. 6.2; Fig. 11.
- **Non-target preservation: NR.** Geometry regularizers and preserved topology do not establish unchanged non-target source elements or pixels. Locator: Sec. 6.2.

<a id="e02"></a>
### E02. Photo2ClipArt

[Photo2ClipArt: Image Abstraction and Vectorization Using Layered Linear Gradients](https://www-sop.inria.fr/reves/Basilic/2017/FLB17/photo2clipart.pdf) · 2017 · Optimization.

- **Semantic units: NR.** Regions and gradient layers are not explicitly labeled object or part units. Locator: Method; Fig. 1.
- **Organization: Layers [M].** The representation decomposes appearance into ordered gradient-filled layers. Locator: Layer decomposition; Fig. 1.
- **Compactness: Layer penalty [M].** The simplicity term penalizes unnecessary layers, including excessive semitransparent decomposition. Locator: Energy formulation: simplicity term.
- **Edit operations: S,O [D].** The result is recolored and ladybug dots are replaced with stars. Locator: Fig. 1.
- **Non-target preservation: NR.** Editing examples do not provide an explicit non-target constraint or a dedicated preservation measurement. Locator: Fig. 1.

<a id="e03"></a>
### E03. LIVE

[Towards Layer-wise Image Vectorization](https://arxiv.org/html/2206.04655v1) · 2022 · Optimization.

- **Semantic units: NR.** Connected-component initialization and layer topology do not by themselves identify semantic objects. Locator: Secs. 3.2, 4.2.
- **Organization: Layers [M].** Progressive fitting and the crossing loss support layered paths. Locator: Secs. 3.1, 3.3, 4.2.
- **Compactness: Budget [M].** Paths are progressively added under a selected budget; visual quality is compared across budgets. Locator: Secs. 3.1, 4.1.
- **Edit operations: NR.** Layer visualizations and interpolation do not establish a localized edit to an existing SVG. Locator: Secs. 4.2-4.3.
- **Non-target preservation: NR.** No edit-specific non-target preservation test is established. Locator: Sec. 4.

<a id="e04"></a>
### E04. Depth-aware vectorization

[Image Vectorization with Depth: Convexified Shape Layers with Depth Ordering](https://arxiv.org/html/2409.06648v1) · 2025 · Optimization.

- **Semantic units: NR.** Automatic semantic grouping is not established; the paper discusses the need for additional prior knowledge. Locator: Sec. 6.5.
- **Organization: Completed layers [M].** A depth graph and occlusion-aware shape completion organize colored regions into layers. Locator: Secs. 2.1-2.4.
- **Compactness: Curve fitting [M].** Boundary curves are fitted to the reconstructed shapes; this controls geometric representation, not semantic complexity. Locator: Sec. 2.4.
- **Edit operations: G,O [D].** Deletion, insertion, translation and rotation are illustrated on reconstructed layers. Locator: Sec. 6.2; Figs. 12-13.
- **Non-target preservation: NR.** Occluded geometry improves exposed regions after manipulation, but does not constitute a non-target preservation score. Locator: Sec. 6.2.

<a id="e05"></a>
### E05. Semantic Simplification

[Layered Image Vectorization via Semantic Simplification](https://arxiv.org/html/2406.05404v2) · 2025 · Optimization.

- **Semantic units: Objects [MQ].** Macro-layer semantic masks associate primitives with objects; VeC measures path containment within those masks. Locator: Secs. 5.1, 7.2; Table 1.
- **Organization: Layers [M].** Structure construction precedes visual refinement of the layered representation. Locator: Secs. 5.1-5.2.
- **Compactness: Budget [M].** Comparisons use specified path budgets. VeC is a containment metric, not a file-size or path-count metric. Locator: Sec. 7.2; Figs. 11-12.
- **Edit operations: S [D].** Selected upper-layer primitives are recolored while retaining shading and texture. Locator: Sec. 7.2; Fig. 13.
- **Non-target preservation: NR.** The recoloring example does not separately score non-target content. Locator: Sec. 7.2.

<a id="e06"></a>
### E06. SGLIVE

[Segmentation-Guided Layer-Wise Image Vectorization with Gradient Fills](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/01546.pdf) · 2024 · Optimization.

- **Semantic units: NR.** Gradient-aware regions support initialization without semantic object labels. Locator: Secs. 3.2-3.3.
- **Organization: Gradient layers [M].** The method progressively adds radial-gradient-filled paths to form a layered representation. Locator: Secs. 3.1-3.4.
- **Compactness: Budget [M].** The schedule controls added path counts; gradients reduce the need for many flat-color paths. Locator: Secs. 3.1, 4.
- **Edit operations: NR.** The experiments concern vectorization rather than downstream edits to an existing SVG. Locator: Sec. 4.
- **Non-target preservation: NR.** No edit-specific non-target preservation test is established. Locator: Sec. 4.

<a id="e07"></a>
### E07. LayerPeeler

[LayerPeeler: Autoregressive Peeling for Layer-wise Image Vectorization](https://arxiv.org/html/2505.23740v3) · 2025 · Optimization.

- **Semantic units: Objects [M].** A VLM-derived instance and occlusion graph guides decomposition and per-layer vectorization. Locator: Secs. 3.1-3.3.
- **Organization: Completed layers [M].** Raster peeling reconstructs occluded content before layers are converted to vector paths. Locator: Secs. 3.2-3.3.
- **Compactness: NR.** Layer extraction is not by itself a source compactness constraint. Locator: Secs. 3-4.
- **Edit operations: NR.** Removing objects during intermediate raster peeling is not a demonstrated edit to the final SVG. Locator: Secs. 3.2, 4.
- **Non-target preservation: NR.** Final-SVG edit preservation is not separately established. Locator: Sec. 4.

<a id="e08"></a>
### E08. CLIPDraw

[CLIPDraw: Exploring Text-To-Drawing Synthesis Through Language-Image Encoders](https://arxiv.org/html/2106.14843v1) · 2022 · Optimization.

- **Semantic units: NR.** Global CLIP alignment does not create identified semantic source units. Locator: Sec. 3.
- **Organization: Strokes.** The representation is a collection of optimized strokes. Locator: Sec. 3.
- **Compactness: Budget [M].** The number of strokes is a user-set abstraction parameter. Locator: Secs. 3, 4.4.
- **Edit operations: NR.** Negative-prompt refinement optimizes the drawing globally; it does not establish a localized SVG operation. Locator: Sec. 4.6.
- **Non-target preservation: NR.** Non-target preservation under local edits is not tested. Locator: Sec. 4.

<a id="e09"></a>
### E09. CLIPasso

[CLIPasso: Semantically-Aware Object Sketching](https://arxiv.org/html/2202.05822v2) · 2022 · Optimization.

- **Semantic units: NR.** Semantic perceptual losses do not imply object-level source grouping. Locator: Sec. 3.
- **Organization: Strokes.** The output is a set of Bezier strokes. Locator: Sec. 3.
- **Compactness: Budget [M].** A specified stroke count controls sketch abstraction. Locator: Secs. 3-4.
- **Edit operations: NR.** The paper evaluates sketch generation and abstraction, not edits to an existing SVG. Locator: Sec. 4.
- **Non-target preservation: NR.** No non-target edit-preservation test is established. Locator: Sec. 4.

<a id="e10"></a>
### E10. CLIPascene

[CLIPascene: Scene Sketching with Different Types and Levels of Abstraction](https://arxiv.org/html/2211.17256v2) · 2023 · Optimization.

- **Semantic units: FG/BG [M].** Foreground and background are separated and sketched independently. Locator: Sec. 3.4.
- **Organization: Separate sets [M].** Foreground and background stroke sets are recombined after separate processing. Locator: Sec. 3.4.
- **Compactness: Suppression [M].** Learned stroke selection suppresses strokes to control sketch simplicity. Locator: Sec. 3.3.
- **Edit operations: S [D].** Stroke styles and abstraction levels are modified for foreground/background sketch content. Locator: Fig. 11.
- **Non-target preservation: NR.** The examples do not provide a dedicated non-target preservation evaluation. Locator: Fig. 11.

<a id="e11"></a>
### E11. VectorFusion

[VectorFusion: Text-to-SVG by Abstracting Pixel-Based Diffusion Models](https://arxiv.org/html/2211.11319v1) · 2023 · Optimization.

- **Semantic units: NR.** Diffusion-guided paths are not explicitly assigned to objects. Locator: Sec. 4.
- **Organization: Paths.** The optimized output consists of vector paths. Locator: Secs. 4.1-4.3.
- **Compactness: Budget [M].** Low-opacity paths are reinitialized within the configured path budget, rather than compressed away. Locator: Sec. 4.3.
- **Edit operations: NR.** Showing selectable paths in an editor is not a demonstrated before/after localized edit. Locator: Fig. 8.
- **Non-target preservation: NR.** No edit-specific preservation protocol is established. Locator: Sec. 5.

<a id="e12"></a>
### E12. SVGDreamer

[SVGDreamer: Text Guided SVG Generation with Diffusion Model](https://arxiv.org/html/2312.16476v7) · 2024 · Optimization.

- **Semantic units: Objects [M].** SIVE assigns paths to attention-derived foreground, background and object regions. Locator: Sec. 3.1; Sec. 4.3.1.
- **Organization: Path sets [M].** Semantic region masks separate optimized path sets. Locator: Sec. 3.1.
- **Compactness: Budget [M].** Vectorization uses configured path numbers; semantic separation is not a compactness metric. Locator: Implementation details.
- **Edit operations: O [D].** Generated vector elements are recombined for poster composition; this is asset recomposition, not instruction editing. Locator: Sec. 4.4; Fig. 4.
- **Non-target preservation: NR.** The composition example does not establish preservation under a localized edit to one existing scene. Locator: Sec. 4.4.

<a id="e13"></a>
### E13. SVGDreamer++

[SVGDreamer++: Advancing Editability and Diversity in Text-Guided SVG Generation](https://arxiv.org/html/2411.17832v2) · 2025 · Optimization.

- **Semantic units: Objects/parts [M].** HIVE uses object and part masks to reduce cross-object path coupling. Locator: Sec. IV-A; Fig. 10.
- **Organization: Path sets [M].** Paths are aggregated by mask-aligned semantic units. Locator: Sec. IV-A.
- **Compactness: Pruning [M].** Adaptive control prunes low-opacity paths and also splits/clones paths; it does not monotonically minimize size. Locator: Sec. IV-B.
- **Edit operations: S,O [D].** Examples recolor clothing, replace weapons and recompose foreground objects with backgrounds. Locator: Sec. VI-A3; Fig. 9.
- **Non-target preservation: Recomposition [D].** Edited foreground objects are returned to existing backgrounds; this is qualitative evidence, without an isolated preservation score. Locator: Sec. VI-A3; Fig. 9.

<a id="e14"></a>
### E14. CraftSVG

[CraftSVG: Multi-Object Text-to-SVG Synthesis via Layout Guided Diffusion](https://arxiv.org/html/2404.00412v3) · 2024 · Optimization.

- **Semantic units: FG/BG [M].** Separate foreground and background stroke abstractions are constructed; instance-level boxes are intermediate guidance. Locator: Sec. 3.4.
- **Organization: Separate sets [M].** Foreground and background abstractions are combined before final SVG refinement; exported nested groups are not established. Locator: Sec. 3.4.
- **Compactness: Suppression [M].** Low-probability background strokes are hidden by reducing their widths; physical deletion from code is not established. Locator: Sec. 3.4.
- **Edit operations: NR.** Generation at different budgets does not demonstrate a localized edit of an existing SVG. Locator: Sec. 4.
- **Non-target preservation: NR.** No edit-specific preservation test is established. Locator: Sec. 4.

<a id="e15"></a>
### E15. VectorTalker

[VectorTalker: SVG Talking Face Generation with Progressive Vectorisation](https://arxiv.org/html/2312.11568v1) · 2023 · Optimization.

- **Semantic units: Facial regions [M].** Foreground and local semantic regions guide facial vectorization. Locator: Sec. 3.1.
- **Organization: Layers [M].** Vector regions are merged in back-to-front order. Locator: Sec. 3.1.
- **Compactness: NR.** The animation parameterization does not itself establish compact output code. Locator: Sec. 3.
- **Edit operations: G,A [D].** Audio-driven facial animation deforms curves through a triangle-based affine parameterization. Locator: Sec. 3.2; Fig. 4.
- **Non-target preservation: Local support [M].** Changing one control location affects curves in its specified triangle; this is local geometric support, not a rendered-pixel guarantee. Locator: Sec. 3.2; Fig. 4.

<a id="e16"></a>
### E16. LiveSVG

[LiveSVG: Zero-Shot SVG Animation via Video Generation](https://arxiv.org/html/2605.30174v1) · 2026 · Optimization.

- **Semantic units: Motion objects [M].** An LLM assigns existing elements to semantic motion groups. Locator: Sec. 3.2.1.
- **Organization: SVG groups [M].** The input SVG is rewritten with flat group tags and consistent layer ordering. Locator: Sec. 3.2.1.
- **Compactness: NR.** Retaining source paths and adding animation is not a size-minimization objective. Locator: Secs. 3.2, 3.4.
- **Edit operations: G,A [D].** Group homographies and path offsets produce animation from an existing SVG. Locator: Secs. 3.4, 4.
- **Non-target preservation: NR.** Appearance consistency metrics do not separately evaluate unrelated non-target content. Locator: Sec. 4.

<a id="e17"></a>
### E17. NeuralSVG

[NeuralSVG: An Implicit Representation for Text-to-Vector Generation](https://arxiv.org/html/2501.03992v1) · 2025 · Optimization.

- **Semantic units: NR.** Coarse-to-fine shape importance does not explicitly identify object or part units. Locator: Sec. 4.3.
- **Organization: Ordered shapes [M].** Shape dropout induces an ordered, truncatable representation; this is not a semantic layer hierarchy. Locator: Sec. 4.3.
- **Compactness: Truncation [M].** A learned representation can be rendered using fewer shapes. Locator: Sec. 4.3; Figs. 15-16.
- **Edit operations: NR.** Palette, background and aspect conditioning generate variants rather than establishing local edits to fixed SVG source. Locator: Secs. 4.4, 5.4.
- **Non-target preservation: NR.** No edit-specific non-target preservation test is established. Locator: Sec. 5.

<a id="e18"></a>
### E18. SVG-VAE

[A Learned Representation for Scalable Vector Graphics](https://arxiv.org/html/1904.02632v1) · 2019 · Generative.

- **Semantic units: NR.** Glyph identity and global style conditioning do not identify editable subparts. Locator: Secs. 3.1-3.2.
- **Organization: Commands.** An image-derived font-style latent and class label condition an SVG command decoder. Locator: Secs. 3.1-3.2.
- **Compactness: NR.** Filtering training examples to fewer than 50 commands is not an output simplification mechanism. Locator: Sec. 3.1.
- **Edit operations: NR.** Style propagation and latent analogies generate whole glyphs rather than localized changes to fixed SVG source. Locator: Secs. 4.2-4.3.
- **Non-target preservation: NR.** Non-target content within an edited glyph is not separately evaluated. Locator: Sec. 4.

<a id="e19"></a>
### E19. Im2Vec

[Im2Vec: Synthesizing Vector Graphics without Vector Supervision](https://arxiv.org/html/2102.02798v3) · 2021 · Generative.

- **Semantic units: NR.** Decoded paths are not guaranteed to align with semantic parts. Locator: Sec. 3.1.3.
- **Organization: Depth layers [M].** An RNN predicts paths with scalar depths for back-to-front compositing. Locator: Sec. 3.1.3.
- **Compactness: Adaptive points [M].** The decoder predicts the number of control points required for each path. Locator: Sec. 3.2.
- **Edit operations: NR.** Interpolation and shape correspondences do not establish a localized edit task. Locator: Secs. 3.4, 4.
- **Non-target preservation: NR.** No edit-specific preservation test is established. Locator: Sec. 4.

<a id="e20"></a>
### E20. DeepSVG

[DeepSVG: A Hierarchical Generative Network for Vector Graphics Animation](https://arxiv.org/html/2007.11301v3) · 2020 · Generative.

- **Semantic units: NR.** The path/command hierarchy is neural architecture, not explicit semantic object grouping in the exported SVG. Locator: Sec. 3.3.
- **Organization: Paths.** Paths are decoded independently within the two-level model; nested SVG groups are not established. Locator: Sec. 3.3.
- **Compactness: Preprocessing [M].** Path simplification is applied during dataset preparation, not guaranteed by a downstream edit. Locator: Sec. 3.1.
- **Edit operations: G,A [D].** Keyframe interpolation and path-latent translations are demonstrated on SVGs. Locator: Secs. 4.2-4.3; appendix Fig. 17.
- **Non-target preservation: NR.** Path manipulation examples do not separately quantify preservation of non-target source or pixels. Locator: Fig. 17; Sec. 4.2.

<a id="e21"></a>
### E21. IconShop

[IconShop: Text-Guided Vector Icon Synthesis with Autoregressive Transformers](https://arxiv.org/html/2304.14400v4) · 2023 · Generative.

- **Semantic units: NR.** Path spans need not correspond to semantic object or part labels. Locator: Sec. 3.
- **Organization: Paths.** The representation is an SVG path-command sequence. Locator: Secs. 3.1-3.3.
- **Compactness: Preprocessing [M].** The training SVGs are simplified and normalized; this is preprocessing evidence. Locator: Sec. 4.1.
- **Edit operations: G,O [D].** Causal masking supports replacing selected path spans with random or text-guided completions. Locator: Sec. 5.1; Fig. 7.
- **Non-target preservation: Fixed context [M].** Left/right source context is retained while the masked span is generated; changed paths may still affect rendered non-target regions. Locator: Sec. 3.3.

<a id="e22"></a>
### E22. StrokeNUWA

[StrokeNUWA: Tokenizing Strokes for Vector Graphic Synthesis](https://arxiv.org/html/2401.17093v1) · 2024 · Generative.

- **Semantic units: NR.** Learned stroke tokens do not establish object or part correspondence. Locator: Sec. 3.2.
- **Organization: Paths.** Compressed latent tokens decode into SVG paths; they are not exported reusable SVG components. Locator: Secs. 3.1-3.2.
- **Compactness: NR.** Reported compression concerns internal token sequences, not demonstrated source-level path or file simplification. Locator: Sec. 3.2; Table 2.
- **Edit operations: NR.** Text-to-SVG evaluation does not establish a local editing operation. Locator: Sec. 4.
- **Non-target preservation: NR.** No edit-specific non-target preservation test is established. Locator: Sec. 4.

<a id="e23"></a>
### E23. SVGBuilder

[SVGBuilder: Component-Based Colored SVG Generation with Text-Guided Autoregressive Transformers](https://arxiv.org/html/2412.10488v4) · 2025 · Generative.

- **Semantic units: NR.** A component is a normalized path, not necessarily a semantic object or part. Locator: Methodology: Component Library Construction.
- **Organization: Paths.** SVG groups are flattened during preparation; library identifiers are not proof of exported SVG reuse or groups. Locator: Appendix B: Remove <g> Tags.
- **Compactness: NR.** Deduplicating the internal path library reduces vocabulary redundancy, not necessarily the generated SVG source. Locator: Methodology: Component Library Construction.
- **Edit operations: NR.** Composition from a library is not a demonstrated edit of an existing SVG. Locator: Experiments.
- **Non-target preservation: NR.** No edit-specific preservation test is established. Locator: Experiments.

<a id="e24"></a>
### E24. StarVector

[StarVector: Generating Scalable Vector Graphics Code from Images and Text](https://arxiv.org/html/2312.11556v4) · 2025 · Generative.

- **Semantic units: Geom./text [D].** Recognizable geometric shapes and text are mapped to corresponding native SVG primitives; object grouping is not established. Locator: Fig. 2; Sec. 4.
- **Organization: Native elements.** The model generates SVG markup, including shape and text elements. Locator: Sec. 4.
- **Compactness: Code size [Q].** Output code length is reported alongside reconstruction metrics; values are protocol-dependent. Locator: Sec. 6; Table 1.
- **Edit operations: NR.** Native editable primitives alone do not establish an editing experiment. Locator: Sec. 6.
- **Non-target preservation: NR.** No edit-specific non-target preservation evaluation is established. Locator: Sec. 6.

<a id="e25"></a>
### E25. LLM4SVG

[Empowering LLMs to Understand and Generate Complex Vector Graphics](https://arxiv.org/html/2412.11102v3) · 2025 · Generative.

- **Semantic units: NR.** Group-related training tasks do not demonstrate reliable semantic grouping in generated output. Locator: Sec. 3.
- **Organization: Native elements.** The model handles SVG tags and attributes. Locator: Sec. 3.
- **Compactness: Preprocessing [M].** Lossless cleaning removes redundant source attributes and unused content in training data. Locator: Sec. 3.
- **Edit operations: NR.** Iterative language editing is discussed as future work rather than a validated existing-SVG editing task. Locator: Conclusion and experiments.
- **Non-target preservation: NR.** No edit-specific preservation evaluation is established. Locator: Experiments.

<a id="e26"></a>
### E26. OmniSVG

[OmniSVG: A Unified Scalable Vector Graphics Generation Model](https://arxiv.org/html/2504.06263v3) · 2025 · Generative.

- **Semantic units: NR.** Colored path tokens do not explicitly represent semantic groups. Locator: Secs. 3-4.
- **Organization: Paths.** SVGs are normalized to path commands and colors. Locator: Secs. 3-4.
- **Compactness: NR.** Coordinate-pair tokenization shortens internal sequences; this alone does not reduce decoded path complexity. Locator: Sec. 4.
- **Edit operations: NR.** Text/image-conditioned generation is not an existing-SVG editing task. Locator: Experiments.
- **Non-target preservation: NR.** No edit-specific preservation evaluation is established. Locator: Experiments.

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

<a id="e29"></a>
### E29. Reason-SVG

[Reason-SVG: Enhancing Structured Reasoning for Vector Graphics Generation with Reinforcement Learning](https://arxiv.org/html/2505.24499v2) · 2026 · Generative.

- **Semantic units: NR.** Drawing-with-Thought structures the rationale, not necessarily the generated source units. Locator: Sec. 4.1.
- **Organization: Native elements.** The model produces SVG code following a rationale. Locator: Secs. 3.1, 4.
- **Compactness: NR.** Format, renderability, alignment and aesthetic rewards do not directly establish source compactness. Locator: Sec. 4.2.
- **Edit operations: NR.** Generation quality is evaluated without a localized input-SVG edit protocol. Locator: Sec. 5.
- **Non-target preservation: NR.** No edit-specific non-target preservation test is established. Locator: Sec. 5.

<a id="e30"></a>
### E30. vHector

[vHector and HeisenVec: Scalable Vector Graphics Generation Through Large Language Models](https://proceedings.neurips.cc/paper_files/paper/2025/file/20b5750c81b8ef055bd99b4915fe29a3-Paper-Datasets_and_Benchmarks_Track.pdf) · 2025 · Generative.

- **Semantic units: NR.** Normalized paths have no explicit semantic part labels. Locator: Preprocessing; Fig. 5.
- **Organization: Paths.** Shape primitives are converted to paths with inline styles and transforms. Locator: Fig. 5.
- **Compactness: NR.** A dedicated vocabulary shortens model sequences, not necessarily the decoded source. Locator: Tokenization section.
- **Edit operations: NR.** The evaluated task is text-to-SVG generation, not editing an existing SVG. Locator: Experiments.
- **Non-target preservation: NR.** No edit-specific preservation test is established. Locator: Experiments.

<a id="e31"></a>
### E31. InternSVG

[InternSVG: Towards Unified SVG Tasks with Multimodal Large Language Models](https://arxiv.org/html/2510.11341v4) · 2026 · Generative.

- **Semantic units: NR.** Preserving group markup in data does not establish semantic object alignment in generated outputs. Locator: Sec. 3.1.
- **Organization: Native elements.** The representation retains SVG tags, attributes and group structure. Locator: Sec. 3.1.
- **Compactness: Code size [Q].** The image-to-SVG comparison reports output code length; internal tokenizer compression is a separate mechanism. Locator: Sec. 5.2; Table 2.
- **Edit operations: G,S,O [Q].** An input SVG and instruction define edits to color, geometry, quantity and semantics, evaluated on SArena-Icon. Locator: Secs. 3.1.1, 3.2.1; Table 2.
- **Non-target preservation: NR.** DINO, SSIM, LPIPS and PSNR compare complete edited images, not isolated non-target regions. Locator: Sec. 3.2.1; Table 2.

<a id="e32"></a>
### E32. VAnim

[VAnim: Rendering-Aware Sparse State Modeling for Structure-Preserving Vector Animation](https://arxiv.org/html/2605.01517v1) · 2026 · Generative.

- **Semantic units: NR.** Persistent node IDs identify input elements; automatic semantic object grouping is not established. Locator: Secs. 3.1-3.3.
- **Organization: DOM/IDs [M].** Animation states refer to existing source elements by persistent identifiers. Locator: Secs. 3.1-3.3.
- **Compactness: Sparse updates [M].** Only changing animation fields are encoded; this concerns animation updates, not static-SVG minimization. Locator: Sec. 2.2; Secs. 3.2-3.3.
- **Edit operations: G,A [D].** Instructions animate and deform an existing static SVG through predicted sparse states. Locator: Sec. 4.3.
- **Non-target preservation: Fixed fields [M].** Fields not participating in an update are retained; global identity metrics are not non-target pixel guarantees. Locator: Sec. 2.2; Secs. 3.2-3.3.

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

<a id="e35"></a>
### E35. SemLayer

[SemLayer: Semantic-aware Generative Segmentation and Layer Construction for Abstract Icons](https://arxiv.org/html/2603.24039v1) · 2026 · Hybrid.

- **Semantic units: Parts [M].** Semantic segmentation identifies icon parts, followed by amodal completion. Locator: Secs. 3.2-3.4.
- **Organization: Completed layers [M].** Completed parts are assigned stacking order and assembled as layered SVGs. Locator: Secs. 3.3-3.4.
- **Compactness: NR.** Layer construction does not itself establish source-size minimization. Locator: Secs. 3, 5.
- **Edit operations: G,S,A [D].** Applications show recoloring, rotation, rescaling and animation of recovered components. Locator: Sec. 5.5; Fig. 6.
- **Non-target preservation: NR.** Editing examples are shown without a separate non-target preservation measurement or constraint. Locator: Sec. 5.5.

## Temporal coverage

A row is positive when it establishes semantic source units, explicit layers/groups/identifiers (beyond generic path order), or an existing-SVG edit. Compactness alone does not qualify. Counts are restricted to these audited methods; years use the manuscript bibliography.

| Year | Audited | Documented structure or edit |
|---|---:|---:|
| 2017 | 1 | 1 |
| 2019 | 1 | 0 |
| 2020 | 2 | 2 |
| 2021 | 1 | 1 |
| 2022 | 3 | 1 |
| 2023 | 4 | 3 |
| 2024 | 4 | 3 |
| 2025 | 14 | 7 |
| 2026 | 5 | 4 |

This purposive subset cannot establish a field-wide trend. The explicit row-level inclusion flags and all cell evidence are available in [the JSON ledger](method-evidence.json).
