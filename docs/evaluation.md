# Datasets, benchmarks, metrics and reported results

## Datasets and Evaluation

**Datasets.** SVG data have expanded from domain-specific corpora of fonts and icons to million-scale multimodal resources pairing SVG code with text descriptions, raster renderings, or task instructions. These datasets increasingly cover colored illustrations, characters, diagrams, documents, and animations, supporting tasks such as text-to-SVG, image-to-SVG, SVG understanding, and editing. However, scale does not directly provide supervision for structure and editability. Many recent collections rely on web-mined SVGs, automatically generated captions, or reformulated instruction data, while object-, layer-, and component-level annotations remain scarce. The underlying files also vary substantially in validity, compactness, semantic organization, and geometric quality.

**Benchmarks.** Recent benchmarks have broadened from visual generation to SVG editing, understanding, animation, and real-world extraction. Nevertheless, semantic structure and practical editability remain weakly and inconsistently assessed. Most benchmarks provide limited evidence about whether SVG elements form meaningful groups, whether individual components can be selected and modified independently, or whether an edit remains localized without damaging unrelated content.

**Metrics.** Existing metrics primarily measure raster-level visual fidelity, text alignment, aesthetics, generation efficiency, renderability, and source compactness. These dimensions are useful but insufficient for determining whether an SVG is structurally meaningful and practically editable. A comprehensive evaluation should therefore distinguish visual fidelity, syntactic and geometric validity, structuredness, and editability rather than collapsing them into a single notion of output quality. Representative datasets, benchmarks, and metrics are summarized in [the evaluation guide](evaluation.md).

## Datasets

| Dataset | Scale | Supported Tasks | Dataset Characteristics |
| --- | --- | --- | --- |
| SVG-Fonts [Lopes2019LearnedRepresentationScalable (2019)](https://doi.org/10.1109/iccv.2019.00802) | approximately 14M glyphs; approximately 220K fonts | Font SVG generation, glyph synthesis, font style transfer | A large glyph corpus derived from font files and normalized into SVG command sequences with character labels. |
| VectorFont [zhou-etal-2026-vector (2026)](https://aclanthology.org/2026.acl-long.511/) | more than 10M hierarchically annotated glyphs | Font SVG generation, controllable typography | A large SVG-font corpus paired with structured typographic style descriptions for linguistically controlled glyph generation. |
| SVG-Icons8 [deepsvg (2020)](https://proceedings.neurips.cc/paper/2020/hash/bcf9d6bd14a2095866ce8c950b702341-Abstract.html) | 100K icons | Image-to-SVG | A curated icon corpus with relatively consistent visual style and path-based SVG structure. |
| FIGR-8-SVG [figr (2019)](https://arxiv.org/abs/1901.02199) | approximately 1.55M monochrome icons | Text-to-SVG, Image-to-SVG | A large monochrome icon dataset with keyword annotations and many fine-grained semantic classes. |
| ColorSVG-100K [svgbuilder (2025)](https://doi.org/10.1609/aaai.v39i3.32236) | 100K SVGs | Text-to-SVG | A colored SVG corpus designed for text-guided colored SVG generation. |
| SVGX-SFT-1M [llm4svg (2025)](https://doi.org/10.1109/cvpr52734.2025.01815) | approximately 580K instruction samples | Text-to-SVG, Image-to-SVG, SVG understanding | An instruction-tuning dataset derived from SVG examples. It reformats SVG resources into task-specific instruction-response pairs for generation, understanding, and multimodal supervision. |
| SVG-Stack [starvector (2025)](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) | 2.1M SVGs | Image-to-SVG, Text-to-SVG, diagram generation | A large-scale in-the-wild corpus collected from web SVG code. It includes paired raster renderings and synthetic captions for multimodal SVG modeling. |
| MMSVG-2M [omnisvg (2025)](https://doi.org/10.52202/085713-3791) | 2M SVGs | Text-to-SVG, Image-to-SVG, character-reference SVG generation | A multimodal SVG corpus spanning icons, illustrations, and character-style SVGs. It provides paired images and captions for multimodal generation settings. |
| SVG-1M [svgen (2025)](https://doi.org/10.1145/3746027.3755011) | approximately 1M text-SVG pairs; approximately 66k CoT samples | Text-to-SVG | A large icon-oriented text-to-SVG dataset collected from Iconfont and normalized into path-only SVG code. It includes a subset with step-by-step design descriptions and supports both direct supervision and intermediate planning-style supervision. |
| UniSVG [unisvg (2025)](https://doi.org/10.1145/3746027.3758269) | 525K data items | Text-to-SVG, Image-to-SVG, SVG understanding | A unified SVG dataset for MLLM training and evaluation that jointly supports text-to-SVG, image-to-SVG, and SVG understanding. |
| HeisenVec [vhector (2025)](https://openreview.net/forum?id=diYaFg8pqm) | 2.2M SVGs | Text-to-SVG | A standardized large-scale SVG corpus built with multiple automatically generated captions per sample. It includes long and structurally complex SVG sequences, suitable for studying long-context text-to-SVG modeling. |
| SAgoge [internsvg (2026)](https://openreview.net/forum?id=YxqnNNs3sf) | approximately 16M training samples | SVG understanding, SVG editing, Text-to-SVG, Image-to-SVG, Text-to-SANI, Video-to-SANI | A large-scale multimodal SVG/SANI training corpus spanning icons, illustrations, chemical structures, and animations, organized as instruction data for SVG understanding, editing, and generation. |
| SVG-Sophia [ctrl-s (2026)](https://doi.org/10.1007/978-3-032-37271-0_36) | approximately 146k samples | Text-to-SVG, Image-to-SVG, SVG refinement | A reasoning-oriented SVG dataset with intermediate supervision, correction signals, and code-refinement targets for SVG generation. |

## Benchmarks

| Benchmarks | Evaluation focus |
| --- | --- |
| [Cai2023LeveragingLargeLanguage (2025)](https://openaccess.thecvf.com/content/WACV2025/papers/Cai_An_Investigation_on_LLMs_Visual_Understanding_Ability_using_SVG_for_WACV_2025_paper.pdf) | Probes whether SVG can serve as an LLM-readable visual representation, using code-only QA and simple transformations to test visual semantics from structured markup rather than pixels. |
| VGBench [vgbench (2024)](https://aclanthology.org/2024.emnlp-main.213/) | Benchmarks vector-graphics understanding and generation across SVG, TikZ, and Graphviz, separating VGQA from text-to-vector generation and exposing format-dependent difficulty, especially for low-level SVG. |
| [Xu2024ExploringCapabilityLLMs (2024)](https://doi.org/10.1109/vis55277.2024.00033) | Tests zero-shot LLM analysis of SVG charts without the underlying data table, centering on whether models can recover values and perform low-level visualization tasks from markup. |
| SVGEditBench [svgeditbench (2024)](https://doi.org/10.48550/arxiv.2404.13710) | Evaluates code-only SVG editing on Twemoji through six automatically verifiable operations, diagnosing instruction following, SVG validity, and local attribute or geometric edits via rendered MSE. |
| SGP-Bench [sgpbench (2025)](https://arxiv.org/abs/2408.08313) | Tests whether LLMs can infer the visual scene generated by symbolic graphics programs, measuring semantic QA and consistency without giving the rendered image. |
| SVGEditBench V2 [svgeditbenchv2 (2025)](https://doi.org/10.48550/arxiv.2502.19453) | Moves SVG editing from fixed operations to natural-language edit triplets, requiring semantic target localization, preservation of unchanged regions, and valid renderable output. |
| SVG-Bench [starvector (2025)](https://openaccess.thecvf.com/content/CVPR2025/html/Rodriguez_StarVector_Generating_Scalable_Vector_Graphics_Code_from_Images_and_Text_CVPR_2025_paper.html) | Unifies image-to-SVG, text-to-SVG, and diagram generation, rewarding primitive-aware, compact, renderable SVG code rather than path-only pixel fitting. |
| MMSVG-Bench [omnisvg (2025)](https://doi.org/10.52202/085713-3791) | Evaluates multimodal SVG generation under text, image, and character-reference conditions on complex colored icons, illustrations, and characters, stressing long-sequence generation and semantic/visual alignment. |
| SVGenius [svgenius (2025)](https://doi.org/10.1145/3746027.3758287) | Provides a real-world SVG processing benchmark across understanding, editing, and generation, with complexity stratification that reveals performance degradation on structurally complex SVGs. |
| SArena [internsvg (2026)](https://openreview.net/forum?id=YxqnNNs3sf) | Unifies SVG understanding, editing, static generation, and animation across icons, illustrations, chemistry, and SANI, using renderability-aware scoring to penalize invalid outputs. |
| WildSVG [wildsvg (2026)](https://doi.org/10.48550/arxiv.2602.21416) | Evaluates whether models can recover only a prompted logo, icon, or pictogram from cluttered scenes, stressing grounding, background suppression, and vector recovery under visual nuisances. |
| VectorGym [vectorgym (2026)](https://doi.org/10.48550/arxiv.2603.29852) | Builds a multitask benchmark from in-the-wild SVGs and expert annotations, covering Sketch2SVG, SVG editing, Text2SVG, and SVG-code captioning for design workflows. |

## Metrics

| Aspect | Representative metrics |
| --- | --- |
| Visual fidelity | MSE, PSNR, SSIM, LPIPS, DINOScore, FID |
| Text alignment | CLIPScore, FID-CLIP |
| Aesthetics | HPS, HPSv2, Aesthetic Score |
| Generation efficiency | Generation time, optimization steps, context length, file size |
| SVG-specific properties | Valid render rate, token length, path count |

## Reported benchmark results

These numbers reproduce the manuscript's selected results from [StarVector](https://arxiv.org/abs/2312.11556) (SVG-Stack) and [InternSVG](https://arxiv.org/abs/2510.11341) (SArena). They are not new experiments, exhaustive leaderboards, or comparable across protocols. The new method audit does not independently reproduce these measurements.

### SVG-Stack: image-to-SVG

| Method | DINO ↑ | LPIPS ↓ | SSIM ↑ | MSE ↓ | Tokens |
| --- | --- | --- | --- | --- | --- |
| AutoTrace | 0.942 | 0.063 | 0.930 | 0.009 | 59.1k |
| Potrace | 0.898 | 0.139 | 0.856 | 0.036 | 7.5k |
| VTracer | 0.954 | 0.062 | 0.883 | 0.010 | 9.7k |
| Im2Vec | 0.692 | 0.291 | 0.765 | 0.181 | 4.3k |
| LIVE | 0.934 | 0.059 | **0.953** | **0.003** | 18.3k |
| DiffVG | 0.810 | 0.156 | 0.856 | 0.019 | 19.7k |
| StarVector-1B | 0.926 | 0.149 | 0.840 | 0.078 | 3.7k |
| StarVector-8B | **0.966** | **0.058** | 0.947 | 0.026 | 5.3k |

### SArena: *Text-to-SVG*

| Model or method | FID ↓ | FID-C ↓ | CLIP-T2I ↑ | CLIP-I2I ↑ | Tokens |
| --- | --- | --- | --- | --- | --- |
| IconShop | 32.288 | 17.919 | 20.894 | 70.922 | 1.5k |
| VectorFusion | 16.594 | 17.394 | **22.992** | 70.308 | 33k |
| SVGDreamer | 26.612 | 33.312 | 20.329 | 69.975 | 132k |
| LLM4SVG 7B | 21.939 | 8.611 | 19.458 | 70.726 | 705 |
| OmniSVG 3B | 28.292 | 11.318 | 21.679 | 74.831 | 1.7k |
| InternSVG 8B | **8.715** | **1.876** | 23.916 | **80.911** | 1.0k |

### SArena: *Image-to-SVG*

| Model or method | DINO ↑ | SSIM ↑ | LPIPS ↓ | PSNR ↑ | Tokens |
| --- | --- | --- | --- | --- | --- |
| DiffVG | 0.869 | 0.927 | 0.097 | 23.614 | 17k |
| LIVE | 0.973 | 0.986 | 0.024 | 35.419 | 18k |
| VTracer | 0.966 | 0.875 | 0.054 | 21.748 | 4.4k |
| StarVector 8B | 0.871 | 0.623 | 0.206 | 13.595 | 951 |
| LLM4SVG 7B | 0.748 | 0.472 | 0.409 | 5.375 | 485 |
| OmniSVG 3B | 0.894 | 0.756 | 0.186 | 12.669 | 2.4k |
| InternSVG 8B | **0.949** | **0.811** | **0.127** | **18.226** | 1.3k |

