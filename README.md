# Awesome SVG Generation

<p align="center">
  <img src="https://awesome.re/badge.svg" />
  <img src="https://img.shields.io/badge/Survey-SVG%20Generation-7A4DFF" />
  <img src="https://img.shields.io/badge/Topic-Visual%20Program%20Synthesis-FF6B6B" />
  <img src="https://img.shields.io/badge/PRs-Welcome-2EA44F" />
  <img src="https://img.shields.io/github/stars/sdnylc/Awesome-SVG-Generation?style=social" />
  <img src="https://img.shields.io/github/forks/sdnylc/Awesome-SVG-Generation?style=social" />
  <img src="https://img.shields.io/github/last-commit/sdnylc/Awesome-SVG-Generation?color=blue" />
  <img src="https://img.shields.io/github/issues/sdnylc/Awesome-SVG-Generation?color=yellow" />
  <img src="https://img.shields.io/github/watchers/sdnylc/Awesome-SVG-Generation?style=social" />
  <img src="https://img.shields.io/github/repo-size/sdnylc/Awesome-SVG-Generation?color=brightgreen" />
  <img src="https://img.shields.io/github/license/sdnylc/Awesome-SVG-Generation?color=orange" />
</p>

This repository accompanies our survey:

> **From Image Vectorization to Visual Program Synthesis: A Comprehensive Survey on SVG Generation**  
> Chen Liu, Yixin Su, Rui Zhang  
> Huazhong University of Science and Technology

Scalable Vector Graphics (SVG) generation is not merely image generation in another format. A high-quality SVG should be visually faithful, semantically aligned, syntactically valid, geometrically coherent, compact, and editable. Following the survey, this repository organizes SVG generation research by how the final SVG is obtained:

- **Optimization-based methods** optimize vector parameters for each instance through rendering, reconstruction, CLIP, diffusion priors, rewards, or structural constraints.
- **Generative model-based methods** train forward models that directly generate SVG commands, path tokens, latent variables, or SVG code.
- **Hybrid methods** combine learned planning, SVG code generation, image diffusion, optimization, repair, or external vectorization.

![Taxonomy placeholder](assets/taxonomy-placeholder.png)

> Placeholder: replace `assets/taxonomy-placeholder.png` with the survey taxonomy figure.

## News

- 2026-05: Initial version of **Awesome-SVG-Generation**.
- TODO: Add arXiv / proceedings links for the survey when available.

## Badge Legend

![Paper](https://img.shields.io/badge/Paper-Link-4479FF) paper / DOI / arXiv link  
![Project](https://img.shields.io/badge/Project-Page-9B59B6) project page  
![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github) repository  
![Stars](https://img.shields.io/github/stars/sdnylc/Awesome-SVG-Generation?style=social) dynamic GitHub stars  
![Forks](https://img.shields.io/github/forks/sdnylc/Awesome-SVG-Generation?style=social) dynamic GitHub forks  
![Last Commit](https://img.shields.io/github/last-commit/sdnylc/Awesome-SVG-Generation?color=blue) dynamic latest commit  
![License](https://img.shields.io/github/license/sdnylc/Awesome-SVG-Generation?color=orange) repository license

## Contributing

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

| Paper | Type | Links |
| -- | -- | -- |
| ![SIGGRAPH 2007](https://img.shields.io/badge/SIGGRAPH-2007-F39C12) **Image Vectorization using Optimized Gradient Meshes** | Gradient-mesh vectorization | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/1275808.1276391) |
| ![SIGGRAPH 2008](https://img.shields.io/badge/SIGGRAPH-2008-F39C12) **Diffusion Curves: A Vector Representation for Smooth-Shaded Images** | Diffusion-curve representation | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/1360612.1360691) |
| ![SIGGRAPH Asia 2014](https://img.shields.io/badge/SIGGRAPH%20Asia-2014-F39C12) **Hierarchical Diffusion Curves for Accurate Automatic Image Vectorization** | Hierarchical diffusion curves | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/2661229.2661275) |
| ![TVCG 2016](https://img.shields.io/badge/TVCG-2016-2C7FB8) **Effective Clipart Image Vectorization through Direct Optimization of Bezigons** | Clipart vectorization with bezigons | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/TVCG.2015.2440273) |
| ![SIGGRAPH Asia 2017](https://img.shields.io/badge/SIGGRAPH%20Asia-2017-F39C12) **Photo2ClipArt: Image Abstraction and Vectorization Using Layered Linear Gradients** | Layered gradient abstraction | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3130800.3130888) |
| ![TCSVT 2024](https://img.shields.io/badge/TCSVT-2024-2C7FB8) **MARVEL: Raster Manga Vectorization via Primitive-wise Deep Reinforcement Learning** | Primitive-wise manga vectorization | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/TCSVT.2023.3309786) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/SwordHolderSH/Mang2Vec) [![Stars](https://img.shields.io/github/stars/SwordHolderSH/Mang2Vec?style=social)](https://github.com/SwordHolderSH/Mang2Vec/stargazers) [![Forks](https://img.shields.io/github/forks/SwordHolderSH/Mang2Vec?style=social)](https://github.com/SwordHolderSH/Mang2Vec/forks) [![Last Commit](https://img.shields.io/github/last-commit/SwordHolderSH/Mang2Vec?label=last%20commit)](https://github.com/SwordHolderSH/Mang2Vec/commits) [![License](https://img.shields.io/github/license/SwordHolderSH/Mang2Vec)](https://github.com/SwordHolderSH/Mang2Vec) |

↑ [Back to Index](#quick-index) ↑

### Differentiable Rendering and Layer-Wise Vectorization

| Paper | Type | Links |
| -- | -- | -- |
| ![SIGGRAPH Asia 2020](https://img.shields.io/badge/SIGGRAPH%20Asia-2020-F39C12) **Differentiable Vector Graphics Rasterization for Editing and Learning** | Differentiable SVG rasterizer | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3414685.3417871) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/BachiLi/diffvg) [![Stars](https://img.shields.io/github/stars/BachiLi/diffvg?style=social)](https://github.com/BachiLi/diffvg/stargazers) [![Forks](https://img.shields.io/github/forks/BachiLi/diffvg?style=social)](https://github.com/BachiLi/diffvg/forks) [![Last Commit](https://img.shields.io/github/last-commit/BachiLi/diffvg?label=last%20commit)](https://github.com/BachiLi/diffvg/commits) [![License](https://img.shields.io/github/license/BachiLi/diffvg)](https://github.com/BachiLi/diffvg) |
| ![CVPR 2022](https://img.shields.io/badge/CVPR-2022-4C8EDA) **Towards Layer-Wise Image Vectorization** | Layer-wise image vectorization | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/CVPR52688.2022.01583) |
| ![CVPR 2024](https://img.shields.io/badge/CVPR-2024-4C8EDA) **SuperSVG: Superpixel-Based Scalable Vector Graphics Synthesis** | Superpixel-based SVG synthesis | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/CVPR52733.2024.02351) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/sjtuplayer/SuperSVG) [![Stars](https://img.shields.io/github/stars/sjtuplayer/SuperSVG?style=social)](https://github.com/sjtuplayer/SuperSVG/stargazers) [![Forks](https://img.shields.io/github/forks/sjtuplayer/SuperSVG?style=social)](https://github.com/sjtuplayer/SuperSVG/forks) [![Last Commit](https://img.shields.io/github/last-commit/sjtuplayer/SuperSVG?label=last%20commit)](https://github.com/sjtuplayer/SuperSVG/commits) [![License](https://img.shields.io/github/license/sjtuplayer/SuperSVG)](https://github.com/sjtuplayer/SuperSVG) |
| ![ECCV 2024](https://img.shields.io/badge/ECCV-2024-8E44AD) **Segmentation-Guided Layer-Wise Image Vectorization with Gradient Fills** | Segmentation-guided gradient fills | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1007/978-3-031-72684-2_10) |
| ![SIIMS 2025](https://img.shields.io/badge/SIIMS-2025-2C7FB8) **Image Vectorization with Depth: Convexified Shape Layers with Depth Ordering** | Depth-ordered shape layers | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1137/24M1692551) |
| ![CVPR 2025](https://img.shields.io/badge/CVPR-2025-4C8EDA) **Layered Image Vectorization via Semantic Simplification** | Semantic simplification for layers | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/CVPR52734.2025.00724) |
| ![SIGGRAPH Asia 2025](https://img.shields.io/badge/SIGGRAPH%20Asia-2025-F39C12) **LayerPeeler: Autoregressive Peeling for Layer-wise Image Vectorization** | Autoregressive layer peeling | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3757377.3763964) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://layerpeeler.github.io/) |
| ![AAAI 2026](https://img.shields.io/badge/AAAI-2026-1ABC9C) **Semantic Document Derendering: SVG Reconstruction via Vision-Language Modeling** | Document-to-SVG reconstruction | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2511.13478) |

↑ [Back to Index](#quick-index) ↑

### Text-Guided Optimization

| Paper | Type | Links |
| -- | -- | -- |
| ![NeurIPS 2022](https://img.shields.io/badge/NeurIPS-2022-DC7633) **CLIPDraw: Exploring Text-to-Drawing Synthesis through Language-Image Encoders** | CLIP-guided vector drawing | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.52202/068431-0376) |
| ![IJCAI 2022](https://img.shields.io/badge/IJCAI-2022-34495E) **StyleCLIPDraw: Coupling Content and Style in Text-to-Drawing Synthesis** | Text-and-style vector drawing | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.24963/ijcai.2022/688) |
| ![SIGGRAPH 2022](https://img.shields.io/badge/SIGGRAPH-2022-F39C12) **CLIPasso: Semantically-Aware Object Sketching** | CLIP-guided object sketching | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2202.05822) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://clipasso.github.io/clipasso/) |
| ![CVPR 2023](https://img.shields.io/badge/CVPR-2023-4C8EDA) **VectorFusion: Text-to-SVG by Abstracting Pixel-Based Diffusion Models** | Diffusion-guided text-to-SVG | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/CVPR52729.2023.00190) |
| ![SIGGRAPH 2023](https://img.shields.io/badge/SIGGRAPH-2023-F39C12) **Word-As-Image for Semantic Typography** | Semantic typography optimization | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3592123) |
| ![NeurIPS 2023](https://img.shields.io/badge/NeurIPS-2023-DC7633) **DiffSketcher: Text Guided Vector Sketch Synthesis through Latent Diffusion Models** | Latent-diffusion vector sketching | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.52202/075280-0698) |
| ![ICCV 2023](https://img.shields.io/badge/ICCV-2023-4C8EDA) **CLIPascene: Scene Sketching with Different Types and Levels of Abstraction** | Scene-level sketch abstraction | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/ICCV51070.2023.00383) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://clipascene.github.io/CLIPascene/) |
| ![arXiv 2023](https://img.shields.io/badge/arXiv-2023-B31B1B?logo=arxiv) **VectorTalker: SVG Talking Face Generation with Progressive Vectorisation** | Progressive talking-face vectorization | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2312.11568) |
| ![CVPRW 2025](https://img.shields.io/badge/CVPRW-2025-4C8EDA) **CLIPDrawX: Primitive-based Explanations for Text Guided Sketch Synthesis** | Primitive-level explainable sketching | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2312.02345) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://clipdrawx.github.io/) |
| ![CVPR 2024](https://img.shields.io/badge/CVPR-2024-4C8EDA) **SVGDreamer: Text Guided SVG Generation with Diffusion Model** | Diffusion-prior SVG optimization | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/CVPR52733.2024.00435) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://ximinng.github.io/SVGDreamer-project/) |
| ![arXiv 2024](https://img.shields.io/badge/arXiv-2024-B31B1B?logo=arxiv) **CraftSVG: Multi-Object Text-to-SVG Synthesis via Layout Guided Diffusion** | Layout-guided multi-object SVG | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2404.00412) |
| ![ICME 2025](https://img.shields.io/badge/ICME-2025-34495E) **VectorPainter: Advanced Stylized Vector Graphics Synthesis Using Stroke-Style Priors** | Stroke-style prior optimization | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/ICME59968.2025.11210204) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://hjc-owo.github.io/VectorPainterProject/) |
| ![TPAMI 2025](https://img.shields.io/badge/TPAMI-2025-2C7FB8) **SVGDreamer++: Advancing Editability and Diversity in Text-Guided SVG Generation** | Editable and diverse text-to-SVG | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/TPAMI.2025.3547889) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](http://ximinng.github.io/SVGDreamerV2Project/) |

↑ [Back to Index](#quick-index) ↑

### Latent, Implicit, and Efficient Optimization

| Paper | Type | Links |
| -- | -- | -- |
| ![SIGGRAPH 2024](https://img.shields.io/badge/SIGGRAPH-2024-F39C12) **Text-to-Vector Generation with Neural Path Representation** | Learned path-latent optimization | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3658204) |
| ![ICCV 2025](https://img.shields.io/badge/ICCV-2025-4C8EDA) **NeuralSVG: An Implicit Representation for Text-to-Vector Generation** | Implicit MLP SVG representation | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2501.03992) |
| ![NeurIPS 2025](https://img.shields.io/badge/NeurIPS-2025-DC7633) **Bezier Splatting for Fast and Differentiable Vector Graphics Rendering** | Fast differentiable Bezier rendering | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2503.16424) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://xiliu8006.github.io/Bezier_splatting_project/) |

↑ [Back to Index](#quick-index) ↑

---

## Generative Model-Based Methods

Generative model-based methods learn a forward mapping into SVG-native spaces, including command sequences, path tokens, SVG code, latent SVG variables, and multimodal SVG instruction outputs.

### Early SVG-Native and Glyph Models

| Paper | Type | Links |
| -- | -- | -- |
| ![arXiv 2019](https://img.shields.io/badge/arXiv-2019-B31B1B?logo=arxiv) **FIGR: Few-shot Image Generation with Reptile** | Icon dataset and few-shot generation resource | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/1901.02199) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/marcdemers/FIGR-8) [![Stars](https://img.shields.io/github/stars/marcdemers/FIGR-8?style=social)](https://github.com/marcdemers/FIGR-8/stargazers) [![Forks](https://img.shields.io/github/forks/marcdemers/FIGR-8?style=social)](https://github.com/marcdemers/FIGR-8/forks) [![Last Commit](https://img.shields.io/github/last-commit/marcdemers/FIGR-8?label=last%20commit)](https://github.com/marcdemers/FIGR-8/commits) [![License](https://img.shields.io/github/license/marcdemers/FIGR-8)](https://github.com/marcdemers/FIGR-8) |
| ![ICCV 2019](https://img.shields.io/badge/ICCV-2019-4C8EDA) **A Learned Representation for Scalable Vector Graphics** | SVG command-sequence representation | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/ICCV.2019.00802) |
| ![NeurIPS 2020](https://img.shields.io/badge/NeurIPS-2020-DC7633) **DeepSVG: A Hierarchical Generative Network for Vector Graphics Animation** | Hierarchical Transformer VAE | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2007.11301) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/alexandre01/deepsvg) [![Stars](https://img.shields.io/github/stars/alexandre01/deepsvg?style=social)](https://github.com/alexandre01/deepsvg/stargazers) [![Forks](https://img.shields.io/github/forks/alexandre01/deepsvg?style=social)](https://github.com/alexandre01/deepsvg/forks) [![Last Commit](https://img.shields.io/github/last-commit/alexandre01/deepsvg?label=last%20commit)](https://github.com/alexandre01/deepsvg/commits) [![License](https://img.shields.io/github/license/alexandre01/deepsvg)](https://github.com/alexandre01/deepsvg) |
| ![CVPRW 2021](https://img.shields.io/badge/CVPRW-2021-4C8EDA) **Im2Vec: Synthesizing Vector Graphics without Vector Supervision** | Image-to-vector VAE with rendering loss | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/CVPRW53098.2021.00241) |
| ![SIGGRAPH Asia 2021](https://img.shields.io/badge/SIGGRAPH%20Asia-2021-F39C12) **DeepVecFont: Synthesizing High-quality Vector Fonts via Dual-modality Learning** | Few-shot vector font generation | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3478513.3480488) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://yizhiwang96.github.io/deepvecfont/) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/yizhiwang96/deepvecfont) [![Stars](https://img.shields.io/github/stars/yizhiwang96/deepvecfont?style=social)](https://github.com/yizhiwang96/deepvecfont/stargazers) [![Forks](https://img.shields.io/github/forks/yizhiwang96/deepvecfont?style=social)](https://github.com/yizhiwang96/deepvecfont/forks) [![Last Commit](https://img.shields.io/github/last-commit/yizhiwang96/deepvecfont?label=last%20commit)](https://github.com/yizhiwang96/deepvecfont/commits) [![License](https://img.shields.io/github/license/yizhiwang96/deepvecfont)](https://github.com/yizhiwang96/deepvecfont) |
| ![CVPR 2024](https://img.shields.io/badge/CVPR-2024-4C8EDA) **VecFusion: Vector Font Generation with Diffusion** | Diffusion-based vector font generation | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/CVPR52733.2024.00759) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://vikastmz.github.io/VecFusion/) |

↑ [Back to Index](#quick-index) ↑

### Autoregressive and Tokenized SVG Generation

| Paper | Type | Links |
| -- | -- | -- |
| ![SIGGRAPH Asia 2023](https://img.shields.io/badge/SIGGRAPH%20Asia-2023-F39C12) **IconShop: Text-Guided Vector Icon Synthesis with Autoregressive Transformers** | Autoregressive icon tokens | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3618364) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://icon-shop.github.io/) |
| ![ICML 2024](https://img.shields.io/badge/ICML-2024-34495E) **StrokeNUWA: Tokenizing Strokes for Vector Graphic Synthesis** | Stroke-level vector tokenization | [![Paper](https://img.shields.io/badge/Paper-PMLR-4479FF)](https://proceedings.mlr.press/v235/tang24h.html) |
| ![DICTA 2024](https://img.shields.io/badge/DICTA-2024-34495E) **DeepIcon: A Hierarchical Network for Layer-Wise Icon Vectorization** | Hierarchical icon vectorization | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/DICTA63115.2024.00023) |
| ![arXiv 2024](https://img.shields.io/badge/arXiv-2024-B31B1B?logo=arxiv) **SVGFusion: A VAE-Diffusion Transformer for Vector Graphic Generation** | SVG latent diffusion | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2412.10437) |
| ![AAAI 2025](https://img.shields.io/badge/AAAI-2025-1ABC9C) **SVGBuilder: Component-Based Colored SVG Generation with Text-Guided Autoregressive Transformers** | Component-based colored SVGs | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1609/aaai.v39i3.32236) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://svgbuilder.github.io) |
| ![arXiv 2026](https://img.shields.io/badge/arXiv-2026-B31B1B?logo=arxiv) **HiVG: Hierarchical SVG Tokenization: Learning Compact Visual Programs for Scalable Vector Graphics Modeling** | Compact segment-level SVG tokens | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2604.05072) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://hy-hivg.github.io/) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/ximinng/HiVG) [![Stars](https://img.shields.io/github/stars/ximinng/HiVG?style=social)](https://github.com/ximinng/HiVG/stargazers) [![Forks](https://img.shields.io/github/forks/ximinng/HiVG?style=social)](https://github.com/ximinng/HiVG/forks) [![Last Commit](https://img.shields.io/github/last-commit/ximinng/HiVG?label=last%20commit)](https://github.com/ximinng/HiVG/commits) [![License](https://img.shields.io/github/license/ximinng/HiVG)](https://github.com/ximinng/HiVG) |

↑ [Back to Index](#quick-index) ↑

### LLM and MLLM SVG Code Generation

| Paper | Type | Links |
| -- | -- | -- |
| ![arXiv 2023](https://img.shields.io/badge/arXiv-2023-B31B1B?logo=arxiv) **Beyond Pixels: Exploring Human-Readable SVG Generation for Simple Images with Vision Language Models** | VLM-generated human-readable SVG | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2311.15543) |
| ![COLM 2024](https://img.shields.io/badge/COLM-2024-34495E) **DiagrammerGPT: Generating Open-Domain, Open-Platform Diagrams via LLM Planning** | LLM planning for diagrams | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2310.12128) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://diagrammergpt.github.io) |
| ![CVPR 2025](https://img.shields.io/badge/CVPR-2025-4C8EDA) **StarVector: Generating Scalable Vector Graphics Code from Images and Text** | Multimodal SVG code generation | [![Paper](https://img.shields.io/badge/Paper-CVF-4479FF)](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://starvector.github.io/) |
| ![CVPR 2025](https://img.shields.io/badge/CVPR-2025-4C8EDA) **Chat2SVG: Vector Graphics Generation with Large Language Models and Image Diffusion Models** | LLM template plus diffusion/optimization | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/CVPR52734.2025.02206) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://chat2svg.github.io/) |
| ![CVPR 2025](https://img.shields.io/badge/CVPR-2025-4C8EDA) **LLM4SVG: Empowering LLMs to Understand and Generate Complex Vector Graphics** | SVG-aware LLM tokenizer and instruction data | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/CVPR52734.2025.01815) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://ximinng.github.io/LLM4SVGProject/) |
| ![NeurIPS 2025](https://img.shields.io/badge/NeurIPS-2025-DC7633) **OmniSVG: A Unified Scalable Vector Graphics Generation Model** | Unified multimodal SVG generation | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2504.06263) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://omnisvg.github.io/) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/OmniSVG/OmniSVG) [![Stars](https://img.shields.io/github/stars/OmniSVG/OmniSVG?style=social)](https://github.com/OmniSVG/OmniSVG/stargazers) [![Forks](https://img.shields.io/github/forks/OmniSVG/OmniSVG?style=social)](https://github.com/OmniSVG/OmniSVG/forks) [![Last Commit](https://img.shields.io/github/last-commit/OmniSVG/OmniSVG?label=last%20commit)](https://github.com/OmniSVG/OmniSVG/commits) [![License](https://img.shields.io/github/license/OmniSVG/OmniSVG)](https://github.com/OmniSVG/OmniSVG) |
| ![ACM MM 2025](https://img.shields.io/badge/ACM%20MM-2025-E67E22) **SVGen: Interpretable Vector Graphics Generation with Large Language Models** | Interpretable text-to-SVG with design plans | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3746027.3755011) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/gitcat-404/SVGen) [![Stars](https://img.shields.io/github/stars/gitcat-404/SVGen?style=social)](https://github.com/gitcat-404/SVGen/stargazers) [![Forks](https://img.shields.io/github/forks/gitcat-404/SVGen?style=social)](https://github.com/gitcat-404/SVGen/forks) [![Last Commit](https://img.shields.io/github/last-commit/gitcat-404/SVGen?label=last%20commit)](https://github.com/gitcat-404/SVGen/commits) [![License](https://img.shields.io/github/license/gitcat-404/SVGen)](https://github.com/gitcat-404/SVGen) |
| ![ACM MM 2025](https://img.shields.io/badge/ACM%20MM-2025-E67E22) **SVGThinker: Instruction-Aligned and Reasoning-Driven Text-to-SVG Generation** | Reasoning-driven SVG code generation | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3746027.3755392) |
| ![ACM MM 2025](https://img.shields.io/badge/ACM%20MM-2025-E67E22) **UniSVG: A Unified Dataset for Vector Graphic Understanding and Generation with Multimodal Large Language Models** | Unified SVG generation and understanding data | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3746027.3758269) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://ryanlijinke.github.io/) |
| ![ICLR 2026](https://img.shields.io/badge/ICLR-2026-1ABC9C) **InternSVG: Towards Unified SVG Tasks with Multimodal Large Language Models** | Unified SVG/SANI MLLM | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2510.11341v4) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://hmwang2002.github.io/release/internsvg/) |

↑ [Back to Index](#quick-index) ↑

### Reasoning, RL, and Long-SVG Modeling

| Paper | Type | Links |
| -- | -- | -- |
| ![arXiv 2025](https://img.shields.io/badge/arXiv-2025-B31B1B?logo=arxiv) **RLRF: Rendering-Aware Reinforcement Learning for Vector Graphics Generation** | Rendering-feedback RL for SVG generation | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2505.20793) |
| ![arXiv 2025](https://img.shields.io/badge/arXiv-2025-B31B1B?logo=arxiv) **Reason-SVG: Hybrid Reward RL for Aha-Moments in Vector Graphics Generation** | Reasoning and hybrid reward RL | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2505.24499) |
| ![NeurIPS 2025](https://img.shields.io/badge/NeurIPS-2025-DC7633) **vHector and HeisenVec: Scalable Vector Graphics Generation Through Large Language Models** | Long-context SVG generation and dataset | [![Paper](https://img.shields.io/badge/Paper-OpenReview-4479FF)](https://openreview.net/forum?id=diYaFg8pqm) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/LeonardoZini/vHector) [![Stars](https://img.shields.io/github/stars/LeonardoZini/vHector?style=social)](https://github.com/LeonardoZini/vHector/stargazers) [![Forks](https://img.shields.io/github/forks/LeonardoZini/vHector?style=social)](https://github.com/LeonardoZini/vHector/forks) [![Last Commit](https://img.shields.io/github/last-commit/LeonardoZini/vHector?label=last%20commit)](https://github.com/LeonardoZini/vHector/commits) [![License](https://img.shields.io/github/license/LeonardoZini/vHector)](https://github.com/LeonardoZini/vHector) |
| ![arXiv 2026](https://img.shields.io/badge/arXiv-2026-B31B1B?logo=arxiv) **Reliable Reasoning in SVG-LLMs via Multi-Task Multi-Reward Reinforcement Learning** | Multi-task multi-reward SVG RL | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2603.16189) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/hmwang2002/CTRL-S) [![Stars](https://img.shields.io/github/stars/hmwang2002/CTRL-S?style=social)](https://github.com/hmwang2002/CTRL-S/stargazers) [![Forks](https://img.shields.io/github/forks/hmwang2002/CTRL-S?style=social)](https://github.com/hmwang2002/CTRL-S/forks) [![Last Commit](https://img.shields.io/github/last-commit/hmwang2002/CTRL-S?label=last%20commit)](https://github.com/hmwang2002/CTRL-S/commits) [![License](https://img.shields.io/github/license/hmwang2002/CTRL-S)](https://github.com/hmwang2002/CTRL-S) |

↑ [Back to Index](#quick-index) ↑

### Scientific Diagrams and Structured Visuals

| Paper | Type | Links |
| -- | -- | -- |
| ![AIED 2025](https://img.shields.io/badge/AIED-2025-34495E) **From Text to Visuals: A Multimodal LLM Framework for Generating Scientific Diagrams** | Math and scientific diagram SVG generation | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1007/978-3-031-98459-4_24) |
| ![OpenReview 2025](https://img.shields.io/badge/OpenReview-2025-6C5CE7) **Towards the Generation of Structured Scientific Vector Graphics with Large Language Models** | Structured scientific charts and graphics | [![Paper](https://img.shields.io/badge/Paper-OpenReview-4479FF)](https://openreview.net/forum?id=aWypD2TAaC) |

↑ [Back to Index](#quick-index) ↑

---

## Hybrid Methods

Hybrid methods are listed separately when a learned model, planning module, VLM/LLM, diffusion model, optimization loop, repair step, or external vectorizer all play essential roles in obtaining the final SVG.

| Paper | Hybrid Components | Links |
| -- | -- | -- |
| ![SIGGRAPH Asia 2021](https://img.shields.io/badge/SIGGRAPH%20Asia-2021-F39C12) **DeepVecFont: Synthesizing High-quality Vector Fonts via Dual-modality Learning** | Raster and vector dual-modality learning | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3478513.3480488) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://yizhiwang96.github.io/deepvecfont/) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/yizhiwang96/deepvecfont) [![Stars](https://img.shields.io/github/stars/yizhiwang96/deepvecfont?style=social)](https://github.com/yizhiwang96/deepvecfont/stargazers) [![Forks](https://img.shields.io/github/forks/yizhiwang96/deepvecfont?style=social)](https://github.com/yizhiwang96/deepvecfont/forks) [![Last Commit](https://img.shields.io/github/last-commit/yizhiwang96/deepvecfont?label=last%20commit)](https://github.com/yizhiwang96/deepvecfont/commits) [![License](https://img.shields.io/github/license/yizhiwang96/deepvecfont)](https://github.com/yizhiwang96/deepvecfont) |
| ![arXiv 2023](https://img.shields.io/badge/arXiv-2023-B31B1B?logo=arxiv) **Beyond Pixels: Exploring Human-Readable SVG Generation for Simple Images with Vision Language Models** | VLM-generated SVG plus rendering feedback | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2311.15543) |
| ![DICTA 2024](https://img.shields.io/badge/DICTA-2024-34495E) **DeepIcon: A Hierarchical Network for Layer-Wise Icon Vectorization** | Hierarchical learned prediction plus vector refinement | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/DICTA63115.2024.00023) |
| ![CVPR 2025](https://img.shields.io/badge/CVPR-2025-4C8EDA) **Chat2SVG: Vector Graphics Generation with Large Language Models and Image Diffusion Models** | LLM semantic template, image diffusion, vector optimization | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/CVPR52734.2025.02206) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://chat2svg.github.io/) |
| ![SIGGRAPH Asia 2025](https://img.shields.io/badge/SIGGRAPH%20Asia-2025-F39C12) **LayerPeeler: Autoregressive Peeling for Layer-wise Image Vectorization** | VLM reasoning, diffusion peeling, external vectorization | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3757377.3763964) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://layerpeeler.github.io/) |
| ![AAAI 2026](https://img.shields.io/badge/AAAI-2026-1ABC9C) **Semantic Document Derendering: SVG Reconstruction via Vision-Language Modeling** | VLM document understanding and SVG reconstruction | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2511.13478) |

↑ [Back to Index](#quick-index) ↑

---

## Datasets

| Dataset | Scale / Tasks | Links |
| -- | -- | -- |
| ![Dataset](https://img.shields.io/badge/Dataset-SVG--Fonts-16A085) **SVG-Fonts** | Approx. 14M glyphs / 220K fonts; font SVG generation, glyph synthesis, style transfer | [![Source](https://img.shields.io/badge/Source-ICCV%202019-4C8EDA)](https://doi.org/10.1109/ICCV.2019.00802) |
| ![Dataset](https://img.shields.io/badge/Dataset-SVG--Icons8-16A085) **SVG-Icons8** | 100K icons; image-to-SVG | [![Source](https://img.shields.io/badge/Source-DeepSVG-DC7633)](https://arxiv.org/abs/2007.11301) |
| ![Dataset](https://img.shields.io/badge/Dataset-FIGR--8--SVG-16A085) **FIGR-8-SVG** | Approx. 1.55M monochrome icons; text-to-SVG, image-to-SVG | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/1901.02199) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/marcdemers/FIGR-8) [![Stars](https://img.shields.io/github/stars/marcdemers/FIGR-8?style=social)](https://github.com/marcdemers/FIGR-8/stargazers) [![Forks](https://img.shields.io/github/forks/marcdemers/FIGR-8?style=social)](https://github.com/marcdemers/FIGR-8/forks) [![Last Commit](https://img.shields.io/github/last-commit/marcdemers/FIGR-8?label=last%20commit)](https://github.com/marcdemers/FIGR-8/commits) [![License](https://img.shields.io/github/license/marcdemers/FIGR-8)](https://github.com/marcdemers/FIGR-8) |
| ![Dataset](https://img.shields.io/badge/Dataset-ColorSVG--100K-16A085) **ColorSVG-100K** | 100K SVGs; text-to-SVG | [![Source](https://img.shields.io/badge/Source-SVGBuilder-1ABC9C)](https://doi.org/10.1609/aaai.v39i3.32236) |
| ![Dataset](https://img.shields.io/badge/Dataset-SVGX--SFT--1M-16A085) **SVGX-SFT-1M** | Approx. 580K instruction samples; generation and understanding | [![Source](https://img.shields.io/badge/Source-LLM4SVG-4C8EDA)](https://doi.org/10.1109/CVPR52734.2025.01815) |
| ![Dataset](https://img.shields.io/badge/Dataset-SVG--Stack-16A085) **SVG-Stack** | 2.1M SVGs; image-to-SVG, text-to-SVG, diagram generation | [![Source](https://img.shields.io/badge/Source-StarVector-4C8EDA)](https://starvector.github.io/) |
| ![Dataset](https://img.shields.io/badge/Dataset-MMSVG--2M-16A085) **MMSVG-2M** | 2M SVGs; multimodal and character-reference SVG generation | [![Source](https://img.shields.io/badge/Source-OmniSVG-DC7633)](https://github.com/OmniSVG/OmniSVG) |
| ![Dataset](https://img.shields.io/badge/Dataset-SVG--1M-16A085) **SVG-1M** | Approx. 1M text-SVG pairs and 66K CoT samples | [![Source](https://img.shields.io/badge/Source-SVGen-E67E22)](https://github.com/gitcat-404/SVGen) |
| ![Dataset](https://img.shields.io/badge/Dataset-UniSVG-16A085) **UniSVG** | 525K data items; generation and understanding | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1145/3746027.3758269) |
| ![Dataset](https://img.shields.io/badge/Dataset-HeisenVec-16A085) **HeisenVec** | 2.2M SVGs; long-context text-to-SVG | [![OpenReview](https://img.shields.io/badge/Paper-OpenReview-4479FF)](https://openreview.net/forum?id=diYaFg8pqm) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/LeonardoZini/vHector) [![Stars](https://img.shields.io/github/stars/LeonardoZini/vHector?style=social)](https://github.com/LeonardoZini/vHector/stargazers) [![Forks](https://img.shields.io/github/forks/LeonardoZini/vHector?style=social)](https://github.com/LeonardoZini/vHector/forks) [![Last Commit](https://img.shields.io/github/last-commit/LeonardoZini/vHector?label=last%20commit)](https://github.com/LeonardoZini/vHector/commits) [![License](https://img.shields.io/github/license/LeonardoZini/vHector)](https://github.com/LeonardoZini/vHector) |
| ![Dataset](https://img.shields.io/badge/Dataset-SAgoge-16A085) **SAgoge** | Approx. 16M training samples; SVG/SANI understanding, editing, generation, animation | [![Source](https://img.shields.io/badge/Source-InternSVG-1ABC9C)](https://hmwang2002.github.io/release/internsvg/) |
| ![Dataset](https://img.shields.io/badge/Dataset-SVG--Sophia-16A085) **SVG-Sophia** | Approx. 146K samples; reasoning, correction, refinement | [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/hmwang2002/CTRL-S) [![Stars](https://img.shields.io/github/stars/hmwang2002/CTRL-S?style=social)](https://github.com/hmwang2002/CTRL-S/stargazers) [![Forks](https://img.shields.io/github/forks/hmwang2002/CTRL-S?style=social)](https://github.com/hmwang2002/CTRL-S/forks) [![Last Commit](https://img.shields.io/github/last-commit/hmwang2002/CTRL-S?label=last%20commit)](https://github.com/hmwang2002/CTRL-S/commits) [![License](https://img.shields.io/github/license/hmwang2002/CTRL-S)](https://github.com/hmwang2002/CTRL-S) |

↑ [Back to Index](#quick-index) ↑

---

## Benchmarks and Evaluation

| Benchmark / Paper | Evaluation Focus | Links |
| -- | -- | -- |
| ![arXiv 2023](https://img.shields.io/badge/arXiv-2023-B31B1B?logo=arxiv) **Leveraging Large Language Models for Scalable Vector Graphics-Driven Image Understanding** | SVG as LLM-readable visual representation | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2306.06094) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/mu-cai/svg-llm) [![Stars](https://img.shields.io/github/stars/mu-cai/svg-llm?style=social)](https://github.com/mu-cai/svg-llm/stargazers) [![Forks](https://img.shields.io/github/forks/mu-cai/svg-llm?style=social)](https://github.com/mu-cai/svg-llm/forks) [![Last Commit](https://img.shields.io/github/last-commit/mu-cai/svg-llm?label=last%20commit)](https://github.com/mu-cai/svg-llm/commits) [![License](https://img.shields.io/github/license/mu-cai/svg-llm)](https://github.com/mu-cai/svg-llm) |
| ![EMNLP 2024](https://img.shields.io/badge/EMNLP-2024-8E44AD) **VGBench: Evaluating Large Language Models on Vector Graphics Understanding and Generation** | SVG, TikZ, and Graphviz understanding/generation | [![Paper](https://img.shields.io/badge/Paper-ACL-4479FF)](https://aclanthology.org/2024.emnlp-main.213/) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://vgbench.github.io/) |
| ![VIS 2024](https://img.shields.io/badge/IEEE%20VIS-2024-2C7FB8) **Exploring the Capability of LLMs in Performing Low-Level Visual Analytic Tasks on SVG Data Visualizations** | Low-level analytic tasks over SVG charts | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/VIS55277.2024.00033) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/lebretou/SVG_taxonomy) [![Stars](https://img.shields.io/github/stars/lebretou/SVG_taxonomy?style=social)](https://github.com/lebretou/SVG_taxonomy/stargazers) [![Forks](https://img.shields.io/github/forks/lebretou/SVG_taxonomy?style=social)](https://github.com/lebretou/SVG_taxonomy/forks) [![Last Commit](https://img.shields.io/github/last-commit/lebretou/SVG_taxonomy?label=last%20commit)](https://github.com/lebretou/SVG_taxonomy/commits) [![License](https://img.shields.io/github/license/lebretou/SVG_taxonomy)](https://github.com/lebretou/SVG_taxonomy) |
| ![CVPRW 2024](https://img.shields.io/badge/CVPRW-2024-4C8EDA) **SVGEditBench: A Benchmark Dataset for Quantitative Assessment of LLM's SVG Editing Capabilities** | Programmatic SVG editing evaluation | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2404.13710) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/mti-lab/SVGEditBench) [![Stars](https://img.shields.io/github/stars/mti-lab/SVGEditBench?style=social)](https://github.com/mti-lab/SVGEditBench/stargazers) [![Forks](https://img.shields.io/github/forks/mti-lab/SVGEditBench?style=social)](https://github.com/mti-lab/SVGEditBench/forks) [![Last Commit](https://img.shields.io/github/last-commit/mti-lab/SVGEditBench?label=last%20commit)](https://github.com/mti-lab/SVGEditBench/commits) [![License](https://img.shields.io/github/license/mti-lab/SVGEditBench)](https://github.com/mti-lab/SVGEditBench) |
| ![ICLR 2025](https://img.shields.io/badge/ICLR-2025-1ABC9C) **Can Large Language Models Understand Symbolic Graphics Programs?** | Symbolic graphics program understanding | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2408.08313) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://sgp-bench.github.io/) |
| ![CVPR 2025](https://img.shields.io/badge/CVPR-2025-4C8EDA) **SVG-Bench** | Image-to-SVG, text-to-SVG, and diagram generation | [![Source](https://img.shields.io/badge/Source-StarVector-4C8EDA)](https://starvector.github.io/) |
| ![arXiv 2025](https://img.shields.io/badge/arXiv-2025-B31B1B?logo=arxiv) **SVGEditBench V2: A Benchmark for Instruction-based SVG Editing** | Natural-language SVG editing triplets | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2502.19453) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/mti-lab/SVGEditBenchv2) [![Stars](https://img.shields.io/github/stars/mti-lab/SVGEditBenchv2?style=social)](https://github.com/mti-lab/SVGEditBenchv2/stargazers) [![Forks](https://img.shields.io/github/forks/mti-lab/SVGEditBenchv2?style=social)](https://github.com/mti-lab/SVGEditBenchv2/forks) [![Last Commit](https://img.shields.io/github/last-commit/mti-lab/SVGEditBenchv2?label=last%20commit)](https://github.com/mti-lab/SVGEditBenchv2/commits) [![License](https://img.shields.io/github/license/mti-lab/SVGEditBenchv2)](https://github.com/mti-lab/SVGEditBenchv2) |
| ![NeurIPS 2025](https://img.shields.io/badge/NeurIPS-2025-DC7633) **MMSVG-Bench** | Multimodal SVG generation under text, image, and character-reference conditions | [![Source](https://img.shields.io/badge/Source-OmniSVG-DC7633)](https://github.com/OmniSVG/OmniSVG) |
| ![ICIAP 2025](https://img.shields.io/badge/ICIAP-2025-34495E) **SVGauge: Towards Human-Aligned Evaluation for SVG Generation** | Human-aligned SVG generation evaluation | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1007/978-3-032-10185-3_15) |
| ![arXiv 2025](https://img.shields.io/badge/arXiv-2025-B31B1B?logo=arxiv) **SVGenius: Benchmarking LLMs in SVG Understanding, Editing and Generation** | Real-world SVG understanding, editing, and generation | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2506.03139) [![Project](https://img.shields.io/badge/Project-Page-9B59B6)](https://zju-real.github.io/SVGenius) |
| ![ICLR 2026](https://img.shields.io/badge/ICLR-2026-1ABC9C) **SArena** | Unified SVG understanding, editing, static generation, and animation | [![Source](https://img.shields.io/badge/Source-InternSVG-1ABC9C)](https://hmwang2002.github.io/release/internsvg/) |
| ![arXiv 2026](https://img.shields.io/badge/arXiv-2026-B31B1B?logo=arxiv) **WildSVG: Towards Reliable SVG Generation Under Real-Word Conditions** | SVG recovery from cluttered real-world scenes | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2602.21416) |
| ![arXiv 2026](https://img.shields.io/badge/arXiv-2026-B31B1B?logo=arxiv) **VectorGym: A Multitask Benchmark for SVG Code Generation, Sketching, and Editing** | Multitask design-workflow SVG code ability | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2603.29852) |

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

| Paper | Role | Links |
| -- | -- | -- |
| ![TVCG 2024](https://img.shields.io/badge/TVCG-2024-2C7FB8) **A Survey of Smooth Vector Graphics: Recent Advances in Representation, Creation, Rasterization and Image Vectorization** | Graphics-oriented survey on smooth vector graphics | [![Paper](https://img.shields.io/badge/Paper-DOI-4479FF)](https://doi.org/10.1109/TVCG.2022.3220575) |
| ![WACV 2025](https://img.shields.io/badge/WACV-2025-4C8EDA) **An Investigation on LLMs' Visual Understanding Ability using SVG for Image-Text Bridging** | SVG-driven image understanding with LLMs | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2306.06094) [![Code](https://img.shields.io/badge/Code-GitHub-181717?logo=github)](https://github.com/mu-cai/svg-llm) [![Stars](https://img.shields.io/github/stars/mu-cai/svg-llm?style=social)](https://github.com/mu-cai/svg-llm/stargazers) [![Forks](https://img.shields.io/github/forks/mu-cai/svg-llm?style=social)](https://github.com/mu-cai/svg-llm/forks) [![Last Commit](https://img.shields.io/github/last-commit/mu-cai/svg-llm?label=last%20commit)](https://github.com/mu-cai/svg-llm/commits) [![License](https://img.shields.io/github/license/mu-cai/svg-llm)](https://github.com/mu-cai/svg-llm) |
| ![TMLR 2025](https://img.shields.io/badge/TMLR-2025-34495E) **Visually Descriptive Language Model for Vector Graphics Reasoning** | Language descriptions for vector-graphics reasoning | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2404.06479) |
| ![arXiv 2025](https://img.shields.io/badge/arXiv-2025-B31B1B?logo=arxiv) **Leveraging Large Language Models For Scalable Vector Graphics Processing: A Review** | Review of LLM-based SVG processing | [![Paper](https://img.shields.io/badge/Paper-arXiv-B31B1B?logo=arxiv)](https://arxiv.org/abs/2503.04983) |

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
