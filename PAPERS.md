# Survey scope and paper inventory

This inventory contains **83 distinct SVG-related and contextual works**: 68 method papers, two systems, two datasets, seven benchmarks, two surveys and two capability analyses. Each work has one primary type; secondary contributions and taxonomy facets can overlap. The README therefore lists some works in more than one place.

**Search and inclusion.** We searched Google Scholar and arXiv for work available up to July 26, 2026, combining “SVG/vector graphics” with generation, synthesis, vectorization, editing, understanding and benchmark/evaluation, and traced references and citations. We include directly relevant methods, systems, data, evaluation and surveys; related vector representations are marked as context. General raster-image or 3D work without a direct SVG connection is outside this collection. Preprint and published versions count once, with verified published metadata preferred. The 83 is the retained collection size, not a search-hit count; original query-level retrieval and screening totals were not recorded.

**Comparison coverage.** The 74 comparison entries comprise 70 primary method/system works and four secondary method contributions (SVG-LLM, vHector, SIT and Gym RL). Six entries use N/A for SVG-specific output properties: gradient meshes, diffusion curves, raster FIGR, SIT understanding and two Lottie models. NR marks missing evidence, not proven absence of a capability.

**Main-table selection.** One SVG-output work is chosen from each of 15 technical directions. Within a direction, full archival conference/journal papers precede archival workshop/demo/short papers, then preprints or unverified publication records. Identity-verified OpenAlex citations per year break ties, followed by citation count, earlier indexed date and key. If any candidate lacks a verified count/date, that entire direction uses publication status, earlier indexed date (year fallback), then key. Citation age is floored at one year. These are visibility proxies, not quality scores; capability cells do not determine selection.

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

## Paper inventory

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
| 17 | [DiagrammerGPT: Generating Open-Domain, Open-Platform Diagrams via LLM Planning](https://openreview.net/forum?id=NV8yRJRET1) | Method / Dataset, Benchmark | Hybrid; Raster diagrams; SVG platform extension |
| 18 | [DiffSketcher: Text Guided Vector Sketch Synthesis through Latent Diffusion Models](https://doi.org/10.52202/075280-0698) | Method | O: initialization; O: objectives |
| 19 | [IconShop: Text-Guided Vector Icon Synthesis with Autoregressive Transformers](https://doi.org/10.1145/3618364) | Method | G: backbone; G: representation/tokenization |
| 20 | [An Investigation on LLMs' Visual Understanding Ability Using SVG for Image-Text Bridging](https://openaccess.thecvf.com/content/WACV2025/papers/Cai_An_Investigation_on_LLMs_Visual_Understanding_Ability_using_SVG_for_WACV_2025_paper.pdf) | Analysis / Method | Hybrid; SVG / task answers |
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
| 65 | [AutoFigure-Edit: Generating Editable Scientific Illustrations via Reference-Guided Styling](https://aclanthology.org/2026.acl-demo.6/) | System / Method | Hybrid; SVG |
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

The [data directory](data/) contains the per-paper coding and publication sources, per-cell evidence and locators, complete candidate rankings, citation snapshot and bibliography. Paper, code and dataset links are displayed directly in the [README](README.md).

We will continue to track developments in SVG generation and maintain this collection.
