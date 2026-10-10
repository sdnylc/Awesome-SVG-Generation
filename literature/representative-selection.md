# Reproducible selection of 15 main-text examples

The [fixed protocol](audit-protocol.md) selects one work per lens from all 68 SVG-output method/system entries. Archival full conference/journal publication ranks 2, workshop/demo/short publication ranks 1, and preprint/unverified publication ranks 0. Within a lens, citation rate is used only when all candidates have identity-verified OpenAlex counts and dates. Otherwise all candidates in that lens use publication rank then earlier indexed date (bibliography-year fallback) then key.

Snapshot: 2026-10-10. Rate = citations / max(1, indexed record age in years). Indexed dates are not necessarily first-public-release dates and may be year-imputed. Counts are database-specific; no preprint/published counts are summed. These are visibility proxies, not quality scores. Publication status, rather than a subjective conference-prestige scale, is used. No capability cell affects selection.

| Lens | Selected work | Publication | Citations | Rate/year | Rule |
|---|---|---|---:|---:|---|
| 1. Raster fitting / differentiable vector rendering | CLIPasso | ACM Transactions on Graphics | 218 | 50.98 | Citation rate |
| 2. Layered geometric vectorization | Photo2ClipArt | ACM TOG 2017 | 41 | 4.61 | Date fallback |
| 3. Semantic object/part decomposition and construction | CLIPascene | 2023 IEEE/CVF International Conference on Computer Vision (ICCV) | 66 | 21.82 | Citation rate |
| 4. Text-driven stroke/sketch optimization | CLIPDraw | Advances in Neural Information Processing Systems 35 | 21 | 4.40 | Date fallback |
| 5. Text-driven filled-path optimization | VectorFusion | 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) | 84 | 25.00 | Citation rate |
| 6. Reference-style vector generation | StyleCLIPDraw | Proceedings of the Thirty-First International Joint Conference on Artificial Intelligence | 38 | 8.89 | Citation rate |
| 7. Font and glyph generation | Word-as-Image | ACM Transactions on Graphics | 66 | 20.57 | Citation rate |
| 8. VAE / latent reconstruction of general graphics | Im2Vec | CVPR 2021 (full paper) | 95 | 17.73 | Citation rate |
| 9. Vector-native diffusion generation | SwiftSketch | Proceedings of the Special Interest Group on Computer Graphics and Interactive Techniques Conference Conference Papers | 12 | 9.87 | Citation rate |
| 10. Autoregressive path-command generation | IconShop | ACM Transactions on Graphics | 24 | 8.43 | Citation rate |
| 11. Compressed or component-token generation | SVGBuilder | Proceedings of the AAAI Conference on Artificial Intelligence | 2 | 1.34 | Citation rate |
| 12. Native SVG-code generation and document reconstruction | StarVector | 2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) | 16 | 12.00 | Citation rate |
| 13. Reasoning / reinforcement-learning post-training | SVGen | Proceedings of the 33rd ACM International Conference on Multimedia | 7 | 7.00 | Citation rate |
| 14. Instruction-based editing of existing SVG content | Chat2SVG | CVPR 2025 | 15 | 11.25 | Date fallback |
| 15. Vector animation | AniClipart | IJCV 2025 | 5 | 2.80 | Date fallback |

## Full candidate pool and ordering

### 1. Raster fitting / differentiable vector rendering

Mode: `publication_then_citation_rate`. Missing citation matches: none.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **CLIPasso** (`clipasso`) | 2 / [ACM Transactions on Graphics](https://doi.org/10.1145/3528223.3530068) | 218 | 2022-07-01 | 50.98 | Fits vector sketches to raster objects through differentiable rendering; the principal task is image-conditioned abstraction. |
| 2 | DiffVG (`diffvg`) | 2 / [ACM Transactions on Graphics](https://doi.org/10.1145/3414685.3417871) | 185 | 2020-11-27 | 31.53 | Provides differentiable rasterization and applications to vector fitting and editing. |
| 3 | SuperSVG (`supersvg`) | 2 / [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/papers/Hu_SuperSVG_Superpixel-based_Scalable_Vector_Graphics_Synthesis_CVPR_2024_paper.pdf) | 9 | 2024-06-16 | 3.89 | Predicts vector paths for superpixels with a learned coarse/refinement pipeline; low-level superpixels are not semantic parts. |
| 4 | Bezigon optimization (`Yang2016EffectiveClipartImage`) | 2 / [IEEE Transactions on Visualization and Computer Graphics](https://doi.org/10.1109/tvcg.2015.2440273) | 26 | 2015-06-02 | 2.29 | Optimizes bezigon boundaries and geometric priors for clipart vectorization. |
### 2. Layered geometric vectorization

Mode: `publication_then_date_fallback`. Missing citation matches: vectorark.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **Photo2ClipArt** (`photo2clipart`) | 2 / [ACM TOG 2017](https://doi.org/10.1145/3130800.3130888) | 41 | 2017-11-20 | 4.61 | Decomposes photographs into editable layered polygons with linear gradients. |
| 2 | LIVE (`live`) | 2 / [2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)](https://doi.org/10.1109/cvpr52688.2022.01583) | 64 | 2022-06-01 | 14.68 | Reconstructs raster images progressively with layered vector paths. |
| 3 | Depth-aware vectorization (`Law2025ImageVectorizationDepth`) | 2 / [ACM TOG 2025](https://doi.org/10.1137/24m1692551) | 2 | 2025-04-21 | 1.36 | Uses depth reasoning and completion to recover editable overlapping layers. |
| 4 | LayerPeeler (`layerpeeler`) | 2 / [Proceedings of the SIGGRAPH Asia 2025 Conference Papers](https://doi.org/10.1145/3757377.3763964) | 3 | 2025-12-08 | 3.00 | Peels raster layers autoregressively before vectorization. |
| 5 | VectorArk (`vectorark`) | 2 / [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/papers/Gehlaut_VectorArk_Learning_Practical_Image_Vectorization_with_Rounded_Polygon_Representation_CVPR_2026_paper.pdf) | missing | year fallback | — | Reconstructs clean rounded-polygon geometry and recolors/reorders it for practical image vectorization. |
### 3. Semantic object/part decomposition and construction

Mode: `publication_then_citation_rate`. Missing citation matches: none.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **CLIPascene** (`clipascene`) | 2 / [2023 IEEE/CVF International Conference on Computer Vision (ICCV)](https://doi.org/10.1109/iccv51070.2023.00383) | 66 | 2023-10-01 | 21.82 | Separates foreground/background sketch construction and controls stroke abstraction. |
| 2 | SVGDreamer (`svgdreamer`) | 2 / [2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)](https://doi.org/10.1109/cvpr52733.2024.00435) | 41 | 2024-06-16 | 17.70 | Combines semantic component decomposition and vector diffusion optimization. |
| 3 | SVGDreamer++ (`svgdreamerpp`) | 2 / [IEEE Transactions on Pattern Analysis and Machine Intelligence](https://doi.org/10.1109/tpami.2025.3547889) | 10 | 2025-03-03 | 6.23 | Uses hierarchical semantic components and path control for editable vector synthesis. |
| 4 | LayerTracer (`layertracer`) | 2 / [2025 IEEE/CVF International Conference on Computer Vision (ICCV)](https://doi.org/10.1109/iccv51701.2025.01835) | 5 | 2025-10-19 | 5.00 | Predicts cognitively aligned component layers and vectorizes them; the semantic layer construction is the display focus. |
| 5 | Semantic Simplification (`Wang2025LayeredImageVectorization`) | 2 / [2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)](https://doi.org/10.1109/cvpr52734.2025.00724) | 6 | 2025-06-10 | 4.50 | Semantically simplifies images and reconstructs object-aligned layers. |
| 6 | SGLIVE (`sglive`) | 2 / [ECCV 2024](https://doi.org/10.1007/978-3-031-72684-2_10) | 1 | 2024-11-02 | 0.52 | Combines segmentation and gradient fills for layer-wise vectorization. |
| 7 | CraftSVG (`craftsvg`) | 2 / [2026 IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)](https://doi.org/10.1109/wacv61042.2026.00252) | 0 | 2026-03-06 | 0.00 | Uses object layout guidance for multi-object vector construction. |
| 8 | SemLayer (`semlayer`) | 2 / [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/papers/Xu_SemLayer_Semantic-aware_Generative_Segmentation_and_Layer_Construction_for_Abstract_Icons_CVPR_2026_paper.pdf) | 0 | 2026-03-25 | 0.00 | Introduces semantic segmentation, amodal layer construction and corresponding datasets/evaluation. |
### 4. Text-driven stroke/sketch optimization

Mode: `publication_then_date_fallback`. Missing citation matches: clipdrawx.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **CLIPDraw** (`clipdraw`) | 2 / [Advances in Neural Information Processing Systems 35](https://doi.org/10.52202/068431-0376) | 21 | 2022-01-01 | 4.40 | Optimizes vector strokes from text using CLIP guidance. |
| 2 | DiffSketcher (`diffsketcher`) | 2 / [Advances in Neural Information Processing Systems 36](https://doi.org/10.52202/075280-0698) | 17 | 2023-01-01 | 4.51 | Uses diffusion guidance to optimize vector sketch strokes. |
| 3 | CLIPDraw++ (`clipdrawx`) | 1 / [CVPR Workshops 2025](https://openaccess.thecvf.com/content/CVPR2025W/CVEU/html/Mathur_CLIPDraw_Text-to-Sketch_Synthesis_with_Simple_Primitives_CVPRW_2025_paper.html) | missing | year fallback | — | Optimizes text-conditioned sketches from constrained geometric primitives (published as CLIPDraw++). |
### 5. Text-driven filled-path optimization

Mode: `publication_then_citation_rate`. Missing citation matches: none.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **VectorFusion** (`vectorfusion`) | 2 / [2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)](https://doi.org/10.1109/cvpr52729.2023.00190) | 84 | 2023-06-01 | 25.00 | Distills text-to-image diffusion guidance into optimized SVG paths. |
| 2 | T2V-NPR (`Zhang2024TextVectorGeneration`) | 2 / [ACM Transactions on Graphics](https://doi.org/10.1145/3658204) | 15 | 2024-07-19 | 6.74 | Learns a neural path prior and optimizes it for text-driven filled SVG generation; animation/customization are applications. |
| 3 | NeuralSVG (`neuralsvg`) | 2 / [2025 IEEE/CVF International Conference on Computer Vision (ICCV)](https://doi.org/10.1109/iccv51701.2025.01434) | 5 | 2025-10-19 | 5.00 | Optimizes an implicit neural representation for text-to-vector generation. |
### 6. Reference-style vector generation

Mode: `publication_then_citation_rate`. Missing citation matches: none.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **StyleCLIPDraw** (`styleclipdraw`) | 2 / [Proceedings of the Thirty-First International Joint Conference on Artificial Intelligence](https://doi.org/10.24963/ijcai.2022/688) | 38 | 2022-07-01 | 8.89 | Jointly optimizes text content and image-reference style; releases a drawing-style evaluation dataset. |
| 2 | VectorPainter (`vectorpainter`) | 2 / [2025 IEEE International Conference on Multimedia and Expo (ICME)](https://doi.org/10.1109/icme59968.2025.11210204) | 1 | 2025-06-30 | 0.78 | Extracts stroke-style priors and optimizes styled vectors from reference imagery. |
| 3 | CustomSVG (`customsvg`) | 2 / [Proceedings of the Special Interest Group on Computer Graphics and Interactive Techniques Conference Conference Papers](https://doi.org/10.1145/3721238.3730707) | 0 | 2025-07-23 | 0.00 | Distills image-reference styles into a path-level text-to-vector diffusion model. |
### 7. Font and glyph generation

Mode: `publication_then_citation_rate`. Missing citation matches: none.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **Word-as-Image** (`word-as-image`) | 2 / [ACM Transactions on Graphics](https://doi.org/10.1145/3592123) | 66 | 2023-07-26 | 20.57 | Deforms selected vector letters to convey a word's meaning while retaining legibility. |
| 2 | SVG-VAE (`Lopes2019LearnedRepresentationScalable`) | 2 / [ICCV 2019](https://openaccess.thecvf.com/content_ICCV_2019/html/Lopes_A_Learned_Representation_for_Scalable_Vector_Graphics_ICCV_2019_paper.html) | 122 | 2019-10-01 | 17.37 | Learns vector glyph command sequences; also introduces the SVG-Fonts corpus. |
| 3 | VecFusion (`vecfusion`) | 2 / [2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)](https://doi.org/10.1109/cvpr52733.2024.00759) | 25 | 2024-06-16 | 10.79 | Cascades raster and vector diffusion for font generation and interpolation. |
| 4 | DeepVecFont (`deepvecfont`) | 2 / [ACM Transactions on Graphics](https://doi.org/10.1145/3478513.3480488) | 45 | 2021-12-01 | 9.27 | Combines image and vector modalities to synthesize and refine font outlines. |
| 5 | Vector Calligrapher (`zhou-etal-2026-vector`) | 2 / [Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)](https://doi.org/10.18653/v1/2026.acl-long.511) | 0 | 2026-01-01 | 0.00 | Introduces linguistically supervised vector font generation and the VectorFont corpus. |
| 6 | VecGlypher (`vecglypher`) | 2 / [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/papers/Huang_VecGlypher_Unified_Vector_Glyph_Generation_with_Language_Models_CVPR_2026_paper.pdf) | 0 | 2026-02-25 | 0.00 | Uses language models for vector glyph outlines with text/image conditions. |
| 7 | LVGM (`lvgm`) | 2 / [WACV 2026](https://openaccess.thecvf.com/content/WACV2026/papers/Zhang_Stroke_Modeling_Enables_Vectorized_Character_Generation_with_Large_Vectorized_Glyph_WACV_2026_paper.pdf) | 0 | 2026-03-06 | 0.00 | Models Chinese glyph strokes and longer character sequences; releases vectorized Chinese glyph data. |
### 8. VAE / latent reconstruction of general graphics

Mode: `publication_then_citation_rate`. Missing citation matches: none.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **Im2Vec** (`im2vec`) | 2 / [CVPR 2021 (full paper)](https://doi.org/10.1109/cvpr46437.2021.00726) | 95 | 2021-06-01 | 17.73 | Learns a latent vector-graphics generator using only raster supervision. |
| 2 | DeepSVG (`deepsvg`) | 2 / [NeurIPS 2020](https://proceedings.neurips.cc/paper/2020/hash/bcf9d6bd14a2095866ce8c950b702341-Abstract.html) | 30 | 2020-07-22 | 4.82 | Learns a hierarchical SVG latent representation; animation by interpolation is an application of the general representation. |
### 9. Vector-native diffusion generation

Mode: `publication_then_citation_rate`. Missing citation matches: none.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **SwiftSketch** (`swiftsketch`) | 2 / [Proceedings of the Special Interest Group on Computer Graphics and Interactive Techniques Conference Conference Papers](https://doi.org/10.1145/3721238.3730612) | 12 | 2025-07-23 | 9.87 | Introduces direct vector diffusion and ControlSketch training-pair construction for image-to-sketch generation. |
| 2 | Dual-domain diffusion (`zhao2024m2diffusion`) | 2 / [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/papers/Zhao_Vector_Graphics_Generation_via_Mutually_Impulsed_Dual-domain_Diffusion_CVPR_2024_paper.pdf) | 5 | 2024-06-16 | 2.16 | Couples vector/pixel diffusion with cross-domain conditioning and shape priors on both fonts and icons. |
| 3 | VectorWeaver (`vectorweaver`) | 2 / [Proceedings of the 20th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications](https://doi.org/10.5220/0013185100003912) | 0 | 2025-01-01 | 0.00 | Introduces transformer VAE/diffusion for unconditional vector generation; collection/augmentation supports the method, not a separate claimed reusable corpus. |
| 4 | SVGFusion (`svgfusion`) | 0 / [Preprint / archival publication unverified](https://arxiv.org/html/2412.10437v3) | 0 | 2024-12-11 | 0.00 | Introduces a vector-pixel VAE and latent diffusion transformer, with the SVGX dataset. |
### 10. Autoregressive path-command generation

Mode: `publication_then_citation_rate`. Missing citation matches: none.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **IconShop** (`iconshop`) | 2 / [ACM Transactions on Graphics](https://doi.org/10.1145/3618364) | 24 | 2023-12-05 | 8.43 | Generates path-command sequences with an autoregressive transformer. |
| 2 | OmniSVG (`omnisvg`) | 2 / [Advances in Neural Information Processing Systems 38](https://doi.org/10.52202/085713-3791) | 5 | 2025-01-01 | 2.82 | Generates vector-native command tokens from multimodal inputs, with MMSVG data and benchmark. |
| 3 | DeepIcon (`deepicon`) | 2 / [2024 International Conference on Digital Image Computing: Techniques and Applications (DICTA)](https://doi.org/10.1109/dicta63115.2024.00023) | 1 | 2024-11-27 | 0.54 | Hierarchically decodes paths and their commands from raster icons; the central contribution is the autoregressive representation decoder. |
| 4 | DuetSVG (`duetsvg`) | 2 / [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_DuetSVG_Unified_Multimodal_SVG_Generation_with_Internal_Visual_Guidance_CVPR_2026_paper.pdf) | 0 | 2025-12-11 | 0.00 | Unifies image/SVG token generation through internal visual guidance; completion and editing are downstream extensions. |
### 11. Compressed or component-token generation

Mode: `publication_then_citation_rate`. Missing citation matches: none.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **SVGBuilder** (`svgbuilder`) | 2 / [Proceedings of the AAAI Conference on Artificial Intelligence](https://doi.org/10.1609/aaai.v39i3.32236) | 2 | 2025-04-11 | 1.34 | Introduces component-level tokens and ColorSVG-100K; learned components are not automatically exported semantic groups. |
| 2 | StrokeNUWA (`strokenuwa`) | 2 / [ICML 2024](https://proceedings.mlr.press/v235/tang24h.html) | 0 | 2024-01-30 | 0.00 | Learns compressed stroke tokens for vector generation; internal compression is distinct from compact exported SVG. |
| 3 | HiVG (`hivg`) | 0 / [Preprint / archival publication unverified](https://arxiv.org/html/2604.05072v2) | 0 | 2026-04-06 | 0.00 | Introduces geometry-aware hierarchical tokenization and curriculum learning for SVG programs. |
### 12. Native SVG-code generation and document reconstruction

Mode: `publication_then_citation_rate`. Missing citation matches: none.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **StarVector** (`starvector`) | 2 / [2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)](https://doi.org/10.1109/cvpr52734.2025.01508) | 16 | 2025-06-10 | 12.00 | Generates native SVG code from image/text and provides SVG-Stack/SVGBench. |
| 2 | LLM4SVG (`llm4svg`) | 2 / [2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)](https://doi.org/10.1109/cvpr52734.2025.01815) | 10 | 2025-06-10 | 7.50 | Adapts a language model to SVG code and releases SVGX data resources. |
| 3 | Math-diagram pipeline (`Lee2025TextVisuals`) | 2 / [AIED 2025](https://doi.org/10.1007/978-3-031-98459-4_24) | 3 | 2025-01-01 | 1.69 | Introduces an SVG prompting pipeline for math-hint diagrams and a task-specific VQA evaluation protocol. |
| 4 | DiagrammerGPT (`diagrammergpt`) | 2 / [COLM 2024](https://openreview.net/forum?id=NV8yRJRET1) | 1 | 2023-10-18 | 0.34 | Introduces diagram planning and DiagramGLIGEN plus AI2D-Caption; code-platform SVG demonstrations are assessed separately from the raster generator. |
| 5 | SVG-LLM analysis/pipeline (`Cai2023LeveragingLargeLanguage`) | 2 / [WACV 2025](https://openaccess.thecvf.com/content/WACV2025/papers/Cai_An_Investigation_on_LLMs_Visual_Understanding_Ability_using_SVG_for_WACV_2025_paper.pdf) | 0 | 2023-06-09 | 0.00 | Primarily investigates LLM visual capabilities, with an explicit raster-to-SVG bridging and SVG visual-prompting pipeline; this pipeline is included as a secondary method contribution. |
| 6 | vHector (`vhector`) | 2 / [Advances in Neural Information Processing Systems 38](https://doi.org/10.52202/085713-0763) | 0 | 2025-01-01 | 0.00 | Primarily contributes HeisenVec and its long-context benchmark; the vHector family additionally specifies SVG-domain tokens and long-context model variants, retained as a secondary representation/model contribution. |
| 7 | SliDer (`slider`) | 2 / [Proceedings of the AAAI Conference on Artificial Intelligence](https://doi.org/10.1609/aaai.v40i6.42464) | 0 | 2026-03-14 | 0.00 | Derenders slide images into text/image-asset SVG documents and introduces Slide2SVG; embedded image assets remain raster. |
| 8 | AutoFigure-Edit (`autofigure-edit`) | 1 / [ACL 2026 Demonstrations](https://aclanthology.org/2026.acl-demo.6/) | 1 | 2026-01-01 | 1.00 | Provides end-to-end scientific-illustration generation, reference styling and an SVG editing interface. |
### 13. Reasoning / reinforcement-learning post-training

Mode: `publication_then_citation_rate`. Missing citation matches: none.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **SVGen** (`svgen`) | 2 / [Proceedings of the 33rd ACM International Conference on Multimedia](https://doi.org/10.1145/3746027.3755011) | 7 | 2025-10-25 | 7.00 | Uses interpreted drawing steps and training for text-to-SVG generation; releases aligned Text-SVG data. |
| 2 | SVGThinker (`svgthinker`) | 2 / [Proceedings of the 33rd ACM International Conference on Multimedia](https://doi.org/10.1145/3746027.3755392) | 3 | 2025-10-25 | 3.00 | Introduces instruction-aligned reasoning for text-to-SVG generation and curated instruction data. |
| 3 | RLRF (`rlrf`) | 2 / [Advances in Neural Information Processing Systems 38](https://doi.org/10.52202/085713-2023) | 1 | 2025-01-01 | 0.56 | Introduces rendering-aware reinforcement learning and length-aware rewards for SVG code generation. |
| 4 | Reason-SVG (`reason-svg`) | 2 / [CVPR 2026](https://media.eventhosts.cc/Conferences/CVPR2026/CVPR_main_conf_2026_15.pdf) | 0 | 2025-05-30 | 0.00 | Introduces Draw-with-Thought reasoning and reinforcement learning with SVGX-DwT data. |
| 5 | CTRL-S (`ctrl-s`) | 2 / [ECCV 2026 (LNCS)](https://doi.org/10.1007/978-3-032-37271-0_36) | 0 | 2026-01-01 | 0.00 | Introduces group-aligned reasoning, multi-task rewards, SVG-Sophia and code-refinement evaluation. |
### 14. Instruction-based editing of existing SVG content

Mode: `publication_then_date_fallback`. Missing citation matches: internsvg, vectorgym.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **Chat2SVG** (`chat2svg`) | 2 / [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Chat2SVG_Vector_Graphics_Generation_with_Large_Language_Models_and_Image_CVPR_2025_paper.html) | 15 | 2025-06-10 | 11.25 | Combines language-based SVG templates, diffusion refinement and explicit local editing with frozen unedited shapes. |
| 2 | InternSVG (`internsvg`) | 2 / [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/412f33b7bfecf8d0318113a325339c96-Abstract-Conference.html) | missing | year fallback | — | Jointly trains SVG understanding/editing/generation, with SAgoge and SArena; explicit instruction editing is its specialized display lens. |
| 3 | VectorGym / Gym RL (`vectorgym`) | 0 / [Preprint / archival publication unverified](https://arxiv.org/html/2603.29852v2) | missing | year fallback | — | Contributes human-authored multi-task evaluation plus a distinct multi-task RL/curriculum baseline, which is included in the method matrix. |
### 15. Vector animation

Mode: `publication_then_date_fallback`. Missing citation matches: vectorprism.

| Rank | Work | Publication rank / evidence | Count | Indexed date | Rate | Assignment rationale |
|---:|---|---|---:|---|---:|---|
| 1 | **AniClipart** (`aniclipart`) | 2 / [IJCV 2025](https://scholars.cityu.edu.hk/en/publications/aniclipart-clipart-animation-with-text-to-video-priors/) | 5 | 2024-12-27 | 2.80 | Optimizes text-guided clipart motion; the layered variant requires manually grouped parts. |
| 2 | Vector Prism (`vectorprism`) | 2 / [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/papers/Yun_Vector_Prism_Animating_Vector_Graphics_by_Stratifying_Semantic_Structure_CVPR_2026_paper.pdf) | missing | year fallback | — | Recovers semantic SVG groups to drive instruction-conditioned animation. |
| 3 | VectorTalker (`vectortalker`) | 0 / [Preprint / archival publication unverified](https://arxiv.org/html/2312.11568v1) | 1 | 2023-12-18 | 0.36 | Animates vector talking faces from audio using progressive vectorization. |
| 4 | Decomate (`decomate`) | 0 / [Preprint / archival publication unverified](https://arxiv.org/html/2511.06297v1) | 0 | 2025-11-09 | 0.00 | Provides interactive SVG semantic restructuring and natural-language animation authoring. |
| 5 | VAnim (`vanim`) | 0 / [Preprint / archival publication unverified](https://arxiv.org/html/2605.01517v1) | 0 | 2026-05-02 | 0.00 | Predicts sparse state updates on existing SVG elements; introduces SVGAnim-134k and animation evaluation. |
| 6 | LiveSVG (`livesvg`) | 0 / [Preprint / archival publication unverified](https://arxiv.org/html/2605.30174v1) | 0 | 2026-05-28 | 0.00 | Transfers video motion into existing SVGs and introduces ChallengeSVG evaluation data. |

[Run the selection script](select-representatives.py) · [Machine-readable rankings](representative-selection.json) · [All candidate citation records and identity decisions](citation-snapshot.json)
