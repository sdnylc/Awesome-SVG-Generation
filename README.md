# Awesome SVG Generation

![](https://awesome.re/badge.svg) ![](https://img.shields.io/badge/PRs-Welcome-blue) ![](https://img.shields.io/badge/Survey-SVG%20Generation-green) ![](https://img.shields.io/badge/Topic-Visual%20Program%20Synthesis-purple)

This repository accompanies our survey:

> **From Image Vectorization to Visual Program Synthesis: A Comprehensive Survey on SVG Generation**  
> Chen Liu, Yixin Su, Rui Zhang  
> Huazhong University of Science and Technology

Scalable Vector Graphics (SVG) generation is not merely image generation in another format. An SVG output should be visually faithful, semantically aligned, syntactically valid, geometrically coherent, compact, and editable. Following the survey, this repository organizes SVG generation research by how the final SVG is obtained:

- **Optimization-based methods** optimize vector parameters for each instance through rendering, reconstruction, CLIP, diffusion priors, rewards, or structural constraints.
- **Generative model-based methods** train forward models that directly generate SVG commands, path tokens, latent variables, or SVG code.
- **Hybrid methods** combine learned planning, SVG code generation, image diffusion, optimization, repair, or external vectorization.

![Taxonomy placeholder](assets/taxonomy-placeholder.png)

> Placeholder: replace `assets/taxonomy-placeholder.png` with the survey taxonomy figure.

### News

- 2026-05: Initial version of **Awesome-SVG-Generation**.
- TODO: Add arXiv / proceedings links for the survey when available.

### Contributing

This repository is under active development. If you find a missing paper, incorrect venue, broken link, missing DOI, or better project/code link, please submit a pull request or open an issue.

For incomplete metadata, `TODO` marks information that should be verified or filled later. Venue information is taken from the local survey bibliography, paper summaries, and publication metadata available in the manuscript workspace.

---

## Quick Index

- [Optimization-Based Methods](#optimization-based-methods)
  - [Classical and Smooth Vectorization](#classical-and-smooth-vectorization)
  - [Differentiable Rendering and Layer-Wise Vectorization](#differentiable-rendering-and-layer-wise-vectorization)
  - [Text-Guided Optimization](#text-guided-optimization)
  - [Latent, Implicit, and Efficient Optimization](#latent-implicit-and-efficient-optimization)
- [Generative Model-Based Methods](#generative-model-based-methods)
  - [Early SVG-Native and Glyph Models](#early-svg-native-and-glyph-models)
  - [Autoregressive and Tokenized SVG Generation](#autoregressive-and-tokenized-svg-generation)
  - [LLM and MLLM SVG Code Generation](#llm-and-mllm-svg-code-generation)
  - [Reasoning, RL, and Long-SVG Modeling](#reasoning-rl-and-long-svg-modeling)
  - [Scientific Diagrams and Structured Visuals](#scientific-diagrams-and-structured-visuals)
- [Hybrid Methods](#hybrid-methods)
- [Datasets](#datasets)
- [Benchmarks and Evaluation](#benchmarks-and-evaluation)
- [Related Surveys and SVG Understanding](#related-surveys-and-svg-understanding)
- [Citation](#citation)

---

## Optimization-Based Methods

Optimization-based methods obtain an SVG by searching over vector parameters for each input. They are especially important for image-to-SVG vectorization, text-guided SVG synthesis with diffusion priors, layer-wise reconstruction, and editable vector asset creation.

### Classical and Smooth Vectorization

| Paper | Venue | Year | Type | DOI / Paper | Project / Code |
| -- | -- | -- | -- | -- | -- |
| Image Vectorization using Optimized Gradient Meshes | ACM TOG / SIGGRAPH | 2007 | Gradient-mesh vectorization | [DOI](https://doi.org/10.1145/1275808.1276391) | TODO |
| Diffusion Curves: A Vector Representation for Smooth-Shaded Images | ACM TOG / SIGGRAPH | 2008 | Diffusion-curve representation | [DOI](https://doi.org/10.1145/1360612.1360691) | TODO |
| Hierarchical Diffusion Curves for Accurate Automatic Image Vectorization | ACM TOG / SIGGRAPH Asia | 2014 | Hierarchical diffusion curves | [DOI](https://doi.org/10.1145/2661229.2661275) | TODO |
| Effective Clipart Image Vectorization through Direct Optimization of Bezigons | IEEE TVCG | 2016 | Clipart vectorization with bezigons | [DOI](https://doi.org/10.1109/TVCG.2015.2440273) | TODO |
| Photo2ClipArt: Image Abstraction and Vectorization Using Layered Linear Gradients | ACM TOG / SIGGRAPH Asia | 2017 | Layered gradient abstraction | [DOI](https://doi.org/10.1145/3130800.3130888) | TODO |
| MARVEL: Raster Manga Vectorization via Primitive-wise Deep Reinforcement Learning | IEEE TCSVT | 2024 | Primitive-wise manga vectorization | [DOI](https://doi.org/10.1109/TCSVT.2023.3309786) | [Code](https://github.com/SwordHolderSH/Mang2Vec) |

↑ [Back to Index](#quick-index) ↑

### Differentiable Rendering and Layer-Wise Vectorization

| Paper | Venue | Year | Type | DOI / Paper | Project / Code |
| -- | -- | -- | -- | -- | -- |
| Differentiable Vector Graphics Rasterization for Editing and Learning | ACM TOG / SIGGRAPH Asia | 2020 | Differentiable SVG rasterizer | [DOI](https://doi.org/10.1145/3414685.3417871) | [Code](https://github.com/BachiLi/diffvg) |
| Towards Layer-Wise Image Vectorization | CVPR | 2022 | Layer-wise image vectorization | [DOI](https://doi.org/10.1109/CVPR52688.2022.01583) | TODO |
| SuperSVG: Superpixel-Based Scalable Vector Graphics Synthesis | CVPR | 2024 | Superpixel-based SVG synthesis | [DOI](https://doi.org/10.1109/CVPR52733.2024.02351) | [Code](https://github.com/sjtuplayer/SuperSVG) |
| Segmentation-Guided Layer-Wise Image Vectorization with Gradient Fills | ECCV | 2024 | Segmentation-guided gradient fills | [DOI](https://doi.org/10.1007/978-3-031-72684-2_10) | TODO |
| Image Vectorization with Depth: Convexified Shape Layers with Depth Ordering | SIAM Journal on Imaging Sciences | 2025 | Depth-ordered shape layers | [DOI](https://doi.org/10.1137/24M1692551) | TODO |
| Layered Image Vectorization via Semantic Simplification | CVPR | 2025 | Semantic simplification for layers | [DOI](https://doi.org/10.1109/CVPR52734.2025.00724) | TODO |
| LayerPeeler: Autoregressive Peeling for Layer-wise Image Vectorization | SIGGRAPH Asia | 2025 | Autoregressive layer peeling | [DOI](https://doi.org/10.1145/3757377.3763964) | [Project](https://layerpeeler.github.io/) |
| Semantic Document Derendering: SVG Reconstruction via Vision-Language Modeling | AAAI | 2026 | Document-to-SVG reconstruction | [Paper](https://arxiv.org/abs/2511.13478) | TODO |

↑ [Back to Index](#quick-index) ↑

### Text-Guided Optimization

| Paper | Venue | Year | Type | DOI / Paper | Project / Code |
| -- | -- | -- | -- | -- | -- |
| CLIPDraw: Exploring Text-to-Drawing Synthesis through Language-Image Encoders | NeurIPS | 2022 | CLIP-guided vector drawing | [DOI](https://doi.org/10.52202/068431-0376) | TODO |
| StyleCLIPDraw: Coupling Content and Style in Text-to-Drawing Synthesis | IJCAI | 2022 | Text-and-style vector drawing | [DOI](https://doi.org/10.24963/ijcai.2022/688) | TODO |
| CLIPasso: Semantically-Aware Object Sketching | ACM TOG / SIGGRAPH | 2022 | CLIP-guided object sketching | [Paper](https://arxiv.org/abs/2202.05822) | [Project](https://clipasso.github.io/clipasso/) |
| VectorFusion: Text-to-SVG by Abstracting Pixel-Based Diffusion Models | CVPR | 2023 | Diffusion-guided text-to-SVG | [DOI](https://doi.org/10.1109/CVPR52729.2023.00190) | TODO |
| Word-As-Image for Semantic Typography | ACM TOG / SIGGRAPH | 2023 | Semantic typography optimization | [DOI](https://doi.org/10.1145/3592123) | TODO |
| DiffSketcher: Text Guided Vector Sketch Synthesis through Latent Diffusion Models | NeurIPS | 2023 | Latent-diffusion vector sketching | [DOI](https://doi.org/10.52202/075280-0698) | TODO |
| CLIPascene: Scene Sketching with Different Types and Levels of Abstraction | ICCV | 2023 | Scene-level sketch abstraction | [DOI](https://doi.org/10.1109/ICCV51070.2023.00383) | [Project](https://clipascene.github.io/CLIPascene/) |
| VectorTalker: SVG Talking Face Generation with Progressive Vectorisation | arXiv | 2023 | Progressive talking-face vectorization | [Paper](https://arxiv.org/abs/2312.11568) | TODO |
| CLIPDrawX: Primitive-based Explanations for Text Guided Sketch Synthesis | CVPR Workshops | 2025 | Primitive-level explainable sketching | [Paper](https://arxiv.org/abs/2312.02345) | [Project](https://clipdrawx.github.io/) |
| SVGDreamer: Text Guided SVG Generation with Diffusion Model | CVPR | 2024 | Diffusion-prior SVG optimization | [DOI](https://doi.org/10.1109/CVPR52733.2024.00435) | [Project](https://ximinng.github.io/SVGDreamer-project/) |
| CraftSVG: Multi-Object Text-to-SVG Synthesis via Layout Guided Diffusion | arXiv / CVPR AI Art Gallery | 2024 | Layout-guided multi-object SVG | [Paper](https://arxiv.org/abs/2404.00412) | TODO |
| VectorPainter: Advanced Stylized Vector Graphics Synthesis Using Stroke-Style Priors | ICME | 2025 | Stroke-style prior optimization | [DOI](https://doi.org/10.1109/ICME59968.2025.11210204) | [Project](https://hjc-owo.github.io/VectorPainterProject/) |
| SVGDreamer++: Advancing Editability and Diversity in Text-Guided SVG Generation | IEEE TPAMI | 2025 | Editable and diverse text-to-SVG | [DOI](https://doi.org/10.1109/TPAMI.2025.3547889) | [Project](http://ximinng.github.io/SVGDreamerV2Project/) |

↑ [Back to Index](#quick-index) ↑

### Latent, Implicit, and Efficient Optimization

| Paper | Venue | Year | Type | DOI / Paper | Project / Code |
| -- | -- | -- | -- | -- | -- |
| Text-to-Vector Generation with Neural Path Representation | ACM TOG / SIGGRAPH | 2024 | Learned path-latent optimization | [DOI](https://doi.org/10.1145/3658204) | TODO |
| NeuralSVG: An Implicit Representation for Text-to-Vector Generation | ICCV | 2025 | Implicit MLP SVG representation | [Paper](https://arxiv.org/abs/2501.03992) | TODO |
| Bezier Splatting for Fast and Differentiable Vector Graphics Rendering | NeurIPS | 2025 | Fast differentiable Bezier rendering | [Paper](https://arxiv.org/abs/2503.16424) | [Project](https://xiliu8006.github.io/Bezier_splatting_project/) |

↑ [Back to Index](#quick-index) ↑

---

## Generative Model-Based Methods

Generative model-based methods learn a forward mapping into SVG-native spaces, including command sequences, path tokens, SVG code, latent SVG variables, and multimodal SVG instruction outputs.

### Early SVG-Native and Glyph Models

| Paper | Venue | Year | Type | DOI / Paper | Project / Code |
| -- | -- | -- | -- | -- | -- |
| FIGR: Few-shot Image Generation with Reptile | arXiv | 2019 | Icon dataset and few-shot generation resource | [Paper](https://arxiv.org/abs/1901.02199) | [Code](https://github.com/marcdemers/FIGR-8) |
| A Learned Representation for Scalable Vector Graphics | ICCV | 2019 | SVG command-sequence representation | [DOI](https://doi.org/10.1109/ICCV.2019.00802) | TODO |
| DeepSVG: A Hierarchical Generative Network for Vector Graphics Animation | NeurIPS | 2020 | Hierarchical Transformer VAE | [Paper](https://arxiv.org/abs/2007.11301) | [Code](https://github.com/alexandre01/deepsvg) |
| Im2Vec: Synthesizing Vector Graphics without Vector Supervision | CVPR Workshops | 2021 | Image-to-vector VAE with rendering loss | [DOI](https://doi.org/10.1109/CVPRW53098.2021.00241) | TODO |
| DeepVecFont: Synthesizing High-quality Vector Fonts via Dual-modality Learning | ACM TOG / SIGGRAPH Asia | 2021 | Few-shot vector font generation | [DOI](https://doi.org/10.1145/3478513.3480488) | [Code](https://github.com/yizhiwang96/deepvecfont) |
| VecFusion: Vector Font Generation with Diffusion | CVPR | 2024 | Diffusion-based vector font generation | [DOI](https://doi.org/10.1109/CVPR52733.2024.00759) | [Project](https://vikastmz.github.io/VecFusion/) |

↑ [Back to Index](#quick-index) ↑

### Autoregressive and Tokenized SVG Generation

| Paper | Venue | Year | Type | DOI / Paper | Project / Code |
| -- | -- | -- | -- | -- | -- |
| IconShop: Text-Guided Vector Icon Synthesis with Autoregressive Transformers | ACM TOG / SIGGRAPH Asia | 2023 | Autoregressive icon tokens | [DOI](https://doi.org/10.1145/3618364) | [Project](https://icon-shop.github.io/) |
| StrokeNUWA: Tokenizing Strokes for Vector Graphic Synthesis | ICML | 2024 | Stroke-level vector tokenization | [Paper](https://proceedings.mlr.press/v235/tang24h.html) | TODO |
| DeepIcon: A Hierarchical Network for Layer-Wise Icon Vectorization | DICTA | 2024 | Hierarchical icon vectorization | [DOI](https://doi.org/10.1109/DICTA63115.2024.00023) | TODO |
| SVGFusion: A VAE-Diffusion Transformer for Vector Graphic Generation | arXiv | 2024 | SVG latent diffusion | [Paper](https://arxiv.org/abs/2412.10437) | TODO |
| SVGBuilder: Component-Based Colored SVG Generation with Text-Guided Autoregressive Transformers | AAAI | 2025 | Component-based colored SVGs | [DOI](https://doi.org/10.1609/aaai.v39i3.32236) | [Project](https://svgbuilder.github.io) |
| HiVG: Hierarchical SVG Tokenization: Learning Compact Visual Programs for Scalable Vector Graphics Modeling | arXiv | 2026 | Compact segment-level SVG tokens | [Paper](https://arxiv.org/abs/2604.05072) | [Code](https://github.com/ximinng/HiVG) |

↑ [Back to Index](#quick-index) ↑

### LLM and MLLM SVG Code Generation

| Paper | Venue | Year | Type | DOI / Paper | Project / Code |
| -- | -- | -- | -- | -- | -- |
| Beyond Pixels: Exploring Human-Readable SVG Generation for Simple Images with Vision Language Models | arXiv | 2023 | VLM-generated human-readable SVG | [Paper](https://arxiv.org/abs/2311.15543) | TODO |
| DiagrammerGPT: Generating Open-Domain, Open-Platform Diagrams via LLM Planning | COLM | 2024 | LLM planning for diagrams | [Paper](https://arxiv.org/abs/2310.12128) | [Project](https://diagrammergpt.github.io) |
| StarVector: Generating Scalable Vector Graphics Code from Images and Text | CVPR | 2025 | Multimodal SVG code generation | [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) | [Project](https://starvector.github.io/) |
| Chat2SVG: Vector Graphics Generation with Large Language Models and Image Diffusion Models | CVPR | 2025 | LLM template plus diffusion/optimization | [DOI](https://doi.org/10.1109/CVPR52734.2025.02206) | [Project](https://chat2svg.github.io/) |
| LLM4SVG: Empowering LLMs to Understand and Generate Complex Vector Graphics | CVPR | 2025 | SVG-aware LLM tokenizer and instruction data | [DOI](https://doi.org/10.1109/CVPR52734.2025.01815) | [Project](https://ximinng.github.io/LLM4SVGProject/) |
| OmniSVG: A Unified Scalable Vector Graphics Generation Model | NeurIPS | 2025 | Unified multimodal SVG generation | [Paper](https://arxiv.org/abs/2504.06263) | [Code](https://github.com/OmniSVG/OmniSVG) |
| SVGen: Interpretable Vector Graphics Generation with Large Language Models | ACM MM | 2025 | Interpretable text-to-SVG with design plans | [DOI](https://doi.org/10.1145/3746027.3755011) | [Code](https://github.com/gitcat-404/SVGen) |
| SVGThinker: Instruction-Aligned and Reasoning-Driven Text-to-SVG Generation | ACM MM | 2025 | Reasoning-driven SVG code generation | [DOI](https://doi.org/10.1145/3746027.3755392) | TODO |
| UniSVG: A Unified Dataset for Vector Graphic Understanding and Generation with Multimodal Large Language Models | ACM MM | 2025 | Unified SVG generation and understanding data | [DOI](https://doi.org/10.1145/3746027.3758269) | [Project](https://ryanlijinke.github.io/) |
| InternSVG: Towards Unified SVG Tasks with Multimodal Large Language Models | ICLR | 2026 | Unified SVG/SANI MLLM | [Paper](https://arxiv.org/abs/2510.11341v4) | [Project](https://hmwang2002.github.io/release/internsvg/) |

↑ [Back to Index](#quick-index) ↑

### Reasoning, RL, and Long-SVG Modeling

| Paper | Venue | Year | Type | DOI / Paper | Project / Code |
| -- | -- | -- | -- | -- | -- |
| RLRF: Rendering-Aware Reinforcement Learning for Vector Graphics Generation | arXiv | 2025 | Rendering-feedback RL for SVG generation | [Paper](https://arxiv.org/abs/2505.20793) | TODO |
| Reason-SVG: Hybrid Reward RL for Aha-Moments in Vector Graphics Generation | arXiv | 2025 | Reasoning and hybrid reward RL | [Paper](https://arxiv.org/abs/2505.24499) | TODO |
| vHector and HeisenVec: Scalable Vector Graphics Generation Through Large Language Models | NeurIPS Datasets and Benchmarks | 2025 | Long-context SVG generation and dataset | [OpenReview](https://openreview.net/forum?id=diYaFg8pqm) | [Code](https://github.com/LeonardoZini/vHector) |
| Reliable Reasoning in SVG-LLMs via Multi-Task Multi-Reward Reinforcement Learning | arXiv | 2026 | Multi-task multi-reward SVG RL | [Paper](https://arxiv.org/abs/2603.16189) | [Code](https://github.com/hmwang2002/CTRL-S) |

↑ [Back to Index](#quick-index) ↑

### Scientific Diagrams and Structured Visuals

| Paper | Venue | Year | Type | DOI / Paper | Project / Code |
| -- | -- | -- | -- | -- | -- |
| From Text to Visuals: A Multimodal LLM Framework for Generating Scientific Diagrams | AIED | 2025 | Math and scientific diagram SVG generation | [DOI](https://doi.org/10.1007/978-3-031-98459-4_24) | TODO |
| Towards the Generation of Structured Scientific Vector Graphics with Large Language Models | OpenReview submission | 2025 | Structured scientific charts and graphics | [OpenReview](https://openreview.net/forum?id=aWypD2TAaC) | TODO |

↑ [Back to Index](#quick-index) ↑

---

## Hybrid Methods

Hybrid methods are listed separately when a learned model, planning module, VLM/LLM, diffusion model, optimization loop, repair step, or external vectorizer all play essential roles in obtaining the final SVG.

| Paper | Venue | Year | Hybrid Components | DOI / Paper | Project / Code |
| -- | -- | -- | -- | -- | -- |
| DeepVecFont: Synthesizing High-quality Vector Fonts via Dual-modality Learning | ACM TOG / SIGGRAPH Asia | 2021 | Raster and vector dual-modality learning | [DOI](https://doi.org/10.1145/3478513.3480488) | [Code](https://github.com/yizhiwang96/deepvecfont) |
| Beyond Pixels: Exploring Human-Readable SVG Generation for Simple Images with Vision Language Models | arXiv | 2023 | VLM-generated SVG plus rendering feedback | [Paper](https://arxiv.org/abs/2311.15543) | TODO |
| DeepIcon: A Hierarchical Network for Layer-Wise Icon Vectorization | DICTA | 2024 | Hierarchical learned prediction plus vector refinement | [DOI](https://doi.org/10.1109/DICTA63115.2024.00023) | TODO |
| Chat2SVG: Vector Graphics Generation with Large Language Models and Image Diffusion Models | CVPR | 2025 | LLM semantic template, image diffusion, vector optimization | [DOI](https://doi.org/10.1109/CVPR52734.2025.02206) | [Project](https://chat2svg.github.io/) |
| LayerPeeler: Autoregressive Peeling for Layer-wise Image Vectorization | SIGGRAPH Asia | 2025 | VLM reasoning, diffusion peeling, external vectorization | [DOI](https://doi.org/10.1145/3757377.3763964) | [Project](https://layerpeeler.github.io/) |
| Semantic Document Derendering: SVG Reconstruction via Vision-Language Modeling | AAAI | 2026 | VLM document understanding and SVG reconstruction | [Paper](https://arxiv.org/abs/2511.13478) | TODO |

↑ [Back to Index](#quick-index) ↑

---

## Datasets

| Dataset | Scale | Supported Tasks | Source Paper | Notes |
| -- | -- | -- | -- | -- |
| SVG-Fonts | Approx. 14M glyphs / 220K fonts | Font SVG generation, glyph synthesis, font style transfer | A Learned Representation for Scalable Vector Graphics | Large glyph corpus normalized into SVG command sequences. |
| SVG-Icons8 | 100K icons | Image-to-SVG | DeepSVG | Curated icon corpus with relatively consistent style. |
| FIGR-8-SVG | Approx. 1.55M monochrome icons | Text-to-SVG, Image-to-SVG | FIGR / StrokeNUWA usage | Large monochrome icon resource with keyword labels. |
| ColorSVG-100K | 100K SVGs | Text-to-SVG | SVGBuilder | Colored SVG corpus for text-guided colored SVG generation. |
| SVGX-SFT-1M | Approx. 580K instruction samples | Text-to-SVG, Image-to-SVG, SVG understanding | LLM4SVG | Instruction-tuning resource derived from SVG examples. |
| SVG-Stack | 2.1M SVGs | Image-to-SVG, Text-to-SVG, diagram generation | StarVector | Web-scale SVG code corpus with renderings and synthetic captions. |
| MMSVG-2M | 2M SVGs | Text-to-SVG, Image-to-SVG, character-reference SVG generation | OmniSVG | Multimodal SVG corpus spanning icons, illustrations, and characters. |
| SVG-1M | Approx. 1M text-SVG pairs and 66K CoT samples | Text-to-SVG | SVGen | Icon-oriented path-only SVG data with design-plan supervision. |
| UniSVG | 525K data items | Text-to-SVG, Image-to-SVG, SVG understanding | UniSVG | Unified data for generation and understanding with MLLMs. |
| HeisenVec | 2.2M SVGs | Text-to-SVG | vHector and HeisenVec | Large-scale corpus for long and complex SVG sequences. |
| SAgoge | Approx. 16M training samples | SVG understanding, editing, generation, animation | InternSVG | Multimodal SVG/SANI instruction corpus. |
| SVG-Sophia | Approx. 146K samples | Text-to-SVG, Image-to-SVG, SVG refinement | CTRL-S | Reasoning-oriented dataset with correction and refinement targets. |

↑ [Back to Index](#quick-index) ↑

---

## Benchmarks and Evaluation

| Benchmark / Paper | Venue | Year | Evaluation Focus | DOI / Paper | Project / Code |
| -- | -- | -- | -- | -- | -- |
| Leveraging Large Language Models for Scalable Vector Graphics-Driven Image Understanding | arXiv / WACV follow-up line | 2023 | SVG as LLM-readable visual representation | [Paper](https://arxiv.org/abs/2306.06094) | [Code](https://github.com/mu-cai/svg-llm) |
| VGBench: Evaluating Large Language Models on Vector Graphics Understanding and Generation | EMNLP | 2024 | SVG, TikZ, and Graphviz understanding/generation | [DOI](https://doi.org/10.18653/v1/2024.emnlp-main.213) | [Project](https://vgbench.github.io/) |
| Exploring the Capability of LLMs in Performing Low-Level Visual Analytic Tasks on SVG Data Visualizations | IEEE VIS | 2024 | Low-level analytic tasks over SVG charts | [DOI](https://doi.org/10.1109/VIS55277.2024.00033) | [Code](https://github.com/lebretou/SVG_taxonomy) |
| SVGEditBench: A Benchmark Dataset for Quantitative Assessment of LLM's SVG Editing Capabilities | CVPR Workshops | 2024 | Programmatic SVG editing evaluation | [Paper](https://arxiv.org/abs/2404.13710) | [Code](https://github.com/mti-lab/SVGEditBench) |
| Can Large Language Models Understand Symbolic Graphics Programs? | ICLR | 2025 | Symbolic graphics program understanding | [Paper](https://arxiv.org/abs/2408.08313) | [Project](https://sgp-bench.github.io/) |
| SVG-Bench | CVPR | 2025 | Image-to-SVG, text-to-SVG, and diagram generation | [StarVector](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) | [Project](https://starvector.github.io/) |
| SVGEditBench V2: A Benchmark for Instruction-based SVG Editing | arXiv | 2025 | Natural-language SVG editing triplets | [Paper](https://arxiv.org/abs/2502.19453) | [Code](https://github.com/mti-lab/SVGEditBenchv2) |
| MMSVG-Bench | NeurIPS | 2025 | Multimodal SVG generation under text, image, and character-reference conditions | [OmniSVG](https://arxiv.org/abs/2504.06263) | [Code](https://github.com/OmniSVG/OmniSVG) |
| SVGauge: Towards Human-Aligned Evaluation for SVG Generation | ICIAP | 2025 | Human-aligned SVG generation evaluation | [DOI](https://doi.org/10.1007/978-3-032-10185-3_15) | TODO |
| SVGenius: Benchmarking LLMs in SVG Understanding, Editing and Generation | arXiv | 2025 | Real-world SVG understanding, editing, and generation | [Paper](https://arxiv.org/abs/2506.03139) | [Project](https://zju-real.github.io/SVGenius) |
| SArena | ICLR | 2026 | Unified SVG understanding, editing, static generation, and animation | [InternSVG](https://arxiv.org/abs/2510.11341v4) | [Project](https://hmwang2002.github.io/release/internsvg/) |
| WildSVG: Towards Reliable SVG Generation Under Real-Word Conditions | arXiv | 2026 | SVG recovery from cluttered real-world scenes | [Paper](https://arxiv.org/abs/2602.21416) | TODO |
| VectorGym: A Multitask Benchmark for SVG Code Generation, Sketching, and Editing | arXiv | 2026 | Multitask design-workflow SVG code ability | [Paper](https://arxiv.org/abs/2603.29852) | TODO |

### Common Metrics

| Aspect | Representative Metrics |
| -- | -- |
| Visual fidelity | MSE, PSNR, SSIM, LPIPS, DINOScore, FID |
| Text alignment | CLIPScore, FID-CLIP |
| Aesthetics | HPS, HPSv2, Aesthetic Score |
| Generation efficiency | Generation time, optimization steps, context length, file size |
| SVG-specific properties | Valid render rate, token length, path count |

↑ [Back to Index](#quick-index) ↑

---

## Related Surveys and SVG Understanding

| Paper | Venue | Year | Role | DOI / Paper | Project / Code |
| -- | -- | -- | -- | -- | -- |
| A Survey of Smooth Vector Graphics: Recent Advances in Representation, Creation, Rasterization and Image Vectorization | IEEE TVCG | 2024 | Graphics-oriented survey on smooth vector graphics | [DOI](https://doi.org/10.1109/TVCG.2022.3220575) | TODO |
| An Investigation on LLMs' Visual Understanding Ability using SVG for Image-Text Bridging | WACV | 2025 | SVG-driven image understanding with LLMs | [Paper](https://arxiv.org/abs/2306.06094) | [Code](https://github.com/mu-cai/svg-llm) |
| Visually Descriptive Language Model for Vector Graphics Reasoning | TMLR | 2025 | Language descriptions for vector-graphics reasoning | [Paper](https://arxiv.org/abs/2404.06479) | TODO |
| Leveraging Large Language Models For Scalable Vector Graphics Processing: A Review | arXiv | 2025 | Review of LLM-based SVG processing | [Paper](https://arxiv.org/abs/2503.04983) | TODO |

↑ [Back to Index](#quick-index) ↑

---

## Citation

If this repository or survey is useful, please cite the survey once the official entry is available.

```bibtex
@misc{liu2026svggenerationsurvey,
  title  = {From Image Vectorization to Visual Program Synthesis: A Comprehensive Survey on SVG Generation},
  author = {Liu, Chen and Su, Yixin and Zhang, Rui},
  year   = {2026},
  note   = {TODO: update with arXiv or proceedings metadata}
}
```
