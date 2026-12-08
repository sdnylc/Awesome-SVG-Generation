<p align="center"><img src="assets/header.svg" alt="" width="960"></p>

<h1 align="center">Awesome SVG Generation</h1>

<p align="center"><img alt="Papers" src="assets/badges/papers-83.svg"> <img alt="Compared methods" src="assets/badges/compared-methods-74.svg"> <img alt="Datasets" src="assets/badges/datasets-13.svg"></p>

<p align="center">A companion to <strong>Towards Structured and Editable SVG Generation: A Survey</strong>, organizing research by how SVGs are produced and how their source structure supports editing.</p>

## Contents

**🧭 Research map**<br>
[Overview](#overview) · [Taxonomy](#taxonomy) · [Applications](#applications) · [Open questions](#open-questions)

**🔬 Methods and comparison**<br>
[Optimization-based methods](#optimization-based-methods) · [Generative-model-based methods](#generative-model-based-methods) · [Hybrid methods](#hybrid-methods) · [Structure and editability comparison](#structure-and-editability-comparison)

**📚 Resources and scope**<br>
[Datasets](#datasets) · [Benchmarks and evaluation](#benchmarks-and-evaluation) · [Related representations and surveys](#related-representations-and-surveys) · [Survey scope and paper inventory](#survey-scope-and-paper-inventory)

## Overview

**Structuredness** is the degree to which an SVG organizes visual content into compact, semantically meaningful, separable source units: primitives, objects, parts, layers, groups and reusable components. **Editability** is the ability to modify the intended object, geometry or style through those units while keeping the edit localized and preserving non-target content.

A file can render correctly yet contain many entangled paths. Semantic grouping can make selection easier, but editing also depends on geometric parameterization, coupling and complexity. Visual fidelity, source structure and editability therefore require separate evidence.

<p align="right"><a href="#contents">↑ Contents</a></p>

## Taxonomy

Methods are organized into three top-level families by how vector geometry is obtained at inference: per-instance optimization of vector parameters, learned generation of vector representations, or hybrid methods that predict initial vector primitives with a generative model and then refine their geometry by per-instance optimization. Within the two constituent families, the following facets are complementary rather than mutually exclusive.

| Family | Facet | What the survey examines |
| --- | --- | --- |
| Optimization | Optimized representations | Paths and strokes, smooth geometric representations, neural or latent parameterizations. |
| Optimization | Initialization | Random starts, image-derived geometry, semantic or generative priors. |
| Optimization | Granularity | Joint fitting, path-wise updates, layers and semantic components. |
| Optimization | Objectives | Reconstruction, text–image alignment, diffusion guidance and geometric or structural constraints. |
| Optimization | Schedule | Progressive construction, coarse-to-fine fitting and staged refinement. |
| Generative models | Representation and tokenization | Explicit commands, hierarchical components, discrete or continuous latents, and native SVG code. |
| Generative models | Model backbones | VAEs, autoregressive models, diffusion models, LLMs and multimodal LLMs. |
| Generative models | Training strategies | Vector supervision, rendered-image supervision, instruction tuning and reinforcement learning. |

<details>
<summary>View the taxonomy figure</summary>

![Method taxonomy](assets/taxonomy-current.png)

</details>

Paper titles and Paper badges link to primary sources. Venue badges show the verified publication venue, or arXiv for preprints. Code badges identify available implementations; Repository badges identify project repositories without a verified implementation release. Data, models and demos are labeled separately.

<p align="right"><a href="#contents">↑ Contents</a></p>

## Optimization-based methods

These methods fit vector parameters to each instance. Initialization, path budgets, layer ordering and regularizers shape the trade-off between appearance and manageable source geometry.

| Paper | Venue | Focus | Resources |
| --- | --- | --- | --- |
| [Effective Clipart Image Vectorization through Direct Optimization of Bezigons](https://doi.org/10.1109/tvcg.2015.2440273) | ![IEEE TVCG 2016](assets/badges/ieee-tvcg-2016.svg) | Direct boundary optimization with geometric priors. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/tvcg.2015.2440273) |
| [Photo2ClipArt: Image Abstraction and Vectorization Using Layered Linear Gradients](https://doi.org/10.1145/3130800.3130888) | ![ACM TOG 2017](assets/badges/acm-tog-2017.svg) | Editable layered polygons with linear-gradient fills. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3130800.3130888) |
| [Differentiable vector graphics rasterization for editing and learning](https://doi.org/10.1145/3414685.3417871) | ![ACM TOG 2020](assets/badges/acm-tog-2020.svg) | Differentiable vector rasterization for fitting, learning and editing. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3414685.3417871) [![Code](assets/badges/code-github-github.svg)](https://github.com/BachiLi/diffvg) |
| [CLIPasso: Semantically-Aware Object Sketching](https://doi.org/10.1145/3528223.3530068) | ![ACM TOG 2022](assets/badges/acm-tog-2022.svg) | Image-conditioned object sketching with semantic guidance. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3528223.3530068) [![Code](assets/badges/code-github-github.svg)](https://github.com/yael-vinker/CLIPasso) |
| [CLIPDraw: Exploring Text-To-Drawing Synthesis Through Language-Image Encoders](https://doi.org/10.52202/068431-0376) | ![NeurIPS 2022](assets/badges/neurips-2022.svg) | Text-guided optimization of vector strokes. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.52202/068431-0376) [![Code](assets/badges/code-github-github.svg)](https://github.com/kvfrans/clipdraw) |
| [Towards Layer-wise Image Vectorization](https://doi.org/10.1109/cvpr52688.2022.01583) | ![CVPR 2022](assets/badges/cvpr-2022.svg) | Progressive layered vectorization with geometric constraints. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/cvpr52688.2022.01583) [![Code](assets/badges/code-github-github.svg)](https://github.com/Picsart-AI-Research/LIVE-Layerwise-Image-Vectorization) |
| [StyleCLIPDraw: Coupling Content and Style in Text-to-Drawing Translation](https://www.ijcai.org/proceedings/2022/688) | ![IJCAI 2022](assets/badges/ijcai-2022.svg) | Joint text-content and image-style guidance for drawings. | [![Paper](assets/badges/paper-read.svg)](https://www.ijcai.org/proceedings/2022/688) [![Code](assets/badges/code-github-github.svg)](https://github.com/pschaldenbrand/StyleCLIPDraw) |
| [CLIPascene: Scene Sketching with Different Types and Levels of Abstraction](https://doi.org/10.1109/iccv51070.2023.00383) | ![ICCV 2023](assets/badges/iccv-2023.svg) | Scene sketching with foreground/background separation and controllable abstraction. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/iccv51070.2023.00383) [![Code](assets/badges/code-github-github.svg)](https://github.com/yael-vinker/SceneSketch) |
| [DiffSketcher: Text Guided Vector Sketch Synthesis through Latent Diffusion Models](https://doi.org/10.52202/075280-0698) | ![NeurIPS 2023](assets/badges/neurips-2023.svg) | Diffusion-guided optimization of vector sketches. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.52202/075280-0698) [![Code](assets/badges/code-github-github.svg)](https://github.com/ximinng/DiffSketcher) |
| [VectorFusion: Text-to-SVG by Abstracting Pixel-Based Diffusion Models](https://doi.org/10.1109/cvpr52729.2023.00190) | ![CVPR 2023](assets/badges/cvpr-2023.svg) | Distilling text-to-image diffusion priors into SVG paths. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/cvpr52729.2023.00190) [![Project](assets/badges/project-page.svg)](https://ajayj.com/vectorfusion) |
| [VectorTalker: SVG Talking Face Generation with Progressive Vectorisation](https://doi.org/10.48550/arxiv.2312.11568) | ![arXiv 2023](assets/badges/arxiv-2023.svg) | Audio-driven vector talking faces with progressive vectorization. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.48550/arxiv.2312.11568) |
| [Word-As-Image for Semantic Typography](https://doi.org/10.1145/3592123) | ![ACM TOG 2023](assets/badges/acm-tog-2023.svg) | Semantic glyph deformation with legibility constraints. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3592123) [![Code](assets/badges/code-github-github.svg)](https://github.com/Shiriluz/Word-As-Image) |
| [Segmentation-Guided Layer-Wise Image Vectorization with Gradient Fills](https://doi.org/10.1007/978-3-031-72684-2_10) | ![ECCV 2024](assets/badges/eccv-2024.svg) | Segmentation-guided layers with gradient fills. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1007/978-3-031-72684-2_10) |
| [SVGDreamer: Text Guided SVG Generation with Diffusion Model](https://doi.org/10.1109/cvpr52733.2024.00435) | ![CVPR 2024](assets/badges/cvpr-2024.svg) | Semantic component decomposition and vector diffusion optimization. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/cvpr52733.2024.00435) [![Code](assets/badges/code-github-github.svg)](https://github.com/ximinng/SVGDreamer) |
| [Text-to-Vector Generation with Neural Path Representation](https://doi.org/10.1145/3658204) | ![ACM TOG 2024](assets/badges/acm-tog-2024.svg) | Text-to-vector generation using neural path representations. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3658204) [![Project](assets/badges/project-page.svg)](https://intchous.github.io/T2V-NPR/) |
| [AniClipart: Clipart Animation with Text-to-Video Priors](https://doi.org/10.1007/s11263-024-02306-1) | ![IJCV 2025](assets/badges/ijcv-2025.svg) | Text-to-video-guided optimization of clipart motion. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1007/s11263-024-02306-1) [![Code](assets/badges/code-github-github.svg)](https://github.com/kingnobro/AniClipart) |
| [CLIPDraw++: Text-to-Sketch Synthesis with Simple Primitives](https://openaccess.thecvf.com/content/CVPR2025W/CVEU/html/Mathur_CLIPDraw_Text-to-Sketch_Synthesis_with_Simple_Primitives_CVPRW_2025_paper.html) | ![CVPRW 2025](assets/badges/cvprw-2025.svg) | Text-to-sketch optimization with simple geometric primitives. | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/CVPR2025W/CVEU/html/Mathur_CLIPDraw_Text-to-Sketch_Synthesis_with_Simple_Primitives_CVPRW_2025_paper.html) [![Project](assets/badges/project-page.svg)](https://clipdrawx.github.io/) |
| [Image Vectorization with Depth: Convexified Shape Layers with Depth Ordering](https://doi.org/10.1137/24m1692551) | ![SIAM JIS 2025](assets/badges/siam-jis-2025.svg) | Depth ordering and shape completion for layered vectorization. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1137/24m1692551) |
| [LayerPeeler: Autoregressive Peeling for Layer-wise Image Vectorization](https://doi.org/10.1145/3757377.3763964) | ![SIGGRAPH Asia 2025](assets/badges/siggraph-asia-2025.svg) | Autoregressive raster-layer peeling followed by vectorization. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3757377.3763964) [![Code](assets/badges/code-github-github.svg)](https://github.com/kingnobro/LayerPeeler) |
| [NeuralSVG: An Implicit Representation for Text-to-Vector Generation](https://openaccess.thecvf.com/content/ICCV2025/html/Polaczek_NeuralSVG_An_Implicit_Representation_for_Text-to-Vector_Generation_ICCV_2025_paper.html) | ![ICCV 2025](assets/badges/iccv-2025.svg) | Implicit neural shape parameterization for text-to-SVG optimization. | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/ICCV2025/html/Polaczek_NeuralSVG_An_Implicit_Representation_for_Text-to-Vector_Generation_ICCV_2025_paper.html) [![Code](assets/badges/code-github-github.svg)](https://github.com/SagiPolaczek/NeuralSVG) |
| [Layered Image Vectorization via Semantic Simplification](https://doi.org/10.1109/cvpr52734.2025.00724) | ![CVPR 2025](assets/badges/cvpr-2025.svg) | Semantic simplification followed by progressive layered reconstruction. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/cvpr52734.2025.00724) |
| [SVGDreamer++: Advancing Editability and Diversity in Text-Guided SVG Generation](https://doi.org/10.1109/tpami.2025.3547889) | ![IEEE TPAMI 2025](assets/badges/ieee-tpami-2025.svg) | Hierarchical semantic components and path control for SVG synthesis. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/tpami.2025.3547889) [![Repository](assets/badges/repository-github-github.svg)](https://github.com/ximinng/SVGDreamerV2) |
| [VectorPainter: Advanced Stylized Vector Graphics Synthesis Using Stroke-Style Priors](https://doi.org/10.1109/icme59968.2025.11210204) | ![ICME 2025](assets/badges/icme-2025.svg) | Reference-style guidance for text-to-SVG optimization. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/icme59968.2025.11210204) [![Code](assets/badges/code-github-github.svg)](https://github.com/hjc-owo/VectorPainter) |
| [CraftSVG: Multi-Object Text-to-SVG Synthesis via Layout Guided Diffusion](https://doi.org/10.1109/wacv61042.2026.00252) | ![WACV 2026](assets/badges/wacv-2026.svg) | Layout-guided multi-object SVG generation. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/wacv61042.2026.00252) |
| [LiveSVG: Zero-Shot SVG Animation via Video Generation](https://arxiv.org/abs/2605.30174) | ![arXiv 2026](assets/badges/arxiv-2026.svg) | Video-guided animation by fitting the original SVG geometry. | [![Paper](assets/badges/paper-read.svg)](https://arxiv.org/abs/2605.30174) [![Project](assets/badges/project-page.svg)](https://levymsn.github.io/LiveSVG/) |

<p align="right"><a href="#contents">↑ Contents</a></p>

## Generative-model-based methods

These methods learn distributions over commands, components, latents or SVG code. Their output organization depends on the representation and training supervision; compact model tokens alone do not establish compact or semantically organized SVG source.

| Paper | Venue | Focus | Resources |
| --- | --- | --- | --- |
| [A Learned Representation for Scalable Vector Graphics](https://doi.org/10.1109/iccv.2019.00802) | ![ICCV 2019](assets/badges/iccv-2019.svg) | Learned command sequences for vector glyphs. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/iccv.2019.00802) [![Code](assets/badges/code-github-github.svg)](https://github.com/magenta/magenta/tree/main/magenta/models/svg_vae) |
| [DeepSVG: A Hierarchical Generative Network for Vector Graphics Animation](https://proceedings.neurips.cc/paper/2020/hash/bcf9d6bd14a2095866ce8c950b702341-Abstract.html) | ![NeurIPS 2020](assets/badges/neurips-2020.svg) | Hierarchical latent representations of SVG paths and graphics. | [![Paper](assets/badges/paper-read.svg)](https://proceedings.neurips.cc/paper/2020/hash/bcf9d6bd14a2095866ce8c950b702341-Abstract.html) [![Code](assets/badges/code-github-github.svg)](https://github.com/alexandre01/deepsvg) |
| [Im2Vec: Synthesizing Vector Graphics without Vector Supervision](https://doi.org/10.1109/cvpr46437.2021.00726) | ![CVPR 2021](assets/badges/cvpr-2021.svg) | Vector generation trained through raster supervision. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/cvpr46437.2021.00726) [![Code](assets/badges/code-github-github.svg)](https://github.com/preddy5/Im2Vec) |
| [IconShop: Text-Guided Vector Icon Synthesis with Autoregressive Transformers](https://doi.org/10.1145/3618364) | ![ACM TOG 2023](assets/badges/acm-tog-2023.svg) | Text-conditioned autoregressive vector icon generation. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3618364) [![Code](assets/badges/code-github-github.svg)](https://github.com/kingnobro/IconShop) |
| [DeepIcon: A Hierarchical Network for Layer-Wise Icon Vectorization](https://doi.org/10.1109/dicta63115.2024.00023) | ![DICTA 2024](assets/badges/dicta-2024.svg) | Hierarchical image-conditioned icon vectorization. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/dicta63115.2024.00023) |
| [DiagrammerGPT: Generating Open-Domain, Open-Platform Diagrams via LLM Planning](https://openreview.net/forum?id=NV8yRJRET1) | ![COLM 2024](assets/badges/colm-2024.svg) | LLM-based entity, relation and layout planning; includes an SVG extension. | [![Paper](assets/badges/paper-read.svg)](https://openreview.net/forum?id=NV8yRJRET1) [![Code](assets/badges/code-github-github.svg)](https://github.com/aszala/DiagrammerGPT) |
| [Vector Graphics Generation via Mutually Impulsed Dual-domain Diffusion](https://openaccess.thecvf.com/content/CVPR2024/html/Zhao_Vector_Graphics_Generation_via_Mutually_Impulsed_Dual-domain_Diffusion_CVPR_2024_paper.html) | ![CVPR 2024](assets/badges/cvpr-2024.svg) | Coupled vector/pixel diffusion with cross-domain guidance. | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/CVPR2024/html/Zhao_Vector_Graphics_Generation_via_Mutually_Impulsed_Dual-domain_Diffusion_CVPR_2024_paper.html) |
| [StrokeNUWA: Tokenizing Strokes for Vector Graphic Synthesis](https://proceedings.mlr.press/v235/tang24h.html) | ![ICML 2024](assets/badges/icml-2024.svg) | Compressed stroke tokens for vector graphics generation. | [![Paper](assets/badges/paper-read.svg)](https://proceedings.mlr.press/v235/tang24h.html) [![Code](assets/badges/code-github-github.svg)](https://github.com/ProjectNUWA/StrokeNUWA) |
| [SVGFusion: A VAE-Diffusion Transformer for Vector Graphic Generation](https://arxiv.org/abs/2412.10437) | ![arXiv 2024](assets/badges/arxiv-2024.svg) | Vector-pixel VAE and diffusion transformer for SVG generation. | [![Paper](assets/badges/paper-read.svg)](https://arxiv.org/abs/2412.10437) [![Repository](assets/badges/repository-github-github.svg)](https://github.com/ximinng/SVGFusion) |
| [VecFusion: Vector Font Generation with Diffusion](https://doi.org/10.1109/cvpr52733.2024.00759) | ![CVPR 2024](assets/badges/cvpr-2024.svg) | Cascaded raster/vector diffusion for vector fonts. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/cvpr52733.2024.00759) [![Repository](assets/badges/repository-github-github.svg)](https://github.com/vikasTmz/VecFusion_CVPR24) |
| [Style Customization of Text-to-Vector Generation with Image Diffusion Priors](https://research.adobe.com/publication/style-customization-of-text-to-vector-generation-with-image-diffusion-priors/) | ![SIGGRAPH 2025](assets/badges/siggraph-2025.svg) | Image-reference style customization in text-to-vector diffusion. | [![Paper](assets/badges/paper-read.svg)](https://research.adobe.com/publication/style-customization-of-text-to-vector-generation-with-image-diffusion-priors/) [![Code](assets/badges/code-github-github.svg)](https://github.com/intchous/custom-svg-style) |
| [Decomate: Leveraging Generative Models for Co-Creative SVG Animation](https://arxiv.org/abs/2511.06297) | ![arXiv 2025](assets/badges/arxiv-2025.svg) | Interactive semantic SVG restructuring and language-guided animation. | [![Paper](assets/badges/paper-read.svg)](https://arxiv.org/abs/2511.06297) [![Demo](assets/badges/demo-try-huggingface.svg)](https://huggingface.co/spaces/PrompTartLAB/Decomate) |
| [LayerTracer: Cognitive-Aligned Layered SVG Synthesis via Diffusion Transformer](https://openaccess.thecvf.com/content/ICCV2025/html/Song_LayerTracer_Cognitive-Aligned_Layered_SVG_Synthesis_via_Diffusion_Transformer_ICCV_2025_paper.html) | ![ICCV 2025](assets/badges/iccv-2025.svg) | Diffusion-based semantic layer synthesis followed by vectorization. | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/ICCV2025/html/Song_LayerTracer_Cognitive-Aligned_Layered_SVG_Synthesis_via_Diffusion_Transformer_ICCV_2025_paper.html) [![Code](assets/badges/code-github-github.svg)](https://github.com/showlab/LayerTracer) |
| [Empowering LLMs to Understand and Generate Complex Vector Graphics](https://doi.org/10.1109/cvpr52734.2025.01815) | ![CVPR 2025](assets/badges/cvpr-2025.svg) | Instruction tuning for SVG code understanding and generation. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/cvpr52734.2025.01815) [![Code](assets/badges/code-github-github.svg)](https://github.com/ximinng/LLM4SVG) |
| [From Text to Visuals: Using LLMs to Generate Math Diagrams with Vector Graphics](https://doi.org/10.1007/978-3-031-98459-4_24) | ![AIED 2025](assets/badges/aied-2025.svg) | LLM prompting for SVG math diagrams accompanying textual hints. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1007/978-3-031-98459-4_24) |
| [OmniSVG: A Unified Scalable Vector Graphics Generation Model](https://doi.org/10.52202/085713-3791) | ![NeurIPS 2025](assets/badges/neurips-2025.svg) | Multimodal generation of vector-native SVG command tokens. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.52202/085713-3791) [![Code](assets/badges/code-github-github.svg)](https://github.com/OmniSVG/OmniSVG) |
| [Rendering-Aware Reinforcement Learning for Vector Graphics Generation](https://doi.org/10.52202/085713-2023) | ![NeurIPS 2025](assets/badges/neurips-2025.svg) | Rendering-aware reinforcement learning for SVG code generation. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.52202/085713-2023) [![Project](assets/badges/project-page.svg)](https://starvector.github.io/rlrf/) |
| [StarVector: Generating Scalable Vector Graphics Code from Images and Text](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) | ![CVPR 2025](assets/badges/cvpr-2025.svg) | Image/text-conditioned native SVG code generation. | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) [![Code](assets/badges/code-github-github.svg)](https://github.com/joanrod/star-vector) |
| [An Investigation on LLMs' Visual Understanding Ability Using SVG for Image-Text Bridging](https://openaccess.thecvf.com/content/WACV2025/papers/Cai_An_Investigation_on_LLMs_Visual_Understanding_Ability_using_SVG_for_WACV_2025_paper.pdf) | ![WACV 2025](assets/badges/wacv-2025.svg) | SVG-based image–text bridging and analysis of LLM visual capabilities. | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/WACV2025/papers/Cai_An_Investigation_on_LLMs_Visual_Understanding_Ability_using_SVG_for_WACV_2025_paper.pdf) [![Repository](assets/badges/repository-github-github.svg)](https://github.com/mu-cai/svg-llm) |
| [SVGBuilder: Component-Based Colored SVG Generation with Text-Guided Autoregressive Transformers](https://doi.org/10.1609/aaai.v39i3.32236) | ![AAAI 2025](assets/badges/aaai-2025.svg) | Text-guided autoregressive generation of colored SVG components. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1609/aaai.v39i3.32236) [![Project](assets/badges/project-page.svg)](https://svgbuilder.github.io/) |
| [SVGen: Interpretable Vector Graphics Generation with Large Language Models](https://doi.org/10.1145/3746027.3755011) | ![ACM MM 2025](assets/badges/acm-mm-2025.svg) | Interpretable drawing plans for text-to-SVG generation. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3746027.3755011) [![Code](assets/badges/code-github-github.svg)](https://github.com/gitcat-404/SVGen) |
| [SVGThinker: Instruction-Aligned and Reasoning-Driven Text-to-SVG Generation](https://doi.org/10.1145/3746027.3755392) | ![ACM MM 2025](assets/badges/acm-mm-2025.svg) | Instruction-aligned reasoning for text-to-SVG generation. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3746027.3755392) [![Model](assets/badges/model-weights-huggingface.svg)](https://huggingface.co/Caffin/SVGThinker-7B) |
| [SwiftSketch: A Diffusion Model for Image-to-Vector Sketch Generation](https://doi.org/10.1145/3721238.3730612) | ![SIGGRAPH 2025](assets/badges/siggraph-2025.svg) | Direct diffusion over vector stroke coordinates. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3721238.3730612) [![Code](assets/badges/code-github-github.svg)](https://github.com/swiftsketch/SwiftSketch) |
| [VectorWeaver: Transformers-Based Diffusion Model for Vector Graphics Generation](https://doi.org/10.5220/0013185100003912) | ![VISIGRAPP 2025](assets/badges/visigrapp-2025.svg) | Transformer VAE and diffusion for vector graphics generation. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.5220/0013185100003912) [![Code](assets/badges/code-github-github.svg)](https://github.com/CTLab-ITMO/VGLib/tree/main/VectorWeaver) |
| [vHector and HeisenVec: Scalable Vector Graphics Generation Through Large Language Models](https://openreview.net/forum?id=diYaFg8pqm) | ![NeurIPS 2025](assets/badges/neurips-2025.svg) | HeisenVec corpus, SVG-domain tokenization and long-context models. | [![Paper](assets/badges/paper-read.svg)](https://openreview.net/forum?id=diYaFg8pqm) [![Code](assets/badges/code-github-github.svg)](https://github.com/LeonardoZini/vHector) |
| [AutoFigure-Edit: Generating Editable Scientific Illustrations via Reference-Guided Styling](https://aclanthology.org/2026.acl-demo.6/) | ![ACL Demo 2026](assets/badges/acl-demo-2026.svg) | Component-level editable scientific illustrations with reference styling. | [![Paper](assets/badges/paper-read.svg)](https://aclanthology.org/2026.acl-demo.6/) [![Code](assets/badges/code-github-github.svg)](https://github.com/ResearAI/AutoFigure-Edit) |
| [Reliable Reasoning in SVG-LLMs via Multi-Task Multi-Reward Reinforcement Learning](https://doi.org/10.1007/978-3-032-37271-0_36) | ![ECCV 2026](assets/badges/eccv-2026.svg) | Multi-task, multi-reward reasoning, correction and refinement. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1007/978-3-032-37271-0_36) [![Code](assets/badges/code-github-github.svg)](https://github.com/hmwang2002/CTRL-S) |
| [DuetSVG: Unified Multimodal SVG Generation with Internal Visual Guidance](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_DuetSVG_Unified_Multimodal_SVG_Generation_with_Internal_Visual_Guidance_CVPR_2026_paper.html) | ![CVPR 2026](assets/badges/cvpr-2026.svg) | Unified image/SVG generation with internal visual guidance. | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_DuetSVG_Unified_Multimodal_SVG_Generation_with_Internal_Visual_Guidance_CVPR_2026_paper.html) [![Project](assets/badges/project-page.svg)](https://intchous.github.io/DuetSVG-site/) |
| [Hierarchical SVG Tokenization: Learning Compact Visual Programs for Scalable Vector Graphics Modeling](https://arxiv.org/abs/2604.05072) | ![arXiv 2026](assets/badges/arxiv-2026.svg) | Geometry-aware hierarchical tokenization and curriculum learning. | [![Paper](assets/badges/paper-read.svg)](https://arxiv.org/abs/2604.05072) [![Code](assets/badges/code-github-github.svg)](https://github.com/ximinng/HiVG) |
| [InternSVG: Towards Unified SVG Tasks with Multimodal Large Language Models](https://openreview.net/forum?id=YxqnNNs3sf) | ![ICLR 2026](assets/badges/iclr-2026.svg) | Unified SVG understanding, editing, generation and animation. | [![Paper](assets/badges/paper-read.svg)](https://openreview.net/forum?id=YxqnNNs3sf) [![Code](assets/badges/code-github-github.svg)](https://github.com/hmwang2002/InternSVG) |
| [Stroke Modeling Enables Vectorized Character Generation with Large Vectorized Glyph Model](https://openaccess.thecvf.com/content/WACV2026/html/Zhang_Stroke_Modeling_Enables_Vectorized_Character_Generation_with_Large_Vectorized_Glyph_WACV_2026_paper.html) | ![WACV 2026](assets/badges/wacv-2026.svg) | Next-stroke modeling of vectorized Chinese characters. | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/WACV2026/html/Zhang_Stroke_Modeling_Enables_Vectorized_Character_Generation_with_Large_Vectorized_Glyph_WACV_2026_paper.html) |
| [Reason-SVG: Enhancing Structured Reasoning for Vector Graphics Generation with Reinforcement Learning](https://arxiv.org/abs/2505.24499) | ![CVPR 2026](assets/badges/cvpr-2026.svg) | Structured drawing reasoning and reinforcement learning. | [![Paper](assets/badges/paper-read.svg)](https://arxiv.org/abs/2505.24499) |
| [SemLayer: Semantic-aware Generative Segmentation and Layer Construction for Abstract Icons](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_SemLayer_Semantic-aware_Generative_Segmentation_and_Layer_Construction_for_Abstract_Icons_CVPR_2026_paper.html) | ![CVPR 2026](assets/badges/cvpr-2026.svg) | Semantic segmentation and layer recovery for flattened icons. | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_SemLayer_Semantic-aware_Generative_Segmentation_and_Layer_Construction_for_Abstract_Icons_CVPR_2026_paper.html) [![Project](assets/badges/project-page.svg)](https://xxuhaiyang.github.io/SemLayer/) |
| [Semantic Document Derendering: SVG Reconstruction via Vision-Language Modeling](https://arxiv.org/abs/2511.13478) | ![AAAI 2026](assets/badges/aaai-2026.svg) | Semantic document reconstruction as SVG with embedded image assets. | [![Paper](assets/badges/paper-read.svg)](https://arxiv.org/abs/2511.13478) [![Repository](assets/badges/repository-github-github.svg)](https://github.com/adamhazimeh/SliDer) |
| [VAnim: Rendering-Aware Sparse State Modeling for Structure-Preserving Vector Animation](https://arxiv.org/abs/2605.01517) | ![arXiv 2026](assets/badges/arxiv-2026.svg) | Sparse state updates over persistent SVG elements for animation. | [![Paper](assets/badges/paper-read.svg)](https://arxiv.org/abs/2605.01517) |
| [VecGlypher: Unified Vector Glyph Generation with Language Models](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_VecGlypher_Unified_Vector_Glyph_Generation_with_Language_Models_CVPR_2026_paper.html) | ![CVPR 2026](assets/badges/cvpr-2026.svg) | Text/image-conditioned glyph generation with language models. | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_VecGlypher_Unified_Vector_Glyph_Generation_with_Language_Models_CVPR_2026_paper.html) [![Code](assets/badges/code-github-github.svg)](https://github.com/xk-huang/VecGlypher) |
| [Vector Calligrapher: Generating Scalable Vector Graphics via Structured Linguistic Supervision](https://aclanthology.org/2026.acl-long.511/) | ![ACL 2026](assets/badges/acl-2026.svg) | Linguistically controlled vector glyph generation and VectorFont data. | [![Paper](assets/badges/paper-read.svg)](https://aclanthology.org/2026.acl-long.511/) [![Repository](assets/badges/repository-github-github.svg)](https://github.com/baudzhou/vector-calligrapher) |
| [Vector Prism: Animating Vector Graphics by Stratifying Semantic Structure](https://openaccess.thecvf.com/content/CVPR2026/html/Yun_Vector_Prism_Animating_Vector_Graphics_by_Stratifying_Semantic_Structure_CVPR_2026_paper.html) | ![CVPR 2026](assets/badges/cvpr-2026.svg) | Semantic grouping of vector graphics for animation. | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/CVPR2026/html/Yun_Vector_Prism_Animating_Vector_Graphics_by_Stratifying_Semantic_Structure_CVPR_2026_paper.html) [![Code](assets/badges/code-github-github.svg)](https://github.com/YeolJ00/vector-prism) |
| [VectorArk: Learning Practical Image Vectorization with Rounded Polygon Representation](https://openaccess.thecvf.com/content/CVPR2026/html/Gehlaut_VectorArk_Learning_Practical_Image_Vectorization_with_Rounded_Polygon_Representation_CVPR_2026_paper.html) | ![CVPR 2026](assets/badges/cvpr-2026.svg) | Robust image vectorization with rounded polygon representations. | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/CVPR2026/html/Gehlaut_VectorArk_Learning_Practical_Image_Vectorization_with_Rounded_Polygon_Representation_CVPR_2026_paper.html) [![Project](assets/badges/project-page.svg)](https://vectorark.github.io/) |
| [VectorGym: A Multitask Benchmark for SVG Code Generation, Sketching, and Editing](https://doi.org/10.48550/arxiv.2603.29852) | ![arXiv 2026](assets/badges/arxiv-2026.svg) | Multitask SVG benchmark with a reinforcement-learning procedure. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.48550/arxiv.2603.29852) [![Project](assets/badges/project-page.svg)](https://haorandai.com/vectorgym/) |

<p align="right"><a href="#contents">↑ Contents</a></p>

## Hybrid methods

At inference time, these methods reuse generative backbones and representations to predict initial vector primitives and then apply per-instance optimization to refine their geometry for the current input. SuperSVG is listed once under its optimization-refined variant (SuperSVG-F), which refines the paths predicted by its feed-forward base model (SuperSVG-B).

| Paper | Venue | Focus | Resources |
| --- | --- | --- | --- |
| [DeepVecFont: Synthesizing High-quality Vector Fonts via Dual-modality Learning](https://doi.org/10.1145/3478513.3480488) | ![ACM TOG 2021](assets/badges/acm-tog-2021.svg) | Joint raster/vector learning for few-shot font synthesis. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3478513.3480488) [![Code](assets/badges/code-github-github.svg)](https://github.com/yizhiwang96/deepvecfont) |
| [SuperSVG: Superpixel-Based Scalable Vector Graphics Synthesis](https://doi.org/10.1109/cvpr52733.2024.02351) | ![CVPR 2024](assets/badges/cvpr-2024.svg) | Learned coarse-to-fine vectorization of superpixels. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/cvpr52733.2024.02351) [![Code](assets/badges/code-github-github.svg)](https://github.com/sjtuplayer/SuperSVG) |
| [Chat2SVG: Vector Graphics Generation with Large Language Models and Image Diffusion Models](https://doi.org/10.1109/CVPR52734.2025.02206) | ![CVPR 2025](assets/badges/cvpr-2025.svg) | LLM-based SVG construction followed by diffusion-guided refinement. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/CVPR52734.2025.02206) [![Code](assets/badges/code-github-github.svg)](https://github.com/kingnobro/chat2svg) |

<p align="right"><a href="#contents">↑ Contents</a></p>

## Structure and editability comparison

The comparison uses six columns, with structure and editability in the same table:

| Column | Aspect | Interpretation |
| --- | --- | --- |
| Method (input) | Task | Method identity and input modality. |
| Semantic units | Structure | Whether source units correspond to recognizable objects, parts, foreground/background, geometry or text. |
| Organization | Structure | How paths, layers, groups, persistent IDs or reusable components are separated and related. |
| Compactness | Structure | Control or measurement of exported paths, points, layers, source length or sparse animation updates. |
| Edit operations | Editability | Concrete geometry, style, object or animation edits to existing source content. |
| Non-target preservation | Editability | Evidence that untargeted source or visual content is protected during an edit. |

**Evidence notation:** M = reported mechanism; D = qualitative demonstration; Q = relevant quantitative evaluation. These denote evidence types, not scores. NR = not established in the inspected work; N/A = inapplicable to SVG output. G/S/O/A = geometry/style/object/animation edits. Inputs I/T/S/A/V = image/text/SVG/audio/video; class = glyph label; none = unconditional; program = symbolic graphics input.

The survey paper compares the 68 SVG-output entries (25 optimization-based, 40 generative-model-based, and 3 hybrid); this repository table retains all 74 method or system contributions by also including six non-SVG contextual entries (marked N/A). A path budget or preprocessing step is not a quality guarantee, and preserving fixed source is different from preserving every rendered pixel.

<details>
<summary>Expand the complete 74-entry comparison</summary>

| Method (input) | Semantic units | Organization | Compactness | Edit operations | Non-target preservation |
| --- | --- | --- | --- | --- | --- |
| [Bezigon optimization](https://doi.org/10.1109/tvcg.2015.2440273) (I) | NR | Paths | Initialization [M] | G [M] | NR |
| [Photo2ClipArt](https://doi.org/10.1145/3130800.3130888) (I) | NR | Layers [M] | Layer penalty [M] | S,O [D] | NR |
| [DiffVG](https://doi.org/10.1145/3414685.3417871) (I/S) | NR | Paths | Budget [M] | G,S [D] | NR |
| [CLIPDraw](https://doi.org/10.52202/068431-0376) (T) | NR | Strokes | Budget [M] | NR | NR |
| [CLIPasso](https://doi.org/10.1145/3528223.3530068) (I) | NR | Strokes | Budget [M] | NR | NR |
| [LIVE](https://doi.org/10.1109/cvpr52688.2022.01583) (I) | NR | Layers [M] | Budget [M] | NR | NR |
| [StyleCLIPDraw](https://www.ijcai.org/proceedings/2022/688) (T+I) | NR | Strokes | NR | NR | NR |
| [CLIPascene](https://doi.org/10.1109/iccv51070.2023.00383) (I) | FG/BG [M] | Separate sets [M] | Suppression [M] | S [D] | NR |
| [DiffSketcher](https://doi.org/10.52202/075280-0698) (T) | NR | Strokes | Stroke budget [M] | NR | NR |
| [VectorFusion](https://doi.org/10.1109/cvpr52729.2023.00190) (T) | NR | Paths | Budget [M] | NR | NR |
| [VectorTalker](https://doi.org/10.48550/arxiv.2312.11568) (I+A) | Facial regions [M] | Layers [M] | NR | G,A [D] | Local support [M] |
| [Word-as-Image](https://doi.org/10.1145/3592123) (S+T) | Letters [M] | Glyph paths | Point budget [M] | G [D] | Other letters [M] |
| [SGLIVE](https://doi.org/10.1007/978-3-031-72684-2_10) (I) | NR | Gradient layers [M] | Budget [M] | NR | NR |
| [SVGDreamer](https://doi.org/10.1109/cvpr52733.2024.00435) (T) | Objects [M] | Path sets [M] | Budget [M] | O [D] | NR |
| [T2V-NPR](https://doi.org/10.1145/3658204) (T/I/S) | Path semantics [Q] | Layers [M] | Path budget [Q] | A [D] | NR |
| [AniClipart](https://doi.org/10.1007/s11263-024-02306-1) (S+T) | Parts (manual) [M] | Layers/keypoints [M] | Motion budget [M] | A [DQ] | NR |
| [CLIPDraw++](https://openaccess.thecvf.com/content/CVPR2025W/CVEU/html/Mathur_CLIPDraw_Text-to-Sketch_Synthesis_with_Simple_Primitives_CVPRW_2025_paper.html) (T) | Geometry [M] | Primitives | Budget/dropout [M] | NR | NR |
| [Depth-aware vectorization](https://doi.org/10.1137/24m1692551) (I) | NR | Completed layers [M] | Curve fitting [M] | G,O [D] | NR |
| [LayerPeeler](https://doi.org/10.1145/3757377.3763964) (I) | Objects [M] | Completed layers [M] | NR | NR | NR |
| [NeuralSVG](https://openaccess.thecvf.com/content/ICCV2025/html/Polaczek_NeuralSVG_An_Implicit_Representation_for_Text-to-Vector_Generation_ICCV_2025_paper.html) (T) | NR | Ordered shapes [M] | Truncation [M] | NR | NR |
| [SVGDreamer++](https://doi.org/10.1109/tpami.2025.3547889) (T) | Objects/parts [M] | Path sets [M] | Pruning [M] | S,O [D] | Recomposition [D] |
| [Semantic Simplification](https://doi.org/10.1109/cvpr52734.2025.00724) (I) | Objects [MQ] | Layers [M] | Budget [M] | S [D] | NR |
| [VectorPainter](https://doi.org/10.1109/icme59968.2025.11210204) (T+I/I+I) | NR | Strokes | NR | NR | NR |
| [CraftSVG](https://doi.org/10.1109/wacv61042.2026.00252) (T) | FG/BG [M] | Separate sets [M] | Suppression [M] | NR | NR |
| [LiveSVG](https://arxiv.org/abs/2605.30174) (S+T) | Motion objects [M] | SVG groups [M] | NR | G,A [D] | NR |
| [SVG-VAE](https://doi.org/10.1109/iccv.2019.00802) (I/class) | NR | Commands | NR | NR | NR |
| [DeepSVG](https://proceedings.neurips.cc/paper/2020/hash/bcf9d6bd14a2095866ce8c950b702341-Abstract.html) (S/class) | NR | Paths | Preprocessing [M] | G,A [D] | NR |
| [Im2Vec](https://doi.org/10.1109/cvpr46437.2021.00726) (I) | NR | Depth layers [M] | Adaptive points [M] | NR | NR |
| [IconShop](https://doi.org/10.1145/3618364) (T/S) | NR | Paths | Preprocessing [M] | G,O [D] | Fixed context [M] |
| [DeepIcon](https://doi.org/10.1109/dicta63115.2024.00023) (I) | Shapes [D] | Paths/commands [M] | Visibility cap [M] | NR | NR |
| [DiagrammerGPT](https://openreview.net/forum?id=NV8yRJRET1) (T) | Objects/text [D] | SVG extension [D] | NR | G,O [D] | NR |
| [Dual-domain diffusion](https://openaccess.thecvf.com/content/CVPR2024/html/Zhao_Vector_Graphics_Generation_via_Mutually_Impulsed_Dual-domain_Diffusion_CVPR_2024_paper.html) (class) | NR | Paths | NR | NR | NR |
| [SVGFusion](https://arxiv.org/abs/2412.10437) (T) | Geom./parts [D] | Ordered shapes [M] | Normalize [M] | G,S,O [D] | NR |
| [StrokeNUWA](https://proceedings.mlr.press/v235/tang24h.html) (T) | NR | Paths | NR | NR | NR |
| [VecFusion](https://doi.org/10.1109/cvpr52733.2024.00759) (I+class) | NR | Glyph paths [M] | Point counts [Q] | G,S [D] | NR |
| [CustomSVG](https://research.adobe.com/publication/style-customization-of-text-to-vector-generation-with-image-diffusion-priors/) (T+I) | Path shapes [D] | Ordered paths [M] | NR | NR | NR |
| [Decomate](https://arxiv.org/abs/2511.06297) (S+T) | Parts [MD] | Groups [M] | NR | A [D] | NR |
| [LLM4SVG](https://doi.org/10.1109/cvpr52734.2025.01815) (T/I) | NR | Native elements | Preprocessing [M] | NR | NR |
| [LayerTracer](https://openaccess.thecvf.com/content/ICCV2025/html/Song_LayerTracer_Cognitive-Aligned_Layered_SVG_Synthesis_via_Diffusion_Transformer_ICCV_2025_paper.html) (T/I) | Semantic layers [D] | Layers [M] | Shape count [Q] | NR | NR |
| [Math-diagram pipeline](https://doi.org/10.1007/978-3-031-98459-4_24) (T) | Geom./text [D] | SVG code | NR | NR | NR |
| [OmniSVG](https://doi.org/10.52202/085713-3791) (T/I) | NR | Paths | NR | NR | NR |
| [RLRF](https://doi.org/10.52202/085713-2023) (I/T) | NR | SVG code | Code length [Q] | NR | NR |
| [SVG-LLM analysis/pipeline](https://openaccess.thecvf.com/content/WACV2025/papers/Cai_An_Investigation_on_LLMs_Visual_Understanding_Ability_using_SVG_for_WACV_2025_paper.pdf) (I/S) | Geometry [D] | SVG code | Mask budget [M] | G,S [D] | NR |
| [SVGBuilder](https://doi.org/10.1609/aaai.v39i3.32236) (T) | NR | Paths | NR | NR | NR |
| [SVGThinker](https://doi.org/10.1145/3746027.3755392) (T) | NR | Native elements | File/primitive size [Q] | NR | NR |
| [SVGen](https://doi.org/10.1145/3746027.3755011) (T) | NR | Paths | Count matching [M] | NR | NR |
| [StarVector](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) (T/I) | Geom./text [D] | Native elements | Code size [Q] | NR | NR |
| [SwiftSketch](https://doi.org/10.1145/3721238.3730612) (I) | NR | Strokes | Stroke budget [M] | NR | NR |
| [VectorWeaver](https://doi.org/10.5220/0013185100003912) (none) | NR | Paths/commands [M] | Visibility [M] | NR | NR |
| [vHector](https://openreview.net/forum?id=diYaFg8pqm) (T) | NR | Paths | NR | NR | NR |
| [AutoFigure-Edit](https://aclanthology.org/2026.acl-demo.6/) (T+I) | Text/elements [D] | SVG elements [M] | NR | G,S,O [D] | NR |
| [CTRL-S](https://doi.org/10.1007/978-3-032-37271-0_36) (I/T/S) | Step/group [M] | Groups [M] | Code length [Q] | G,S [D] | NR |
| [DuetSVG](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_DuetSVG_Unified_Multimodal_SVG_Generation_with_Internal_Visual_Guidance_CVPR_2026_paper.html) (I/T/S) | NR | Commands | NR | G,S,O [D] | NR |
| [HiVG](https://arxiv.org/abs/2604.05072) (I/T) | NR | SVG code | NR | NR | NR |
| [InternSVG](https://openreview.net/forum?id=YxqnNNs3sf) (T/I/S/V) | NR | Native elements | Code size [Q] | G,S,O [Q] | NR |
| [LVGM](https://openaccess.thecvf.com/content/WACV2026/html/Zhang_Stroke_Modeling_Enables_Vectorized_Character_Generation_with_Large_Vectorized_Glyph_WACV_2026_paper.html) (T/S) | Glyph strokes [M] | Stroke sequence [M] | NR | NR | NR |
| [Reason-SVG](https://arxiv.org/abs/2505.24499) (T) | NR | Native elements | NR | NR | NR |
| [SemLayer](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_SemLayer_Semantic-aware_Generative_Segmentation_and_Layer_Construction_for_Abstract_Icons_CVPR_2026_paper.html) (I) | Parts [M] | Completed layers [M] | NR | G,S,A [D] | NR |
| [SliDer](https://arxiv.org/abs/2511.13478) (I) | Text/images [M] | Assets [M] | Text merging [M] | G,S,O [D] | NR |
| [VAnim](https://arxiv.org/abs/2605.01517) (S+T) | NR | DOM/IDs [M] | Sparse updates [M] | G,A [D] | Fixed fields [M] |
| [VecGlypher](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_VecGlypher_Unified_Vector_Glyph_Generation_with_Language_Models_CVPR_2026_paper.html) (T/I+class) | NR | Glyph paths | NR | NR | NR |
| [Vector Calligrapher](https://aclanthology.org/2026.acl-long.511/) (T) | NR | Glyph paths | NR | NR | NR |
| [Vector Prism](https://openaccess.thecvf.com/content/CVPR2026/html/Yun_Vector_Prism_Animating_Vector_Graphics_by_Stratifying_Semantic_Structure_CVPR_2026_paper.html) (S+T) | Parts [Q] | Groups/classes [M] | NR | A [DQ] | Restructuring [M] |
| [VectorArk](https://openaccess.thecvf.com/content/CVPR2026/html/Gehlaut_VectorArk_Learning_Practical_Image_Vectorization_with_Rounded_Polygon_Representation_CVPR_2026_paper.html) (I) | Shape parts [D] | Ordered paths [M] | Line/arc fit [M] | NR | NR |
| [VectorGym / Gym RL](https://doi.org/10.48550/arxiv.2603.29852) (T/I/S) | NR | SVG code | NR | G,S,O [Q] | NR |
| [DeepVecFont](https://doi.org/10.1145/3478513.3480488) (I+S+class) | NR | Commands | Commands [Q] | G,S [D] | NR |
| [SuperSVG](https://doi.org/10.1109/cvpr52733.2024.02351) (I) | NR | Paths | Path budget [Q] | NR | NR |
| [Chat2SVG](https://doi.org/10.1109/CVPR52734.2025.02206) (T/S) | Objects [M] | Labeled paths [M] | NR | G,S,O [D] | Frozen shapes [M] |
| [Gradient meshes](https://doi.org/10.1145/1275808.1276391) (I) | N/A | N/A | N/A | N/A | N/A |
| [Hierarchical diffusion curves](https://doi.org/10.1145/2661229.2661275) (I) | N/A | N/A | N/A | N/A | N/A |
| [FIGR](https://arxiv.org/abs/1901.02199) (I) | N/A | N/A | N/A | N/A | N/A |
| [SGP-Bench / SIT](https://arxiv.org/abs/2408.08313) (program) | N/A | N/A | N/A | N/A | N/A |
| [LottieGPT](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_LottieGPT_Tokenizing_Vector_Animation_for_Autoregressive_Generation_CVPR_2026_paper.html) (T) | N/A | N/A | N/A | N/A | N/A |
| [OmniLottie](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_OmniLottie_Generating_Vector_Animations_via_Parameterized_Lottie_Tokens_CVPR_2026_paper.html) (T/I/V) | N/A | N/A | N/A | N/A | N/A |

</details>

<p align="right"><a href="#contents">↑ Contents</a></p>

## Datasets

Dataset names link to their introducing papers. Release links lead to the available data or author-provided download instructions; collection names do not imply that every subset has been released.

| Dataset | Source venue | Coverage | Data / tools |
| --- | --- | --- | --- |
| [SVG-Fonts](https://doi.org/10.1109/iccv.2019.00802) | ![ICCV 2019](assets/badges/iccv-2019.svg) | Vector glyphs and font styles | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/iccv.2019.00802) [![Data & tools](assets/badges/data-data-tools-github.svg)](https://github.com/magenta/magenta/tree/main/magenta/models/svg_vae) |
| [VectorFont](https://aclanthology.org/2026.acl-long.511/) | ![ACL 2026](assets/badges/acl-2026.svg) | Glyphs with structured linguistic descriptions | [![Paper](assets/badges/paper-read.svg)](https://aclanthology.org/2026.acl-long.511/) [![Data guide](assets/badges/data-data-guide-github.svg)](https://github.com/baudzhou/vector-calligrapher) |
| [SVG-Icons8](https://proceedings.neurips.cc/paper/2020/hash/bcf9d6bd14a2095866ce8c950b702341-Abstract.html) | ![NeurIPS 2020](assets/badges/neurips-2020.svg) | Normalized icon paths | [![Paper](assets/badges/paper-read.svg)](https://proceedings.neurips.cc/paper/2020/hash/bcf9d6bd14a2095866ce8c950b702341-Abstract.html) [![Data & tools](assets/badges/data-data-tools-github.svg)](https://github.com/alexandre01/deepsvg) |
| [FIGR-8-SVG](https://arxiv.org/abs/1901.02199) | ![arXiv 2019](assets/badges/arxiv-2019.svg) | Monochrome vector icons; SVG companion to FIGR-8 | [![Paper](assets/badges/paper-read.svg)](https://arxiv.org/abs/1901.02199) [![Data](assets/badges/data-access-github.svg)](https://github.com/marcdemers/FIGR-8-SVG) |
| [ColorSVG-100K](https://doi.org/10.1609/aaai.v39i3.32236) | ![AAAI 2025](assets/badges/aaai-2025.svg) | Colored SVG icons | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1609/aaai.v39i3.32236) [![Data](assets/badges/data-access-github.svg)](https://github.com/amcghm/ColorSVG-100K) |
| [SVGX-SFT-1M](https://doi.org/10.1109/cvpr52734.2025.01815) | ![CVPR 2025](assets/badges/cvpr-2025.svg) | Instructions for generation and understanding | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/cvpr52734.2025.01815) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/xingxm/SVGX-SFT-1M) |
| [SVG-Stack](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) | ![CVPR 2025](assets/badges/cvpr-2025.svg) | SVG code, raster renderings and captions | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/starvector/svg-stack) |
| [MMSVG-2M](https://doi.org/10.52202/085713-3791) | ![NeurIPS 2025](assets/badges/neurips-2025.svg) | Multimodal icons, illustrations and characters | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.52202/085713-3791) [![Icons](assets/badges/data-icons-huggingface.svg)](https://huggingface.co/datasets/OmniSVG/MMSVG-Icon) [![Illustrations](assets/badges/data-illustrations-huggingface.svg)](https://huggingface.co/datasets/OmniSVG/MMSVG-Illustration) |
| [SVG-1M](https://doi.org/10.1145/3746027.3755011) | ![ACM MM 2025](assets/badges/acm-mm-2025.svg) | Text–SVG pairs with design descriptions | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3746027.3755011) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/gitcat-404/SVG-1M-Json) |
| [UniSVG](https://doi.org/10.1145/3746027.3758269) | ![ACM MM 2025](assets/badges/acm-mm-2025.svg) | Unified generation and understanding | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3746027.3758269) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/lili24/UniSVG) |
| [HeisenVec](https://openreview.net/forum?id=diYaFg8pqm) | ![NeurIPS 2025](assets/badges/neurips-2025.svg) | Long and complex SVGs with captions | [![Paper](assets/badges/paper-read.svg)](https://openreview.net/forum?id=diYaFg8pqm) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/aimagelab/HeisenVec) |
| [SAgoge](https://openreview.net/forum?id=YxqnNNs3sf) | ![ICLR 2026](assets/badges/iclr-2026.svg) | Generation, understanding, editing and animation | [![Paper](assets/badges/paper-read.svg)](https://openreview.net/forum?id=YxqnNNs3sf) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/InternSVG/SAgoge) |
| [SVG-Sophia](https://doi.org/10.1007/978-3-032-37271-0_36) | ![ECCV 2026](assets/badges/eccv-2026.svg) | Reasoning, correction and refinement | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1007/978-3-032-37271-0_36) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/InternSVG/SVG-Sophia) |

<p align="right"><a href="#contents">↑ Contents</a></p>

## Benchmarks and evaluation

| Benchmark or evaluation study | Source venue | Evaluated tasks | Resources |
| --- | --- | --- | --- |
| [SVG-LLM analysis](https://openaccess.thecvf.com/content/WACV2025/papers/Cai_An_Investigation_on_LLMs_Visual_Understanding_Ability_using_SVG_for_WACV_2025_paper.pdf) | ![WACV 2025](assets/badges/wacv-2025.svg) | SVG-based image–text bridging | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/WACV2025/papers/Cai_An_Investigation_on_LLMs_Visual_Understanding_Ability_using_SVG_for_WACV_2025_paper.pdf) [![Repository](assets/badges/repository-github-github.svg)](https://github.com/mu-cai/svg-llm) |
| [VGBench](https://aclanthology.org/2024.emnlp-main.213/) | ![EMNLP 2024](assets/badges/emnlp-2024.svg) | Understanding and generation across vector formats | [![Paper](assets/badges/paper-read.svg)](https://aclanthology.org/2024.emnlp-main.213/) [![Code](assets/badges/code-github-github.svg)](https://github.com/vgbench/VGBench) |
| [SVG visual-analytics study](https://doi.org/10.1109/vis55277.2024.00033) | ![IEEE VIS 2024](assets/badges/ieee-vis-2024.svg) | Low-level visual analytic tasks | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/vis55277.2024.00033) [![Code](assets/badges/code-github-github.svg)](https://github.com/lebretou/SVG_taxonomy) |
| [SVGEditBench](https://doi.org/10.48550/arxiv.2404.13710) | ![arXiv 2024](assets/badges/arxiv-2024.svg) | Programmatic SVG editing | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.48550/arxiv.2404.13710) [![Code](assets/badges/code-github-github.svg)](https://github.com/mti-lab/SVGEditBench) |
| [SGP-Bench](https://arxiv.org/abs/2408.08313) | ![ICLR 2025](assets/badges/iclr-2025.svg) | Symbolic graphics understanding | [![Paper](assets/badges/paper-read.svg)](https://arxiv.org/abs/2408.08313) [![Code](assets/badges/code-github-github.svg)](https://github.com/sgp-bench/sgp-bench) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/sgp-bench/sgp-bench) |
| [SVGEditBench V2](https://doi.org/10.48550/arxiv.2502.19453) | ![arXiv 2025](assets/badges/arxiv-2025.svg) | Instruction-based editing | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.48550/arxiv.2502.19453) [![Code](assets/badges/code-github-github.svg)](https://github.com/mti-lab/SVGEditBenchv2) |
| [SVG-Bench](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) | ![CVPR 2025](assets/badges/cvpr-2025.svg) | Image-to-SVG and text-to-SVG evaluation | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) [![Code](assets/badges/code-github-github.svg)](https://github.com/joanrod/star-vector) [![SVG-Stack subset](assets/badges/data-svg-stack-subset-huggingface.svg)](https://huggingface.co/datasets/starvector/svg-stack) |
| [MMSVG-Bench](https://doi.org/10.52202/085713-3791) | ![NeurIPS 2025](assets/badges/neurips-2025.svg) | Text, image and character-reference generation | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.52202/085713-3791) [![Code](assets/badges/code-github-github.svg)](https://github.com/OmniSVG/OmniSVG) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/OmniSVG/MMSVGBench) |
| [SVGenius](https://doi.org/10.1145/3746027.3758287) | ![ACM MM 2025](assets/badges/acm-mm-2025.svg) | Understanding, editing and generation | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3746027.3758287) [![Code](assets/badges/code-github-github.svg)](https://github.com/ZJU-REAL/SVGenius) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/xiaoooobai/SVGenius) |
| [UniSVG benchmark](https://doi.org/10.1145/3746027.3758269) | ![ACM MM 2025](assets/badges/acm-mm-2025.svg) | Multimodal SVG generation and understanding | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/3746027.3758269) [![Code](assets/badges/code-github-github.svg)](https://github.com/Ryanlijinke/unisvg.github.io) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/lili24/UniSVG) |
| [SArena](https://openreview.net/forum?id=YxqnNNs3sf) | ![ICLR 2026](assets/badges/iclr-2026.svg) | Generation, editing, understanding and animation | [![Paper](assets/badges/paper-read.svg)](https://openreview.net/forum?id=YxqnNNs3sf) [![Code](assets/badges/code-github-github.svg)](https://github.com/hmwang2002/InternSVG) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/InternSVG/SArena) |
| [WildSVG](https://doi.org/10.48550/arxiv.2602.21416) | ![arXiv 2026](assets/badges/arxiv-2026.svg) | Prompted asset extraction from cluttered scenes | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.48550/arxiv.2602.21416)  |
| [VectorGym](https://doi.org/10.48550/arxiv.2603.29852) | ![arXiv 2026](assets/badges/arxiv-2026.svg) | Sketch-to-SVG, editing, generation and captioning | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.48550/arxiv.2603.29852) [![Project](assets/badges/project-page.svg)](https://haorandai.com/vectorgym/) [![Data](assets/badges/data-access-huggingface.svg)](https://huggingface.co/datasets/ServiceNow/VectorGym) |

### What the metrics measure

| Dimension | Examples | Main limitation |
| --- | --- | --- |
| Visual fidelity | MSE, PSNR, SSIM, LPIPS, DINOScore, FID | Similar rendering does not establish meaningful source units. |
| Text alignment and aesthetics | CLIPScore, HPS, aesthetic scores | Prompt alignment does not demonstrate localized editing. |
| Validity and cost | Render success, generation time, optimization steps, token length | Validity and efficiency are distinct from geometric or semantic correctness. |
| Source structure | Path count, point count, layers, source size, semantic unit correspondence | Compactness should be assessed alongside fidelity and grouping. |
| Editing | Instruction success, target selection, non-target source/visual preservation | Whole-image similarity alone can miss edit failures or collateral changes. |

Benchmark scores depend on input sets, renderers, preprocessing and output restrictions. Compare results within matched protocols.

<details>
<summary>Selected reported benchmark results</summary>

Source-reported results from [StarVector](https://arxiv.org/abs/2312.11556) and [InternSVG](https://arxiv.org/abs/2510.11341), under their respective SVG-Stack and SArena protocols. These are not newly reproduced experiments or a unified leaderboard.

### SVG-Stack: image-to-SVG

| Method | DINO ↑ | LPIPS ↓ | SSIM ↑ | MSE ↓ | Tokens |
| --- | --- | --- | --- | --- | --- |
| AutoTrace | 0.942 | 0.063 | 0.930 | 0.009 | 59.1k |
| Potrace | 0.898 | 0.139 | 0.856 | 0.036 | 7.5k |
| VTracer | 0.954 | 0.062 | 0.883 | 0.010 | 9.7k |
| Im2Vec | 0.692 | 0.291 | 0.765 | 0.181 | 4.3k |
| LIVE | 0.934 | 0.059 | 0.953 | 0.003 | 18.3k |
| DiffVG | 0.810 | 0.156 | 0.856 | 0.019 | 19.7k |
| StarVector-1B | 0.926 | 0.149 | 0.840 | 0.078 | 3.7k |
| StarVector-8B | 0.966 | 0.058 | 0.947 | 0.026 | 5.3k |

### SArena: *Text-to-SVG*

| Model or method | FID ↓ | FID-C ↓ | CLIP-T2I ↑ | CLIP-I2I ↑ | Tokens |
| --- | --- | --- | --- | --- | --- |
| IconShop | 32.288 | 17.919 | 20.894 | 70.922 | 1.5k |
| VectorFusion | 16.594 | 17.394 | 22.992 | 70.308 | 33k |
| SVGDreamer | 26.612 | 33.312 | 20.329 | 69.975 | 132k |
| LLM4SVG 7B | 21.939 | 8.611 | 19.458 | 70.726 | 705 |
| OmniSVG 3B | 28.292 | 11.318 | 21.679 | 74.831 | 1.7k |
| InternSVG 8B | 8.715 | 1.876 | 23.916 | 80.911 | 1.0k |

### SArena: *Image-to-SVG*

| Model or method | DINO ↑ | SSIM ↑ | LPIPS ↓ | PSNR ↑ | Tokens |
| --- | --- | --- | --- | --- | --- |
| DiffVG | 0.869 | 0.927 | 0.097 | 23.614 | 17k |
| LIVE | 0.973 | 0.986 | 0.024 | 35.419 | 18k |
| VTracer | 0.966 | 0.875 | 0.054 | 21.748 | 4.4k |
| StarVector 8B | 0.871 | 0.623 | 0.206 | 13.595 | 951 |
| LLM4SVG 7B | 0.748 | 0.472 | 0.409 | 5.375 | 485 |
| OmniSVG 3B | 0.894 | 0.756 | 0.186 | 12.669 | 2.4k |
| InternSVG 8B | 0.949 | 0.811 | 0.127 | 18.226 | 1.3k |

</details>

<p align="right"><a href="#contents">↑ Contents</a></p>

## Applications

| Application | Source-level requirements | Examples |
| --- | --- | --- |
| Fonts and typography | Consistent glyph contours, stroke structure, style and legibility | [DeepVecFont](https://doi.org/10.1145/3478513.3480488), [VecFusion](https://doi.org/10.1109/cvpr52733.2024.00759), [Word-as-Image](https://doi.org/10.1145/3592123), [LVGM](https://openaccess.thecvf.com/content/WACV2026/html/Zhang_Stroke_Modeling_Enables_Vectorized_Character_Generation_with_Large_Vectorized_Glyph_WACV_2026_paper.html), [VecGlypher](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_VecGlypher_Unified_Vector_Glyph_Generation_with_Language_Models_CVPR_2026_paper.html), [Vector Calligrapher](https://aclanthology.org/2026.acl-long.511/) |
| Icons and illustrations | Separable objects, layers, compact geometry and reusable components | [IconShop](https://doi.org/10.1145/3618364), [SVGDreamer](https://doi.org/10.1109/cvpr52733.2024.00435), [OmniSVG](https://doi.org/10.52202/085713-3791), [LayerTracer](https://openaccess.thecvf.com/content/ICCV2025/html/Song_LayerTracer_Cognitive-Aligned_Layered_SVG_Synthesis_via_Diffusion_Transformer_ICCV_2025_paper.html), [SemLayer](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_SemLayer_Semantic-aware_Generative_Segmentation_and_Layer_Construction_for_Abstract_Icons_CVPR_2026_paper.html), [VectorArk](https://openaccess.thecvf.com/content/CVPR2026/html/Gehlaut_VectorArk_Learning_Practical_Image_Vectorization_with_Rounded_Polygon_Representation_CVPR_2026_paper.html) |
| Sketching and abstraction | Controllable strokes and detail while retaining recognizable content | [CLIPDraw](https://doi.org/10.52202/068431-0376), [CLIPasso](https://doi.org/10.1145/3528223.3530068), [CLIPascene](https://doi.org/10.1109/iccv51070.2023.00383), [DiffSketcher](https://doi.org/10.52202/075280-0698), [SwiftSketch](https://doi.org/10.1145/3721238.3730612) |
| Scientific diagrams | Explicit entities, relations, labels and editable layouts | [DiagrammerGPT](https://openreview.net/forum?id=NV8yRJRET1), [Math-diagram pipeline](https://doi.org/10.1007/978-3-031-98459-4_24), [AutoFigure-Edit](https://aclanthology.org/2026.acl-demo.6/) |
| Documents | Text/layout reconstruction with independently addressable elements | [SliDer](https://arxiv.org/abs/2511.13478) |
| SVG animation | Persistent source identity, separable components and localized temporal updates | [AniClipart](https://doi.org/10.1007/s11263-024-02306-1), [VectorTalker](https://doi.org/10.48550/arxiv.2312.11568), [Decomate](https://arxiv.org/abs/2511.06297), [Vector Prism](https://openaccess.thecvf.com/content/CVPR2026/html/Yun_Vector_Prism_Animating_Vector_Graphics_by_Stratifying_Semantic_Structure_CVPR_2026_paper.html), [VAnim](https://arxiv.org/abs/2605.01517), [LiveSVG](https://arxiv.org/abs/2605.30174) |
| Related vector animation | Layered geometry, transforms and keyframes in the Lottie format | [LottieGPT](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_LottieGPT_Tokenizing_Vector_Animation_for_Autoregressive_Generation_CVPR_2026_paper.html), [OmniLottie](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_OmniLottie_Generating_Vector_Animations_via_Parameterized_Lottie_Tokens_CVPR_2026_paper.html) |

<p align="right"><a href="#contents">↑ Contents</a></p>

## Related representations and surveys

Gradient meshes and diffusion curves provide context for smooth vectorization. FIGR contributes a useful icon corpus but its generator outputs raster images. Lottie models generate a related vector-animation format. They are identified as context, rather than scored as native SVG-output methods.

| Paper | Venue | Focus | Resources |
| --- | --- | --- | --- |
| [Image vectorization using optimized gradient meshes](https://doi.org/10.1145/1275808.1276391) | ![ACM TOG 2007](assets/badges/acm-tog-2007.svg) | Gradient-mesh fitting for smooth image vectorization (non-SVG context). | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/1275808.1276391) |
| [Hierarchical diffusion curves for accurate automatic image vectorization](https://doi.org/10.1145/2661229.2661275) | ![ACM TOG 2014](assets/badges/acm-tog-2014.svg) | Hierarchical diffusion curves for smooth vectorization (non-SVG context). | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1145/2661229.2661275) |
| [FIGR: Few-Shot Image Generation with Reptile](https://arxiv.org/abs/1901.02199) | ![arXiv 2019](assets/badges/arxiv-2019.svg) | Few-shot raster image generation; introduces the FIGR icon corpus. | [![Paper](assets/badges/paper-read.svg)](https://arxiv.org/abs/1901.02199) [![Code](assets/badges/code-github-github.svg)](https://github.com/LuEE-C/FIGR) |
| [A Survey of Smooth Vector Graphics: Recent Advances in Representation, Creation, Rasterization, and Image Vectorization](https://doi.org/10.1109/tvcg.2022.3220575) | ![IEEE TVCG 2024](assets/badges/ieee-tvcg-2024.svg) | Survey of smooth vector representations, rendering and vectorization. | [![Paper](assets/badges/paper-read.svg)](https://doi.org/10.1109/tvcg.2022.3220575) |
| [Leveraging Large Language Models For Scalable Vector Graphics Processing: A Review](http://arxiv.org/abs/2503.04983v2) | ![arXiv 2025](assets/badges/arxiv-2025.svg) | Review of LLM-based SVG generation, editing and understanding. | [![Paper](assets/badges/paper-read.svg)](http://arxiv.org/abs/2503.04983v2) |
| [Can Large Language Models Understand Symbolic Graphics Programs?](https://arxiv.org/abs/2408.08313) | ![ICLR 2025](assets/badges/iclr-2025.svg) | Symbolic graphics understanding benchmark and SIT instruction tuning. | [![Paper](assets/badges/paper-read.svg)](https://arxiv.org/abs/2408.08313) [![Code](assets/badges/code-github-github.svg)](https://github.com/sgp-bench/sgp-bench) |
| [LottieGPT: Tokenizing Vector Animation for Autoregressive Generation](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_LottieGPT_Tokenizing_Vector_Animation_for_Autoregressive_Generation_CVPR_2026_paper.html) | ![CVPR 2026](assets/badges/cvpr-2026.svg) | Autoregressive generation of tokenized Lottie animations (related format). | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_LottieGPT_Tokenizing_Vector_Animation_for_Autoregressive_Generation_CVPR_2026_paper.html) [![Repository](assets/badges/repository-github-github.svg)](https://github.com/yisuanwang/LottieGPT) |
| [OmniLottie: Generating Vector Animations via Parameterized Lottie Tokens](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_OmniLottie_Generating_Vector_Animations_via_Parameterized_Lottie_Tokens_CVPR_2026_paper.html) | ![CVPR 2026](assets/badges/cvpr-2026.svg) | Multimodal generation of parameterized Lottie animations (related format). | [![Paper](assets/badges/paper-read.svg)](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_OmniLottie_Generating_Vector_Animations_via_Parameterized_Lottie_Tokens_CVPR_2026_paper.html) [![Code](assets/badges/code-github-github.svg)](https://github.com/OpenVGLab/OmniLottie) |

<p align="right"><a href="#contents">↑ Contents</a></p>

## Open questions

- **Structure-aware data:** clean SVGs paired with object/layer hierarchies, component correspondences, editing instructions and human editing traces.
- **Localized editing evaluation:** measure target success and non-target preservation alongside validity and visual fidelity.
- **Long, complex graphics:** maintain global layout and local geometry across nested groups, gradients, masks, transforms and reusable components.
- **Geometry and tool use:** combine coordinate-aware objectives and constrained decoding with parsers, renderers, validators and editable intermediate representations.


<p align="right"><a href="#contents">↑ Contents</a></p>

## Survey scope and paper inventory

This inventory contains **83 distinct SVG-related and contextual works**: 68 method papers, two systems, two datasets, seven benchmarks, two surveys and two capability analyses. Each work has one primary type; secondary contributions and taxonomy facets can overlap. The README therefore lists some works in more than one place.

**Search and inclusion.** We searched Google Scholar and arXiv for work available up to July 26, 2026, combining “SVG/vector graphics” with generation, synthesis, vectorization, editing, understanding and benchmark/evaluation, and traced references and citations. We include directly relevant methods, systems, data, evaluation and surveys; related vector representations are marked as context. General raster-image or 3D work without a direct SVG connection is outside this collection. Preprint and published versions count once, with verified published metadata preferred. The 83 is the retained collection size, not a search-hit count; original query-level retrieval and screening totals were not recorded.

**Comparison coverage.** The 74 comparison entries comprise 70 primary method/system works and four secondary method contributions (SVG-LLM, vHector, SIT and Gym RL). Six entries use N/A for SVG-specific output properties: gradient meshes, diffusion curves, raster FIGR, SIT understanding and two Lottie models. NR marks missing evidence, not proven absence of a capability.

**Main-table selection.** Table 1 in the paper combines 15 direction-representative SVG-output works (one from each of 15 technical directions) with four additional works (SVGDreamer++, InternSVG, SemLayer, and VAnim) illustrating semantic decomposition, evaluated editing, and persistent identities. Within each direction, full archival conference/journal papers precede archival workshop/demo/short papers, then preprints or unverified publication records. Identity-verified OpenAlex citations per year break ties, followed by citation count, earlier indexed date and key. If any candidate lacks a verified count/date, that entire direction uses publication status, earlier indexed date (year fallback), then key. Citation age is floored at one year. These are visibility proxies, not quality scores; capability cells do not determine selection.

<details>
<summary>The 15 coverage directions and selected examples</summary>

| Direction | Selected example |
| --- | --- |
| Raster fitting / differentiable vector rendering | [CLIPasso](https://doi.org/10.1145/3528223.3530068) |
| Layered geometric vectorization | [Photo2ClipArt](https://doi.org/10.1145/3130800.3130888) |
| Semantic object/part decomposition and construction | [CLIPascene](https://doi.org/10.1109/iccv51070.2023.00383) |
| Text-driven stroke/sketch optimization | [CLIPDraw](https://doi.org/10.52202/068431-0376) |
| Text-driven filled-path optimization | [VectorFusion](https://doi.org/10.1109/cvpr52729.2023.00190) |
| Reference-style vector generation | [StyleCLIPDraw](https://www.ijcai.org/proceedings/2022/688) |
| Font and glyph generation | [Word-as-Image](https://doi.org/10.1145/3592123) |
| VAE / latent reconstruction of general graphics | [Im2Vec](https://doi.org/10.1109/cvpr46437.2021.00726) |
| Vector-native diffusion generation | [SwiftSketch](https://doi.org/10.1145/3721238.3730612) |
| Autoregressive path-command generation | [IconShop](https://doi.org/10.1145/3618364) |
| Compressed or component-token generation | [SVGBuilder](https://doi.org/10.1609/aaai.v39i3.32236) |
| Native SVG-code generation and document reconstruction | [StarVector](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) |
| Reasoning / reinforcement-learning post-training | [SVGen](https://doi.org/10.1145/3746027.3755011) |
| Instruction-based editing of existing SVG content | [Chat2SVG](https://doi.org/10.1109/CVPR52734.2025.02206) |
| Vector animation | [AniClipart](https://doi.org/10.1007/s11263-024-02306-1) |

</details>

### Paper inventory

O = optimization facets; G = generative-model facets. An application/context assignment is used when a work is discussed outside the core method taxonomy.

| ID | Paper | Primary / secondary types | Taxonomy mapping |
| --- | --- | --- | --- |
| 01 | [Image vectorization using optimized gradient meshes](https://doi.org/10.1145/1275808.1276391) | Method | O: initialization; O: granularity; O: objectives |
| 02 | [Hierarchical diffusion curves for accurate automatic image vectorization](https://doi.org/10.1145/2661229.2661275) | Method | O: initialization; O: granularity |
| 03 | [Effective Clipart Image Vectorization through Direct Optimization of Bezigons](https://doi.org/10.1109/tvcg.2015.2440273) | Method | O: initialization; O: granularity; O: objectives |
| 04 | [Photo2ClipArt: Image Abstraction and Vectorization Using Layered Linear Gradients](https://doi.org/10.1145/3130800.3130888) | Method | O: initialization; O: granularity; O: objectives |
| 05 | [A Learned Representation for Scalable Vector Graphics](https://doi.org/10.1109/iccv.2019.00802) | Method / Dataset | G: backbone; G: representation/tokenization |
| 06 | [FIGR: Few-Shot Image Generation with Reptile](https://arxiv.org/abs/1901.02199) | Method / Dataset | Context; Raster image |
| 07 | [DeepSVG: A Hierarchical Generative Network for Vector Graphics Animation](https://proceedings.neurips.cc/paper/2020/hash/bcf9d6bd14a2095866ce8c950b702341-Abstract.html) | Method / Dataset | G: backbone; G: representation/tokenization |
| 08 | [Differentiable vector graphics rasterization for editing and learning](https://doi.org/10.1145/3414685.3417871) | Method | O: representation |
| 09 | [DeepVecFont: Synthesizing High-quality Vector Fonts via Dual-modality Learning](https://doi.org/10.1145/3478513.3480488) | Method | G: backbone; G: representation/tokenization |
| 10 | [Im2Vec: Synthesizing Vector Graphics without Vector Supervision](https://doi.org/10.1109/cvpr46437.2021.00726) | Method | G: backbone; G: representation/tokenization |
| 11 | [CLIPasso: Semantically-Aware Object Sketching](https://doi.org/10.1145/3528223.3530068) | Method | O: initialization; O: objectives; O: representation |
| 12 | [CLIPDraw: Exploring Text-To-Drawing Synthesis Through Language-Image Encoders](https://doi.org/10.52202/068431-0376) | Method | O: granularity; O: objectives; O: representation |
| 13 | [StyleCLIPDraw: Coupling Content and Style in Text-to-Drawing Translation](https://www.ijcai.org/proceedings/2022/688) | Method / Dataset | O: objectives |
| 14 | [Towards Layer-wise Image Vectorization](https://doi.org/10.1109/cvpr52688.2022.01583) | Method | O: initialization; O: granularity; O: objectives; O: representation |
| 15 | [CLIPascene: Scene Sketching with Different Types and Levels of Abstraction](https://doi.org/10.1109/iccv51070.2023.00383) | Method | O: initialization; O: objectives; O: representation |
| 16 | [CLIPDraw++: Text-to-Sketch Synthesis with Simple Primitives](https://openaccess.thecvf.com/content/CVPR2025W/CVEU/html/Mathur_CLIPDraw_Text-to-Sketch_Synthesis_with_Simple_Primitives_CVPRW_2025_paper.html) | Method | Optimization; SVG |
| 17 | [DiagrammerGPT: Generating Open-Domain, Open-Platform Diagrams via LLM Planning](https://openreview.net/forum?id=NV8yRJRET1) | Method / Dataset, Benchmark | Generative; Raster diagrams; SVG platform extension |
| 18 | [DiffSketcher: Text Guided Vector Sketch Synthesis through Latent Diffusion Models](https://doi.org/10.52202/075280-0698) | Method | O: initialization; O: objectives |
| 19 | [IconShop: Text-Guided Vector Icon Synthesis with Autoregressive Transformers](https://doi.org/10.1145/3618364) | Method | G: backbone; G: representation/tokenization |
| 20 | [An Investigation on LLMs' Visual Understanding Ability Using SVG for Image-Text Bridging](https://openaccess.thecvf.com/content/WACV2025/papers/Cai_An_Investigation_on_LLMs_Visual_Understanding_Ability_using_SVG_for_WACV_2025_paper.pdf) | Analysis / Method | Generative; SVG / task answers |
| 21 | [VectorFusion: Text-to-SVG by Abstracting Pixel-Based Diffusion Models](https://doi.org/10.1109/cvpr52729.2023.00190) | Method | O: granularity; O: objectives; O: representation |
| 22 | [VectorTalker: SVG Talking Face Generation with Progressive Vectorisation](https://doi.org/10.48550/arxiv.2312.11568) | Method | O: initialization; O: granularity; O: objectives; O: representation |
| 23 | [Word-As-Image for Semantic Typography](https://doi.org/10.1145/3592123) | Method | O: granularity; O: objectives |
| 24 | [A Survey of Smooth Vector Graphics: Recent Advances in Representation, Creation, Rasterization, and Image Vectorization](https://doi.org/10.1109/tvcg.2022.3220575) | Survey | Survey; Literature synthesis |
| 25 | [CraftSVG: Multi-Object Text-to-SVG Synthesis via Layout Guided Diffusion](https://doi.org/10.1109/wacv61042.2026.00252) | Method | O: initialization; O: granularity; O: objectives |
| 26 | [DeepIcon: A Hierarchical Network for Layer-Wise Icon Vectorization](https://doi.org/10.1109/dicta63115.2024.00023) | Method | G: representation/tokenization |
| 27 | [Exploring the Capability of LLMs in Performing Low-Level Visual Analytic Tasks on SVG Data Visualizations](https://doi.org/10.1109/vis55277.2024.00033) | Analysis | Analysis; Evaluation / data / analysis |
| 28 | [Segmentation-Guided Layer-Wise Image Vectorization with Gradient Fills](https://doi.org/10.1007/978-3-031-72684-2_10) | Method | O: initialization; O: granularity; O: objectives; O: representation |
| 29 | [StrokeNUWA: Tokenizing Strokes for Vector Graphic Synthesis](https://proceedings.mlr.press/v235/tang24h.html) | Method | G: backbone; G: representation/tokenization |
| 30 | [SuperSVG: Superpixel-Based Scalable Vector Graphics Synthesis](https://doi.org/10.1109/cvpr52733.2024.02351) | Method | O: granularity |
| 31 | [SVGDreamer: Text Guided SVG Generation with Diffusion Model](https://doi.org/10.1109/cvpr52733.2024.00435) | Method | O: initialization; O: granularity; O: objectives; O: representation |
| 32 | [SVGEditBench: A Benchmark Dataset for Quantitative Assessment of LLM's SVG Editing Capabilities](https://doi.org/10.48550/arxiv.2404.13710) | Benchmark / Dataset | Benchmark; Evaluation / data / analysis |
| 33 | [SVGFusion: A VAE-Diffusion Transformer for Vector Graphic Generation](https://arxiv.org/abs/2412.10437) | Method / Dataset | G: backbone |
| 34 | [Text-to-Vector Generation with Neural Path Representation](https://doi.org/10.1145/3658204) | Method | O: granularity; O: objectives; O: representation |
| 35 | [VecFusion: Vector Font Generation with Diffusion](https://doi.org/10.1109/cvpr52733.2024.00759) | Method | G: backbone |
| 36 | [Vector Graphics Generation via Mutually Impulsed Dual-domain Diffusion](https://openaccess.thecvf.com/content/CVPR2024/html/Zhao_Vector_Graphics_Generation_via_Mutually_Impulsed_Dual-domain_Diffusion_CVPR_2024_paper.html) | Method | G: backbone |
| 37 | [VGBench: Evaluating Large Language Models on Vector Graphics Understanding and Generation](https://aclanthology.org/2024.emnlp-main.213/) | Benchmark / Dataset | Benchmark; Evaluation / data / analysis |
| 38 | [AniClipart: Clipart Animation with Text-to-Video Priors](https://doi.org/10.1007/s11263-024-02306-1) | Method | Optimization; SVG |
| 39 | [Can Large Language Models Understand Symbolic Graphics Programs?](https://arxiv.org/abs/2408.08313) | Benchmark / Dataset, Method | Context; Text answers to symbolic-graphics questions |
| 40 | [Chat2SVG: Vector Graphics Generation with Large Language Models and Image Diffusion Models](https://doi.org/10.1109/CVPR52734.2025.02206) | Method | O: initialization; O: representation |
| 41 | [Decomate: Leveraging Generative Models for Co-Creative SVG Animation](https://arxiv.org/abs/2511.06297) | System / Method | Generative; SVG |
| 42 | [Empowering LLMs to Understand and Generate Complex Vector Graphics](https://doi.org/10.1109/cvpr52734.2025.01815) | Method / Dataset | G: backbone; G: representation/tokenization |
| 43 | [From Text to Visuals: Using LLMs to Generate Math Diagrams with Vector Graphics](https://doi.org/10.1007/978-3-031-98459-4_24) | Method / Benchmark | Generative; SVG |
| 44 | [Image Vectorization with Depth: Convexified Shape Layers with Depth Ordering](https://doi.org/10.1137/24m1692551) | Method | O: granularity; O: objectives |
| 45 | [Layered Image Vectorization via Semantic Simplification](https://doi.org/10.1109/cvpr52734.2025.00724) | Method | O: initialization; O: granularity; O: objectives |
| 46 | [LayerPeeler: Autoregressive Peeling for Layer-wise Image Vectorization](https://doi.org/10.1145/3757377.3763964) | Method | O: granularity; O: representation |
| 47 | [LayerTracer: Cognitive-Aligned Layered SVG Synthesis via Diffusion Transformer](https://openaccess.thecvf.com/content/ICCV2025/html/Song_LayerTracer_Cognitive-Aligned_Layered_SVG_Synthesis_via_Diffusion_Transformer_ICCV_2025_paper.html) | Method / Dataset | G: backbone; O: objectives |
| 48 | [Leveraging Large Language Models For Scalable Vector Graphics Processing: A Review](http://arxiv.org/abs/2503.04983v2) | Survey / Analysis | Survey; Literature synthesis |
| 49 | [NeuralSVG: An Implicit Representation for Text-to-Vector Generation](https://openaccess.thecvf.com/content/ICCV2025/html/Polaczek_NeuralSVG_An_Implicit_Representation_for_Text-to-Vector_Generation_ICCV_2025_paper.html) | Method | O: granularity; O: objectives; O: representation |
| 50 | [OmniSVG: A Unified Scalable Vector Graphics Generation Model](https://doi.org/10.52202/085713-3791) | Method / Dataset, Benchmark | G: backbone; G: representation/tokenization |
| 51 | [Rendering-Aware Reinforcement Learning for Vector Graphics Generation](https://doi.org/10.52202/085713-2023) | Method | G: training |
| 52 | [StarVector: Generating Scalable Vector Graphics Code from Images and Text](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) | Method / Dataset, Benchmark | G: backbone |
| 53 | [Style Customization of Text-to-Vector Generation with Image Diffusion Priors](https://research.adobe.com/publication/style-customization-of-text-to-vector-generation-with-image-diffusion-priors/) | Method | G: backbone |
| 54 | [SVGBuilder: Component-Based Colored SVG Generation with Text-Guided Autoregressive Transformers](https://doi.org/10.1609/aaai.v39i3.32236) | Method / Dataset | G: backbone; G: representation/tokenization |
| 55 | [SVGDreamer++: Advancing Editability and Diversity in Text-Guided SVG Generation](https://doi.org/10.1109/tpami.2025.3547889) | Method | O: initialization; O: granularity; O: objectives; O: representation |
| 56 | [SVGEditBench V2: A Benchmark for Instruction-based SVG Editing](https://doi.org/10.48550/arxiv.2502.19453) | Benchmark / Dataset | Benchmark; Evaluation / data / analysis |
| 57 | [SVGen: Interpretable Vector Graphics Generation with Large Language Models](https://doi.org/10.1145/3746027.3755011) | Method / Dataset | G: training |
| 58 | [SVGenius: Benchmarking LLMs in SVG Understanding, Editing and Generation](https://doi.org/10.1145/3746027.3758287) | Benchmark / Dataset | Benchmark; Evaluation / data / analysis |
| 59 | [SVGThinker: Instruction-Aligned and Reasoning-Driven Text-to-SVG Generation](https://doi.org/10.1145/3746027.3755392) | Method / Dataset | G: training |
| 60 | [SwiftSketch: A Diffusion Model for Image-to-Vector Sketch Generation](https://doi.org/10.1145/3721238.3730612) | Method / Dataset | G: backbone |
| 61 | [UniSVG: A Unified Dataset for Vector Graphic Understanding and Generation with Multimodal Large Language Models](https://doi.org/10.1145/3746027.3758269) | Dataset / Benchmark | Dataset; Evaluation / data / analysis |
| 62 | [VectorPainter: Advanced Stylized Vector Graphics Synthesis Using Stroke-Style Priors](https://doi.org/10.1109/icme59968.2025.11210204) | Method | O: initialization; O: objectives |
| 63 | [VectorWeaver: Transformers-Based Diffusion Model for Vector Graphics Generation](https://doi.org/10.5220/0013185100003912) | Method | G: backbone |
| 64 | [vHector and HeisenVec: Scalable Vector Graphics Generation Through Large Language Models](https://openreview.net/forum?id=diYaFg8pqm) | Dataset / Benchmark, Method | G: representation/tokenization; G: training |
| 65 | [AutoFigure-Edit: Generating Editable Scientific Illustrations via Reference-Guided Styling](https://aclanthology.org/2026.acl-demo.6/) | System / Method | Generative; SVG |
| 66 | [DuetSVG: Unified Multimodal SVG Generation with Internal Visual Guidance](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_DuetSVG_Unified_Multimodal_SVG_Generation_with_Internal_Visual_Guidance_CVPR_2026_paper.html) | Method | G: backbone |
| 67 | [Hierarchical SVG Tokenization: Learning Compact Visual Programs for Scalable Vector Graphics Modeling](https://arxiv.org/abs/2604.05072) | Method | G: representation/tokenization; G: training |
| 68 | [InternSVG: Towards Unified SVG Tasks with Multimodal Large Language Models](https://openreview.net/forum?id=YxqnNNs3sf) | Method / Dataset, Benchmark | G: backbone; G: representation/tokenization; G: training |
| 69 | [LiveSVG: Zero-Shot SVG Animation via Video Generation](https://arxiv.org/abs/2605.30174) | Method / Dataset, Benchmark | O: granularity; O: representation |
| 70 | [LottieGPT: Tokenizing Vector Animation for Autoregressive Generation](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_LottieGPT_Tokenizing_Vector_Animation_for_Autoregressive_Generation_CVPR_2026_paper.html) | Method / Dataset, Benchmark | Context; Lottie JSON |
| 71 | [OmniLottie: Generating Vector Animations via Parameterized Lottie Tokens](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_OmniLottie_Generating_Vector_Animations_via_Parameterized_Lottie_Tokens_CVPR_2026_paper.html) | Method / Dataset, Benchmark | Context; Lottie JSON |
| 72 | [Reason-SVG: Enhancing Structured Reasoning for Vector Graphics Generation with Reinforcement Learning](https://arxiv.org/abs/2505.24499) | Method / Dataset | G: training |
| 73 | [Reliable Reasoning in SVG-LLMs via Multi-Task Multi-Reward Reinforcement Learning](https://doi.org/10.1007/978-3-032-37271-0_36) | Method / Dataset, Benchmark | Generative; SVG |
| 74 | [Semantic Document Derendering: SVG Reconstruction via Vision-Language Modeling](https://arxiv.org/abs/2511.13478) | Method / Dataset | Generative; SVG (with raster image assets) |
| 75 | [SemLayer: Semantic-aware Generative Segmentation and Layer Construction for Abstract Icons](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_SemLayer_Semantic-aware_Generative_Segmentation_and_Layer_Construction_for_Abstract_Icons_CVPR_2026_paper.html) | Method / Dataset, Benchmark | O: objectives |
| 76 | [Stroke Modeling Enables Vectorized Character Generation with Large Vectorized Glyph Model](https://openaccess.thecvf.com/content/WACV2026/html/Zhang_Stroke_Modeling_Enables_Vectorized_Character_Generation_with_Large_Vectorized_Glyph_WACV_2026_paper.html) | Method / Dataset | G: backbone |
| 77 | [VAnim: Rendering-Aware Sparse State Modeling for Structure-Preserving Vector Animation](https://arxiv.org/abs/2605.01517) | Method / Dataset, Benchmark | G: backbone; G: representation/tokenization; G: training |
| 78 | [VecGlypher: Unified Vector Glyph Generation with Language Models](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_VecGlypher_Unified_Vector_Glyph_Generation_with_Language_Models_CVPR_2026_paper.html) | Method | G: backbone |
| 79 | [Vector Calligrapher: Generating Scalable Vector Graphics via Structured Linguistic Supervision](https://aclanthology.org/2026.acl-long.511/) | Method / Dataset | G: backbone |
| 80 | [Vector Prism: Animating Vector Graphics by Stratifying Semantic Structure](https://openaccess.thecvf.com/content/CVPR2026/html/Yun_Vector_Prism_Animating_Vector_Graphics_by_Stratifying_Semantic_Structure_CVPR_2026_paper.html) | Method | Generative; SVG |
| 81 | [VectorArk: Learning Practical Image Vectorization with Rounded Polygon Representation](https://openaccess.thecvf.com/content/CVPR2026/html/Gehlaut_VectorArk_Learning_Practical_Image_Vectorization_with_Rounded_Polygon_Representation_CVPR_2026_paper.html) | Method | Generative; SVG |
| 82 | [VectorGym: A Multitask Benchmark for SVG Code Generation, Sketching, and Editing](https://doi.org/10.48550/arxiv.2603.29852) | Benchmark / Dataset, Method | Generative; SVG |
| 83 | [WildSVG: Towards Reliable SVG Generation Under Real-World Conditions](https://doi.org/10.48550/arxiv.2602.21416) | Benchmark / Dataset | Benchmark; Evaluation / data / analysis |

The [data directory](data/) contains the per-paper coding and publication sources, per-cell evidence and locators, complete candidate rankings, citation snapshot and bibliography. Paper, code and dataset links appear in the sections above.

We will continue to track developments in SVG generation and maintain this collection.

<p align="right"><a href="#contents">↑ Contents</a></p>
