# Evaluation — Mapline

**Notebook:** `Notebooks/Evaluation.ipynb`  
**CRISP-DM phase:** Evaluation  
**Project:** Mapline — Discovering research topics in AI papers from arXiv abstracts  
**Owner:** Shared  
**Depends on:** All outputs from `Pre-Processing.ipynb` and `Modeling.ipynb`

---

## 1. Notebook Objective

Consolidate all modeling results into validated metrics, named topics, and publication-ready figures. Implements **Mapline Plan.md §8 (validation layers)**, **§13 (experimental design)**, **§14 (deliverables and figures)**, and **Business Understanding §5 (Success criteria)**.

---

## 2. Input Artifacts

| Artifact | Path | Description |
|---|---|---|
| Cluster labels | From Modeling.ipynb | K-means, AGNES, DBSCAN, HDBSCAN labels |
| Distance matrices | From Modeling.ipynb | Cosine, Euclidean, Jaccard matrices |
| Topic centroids | From Modeling.ipynb | K-means centroids |
| Association rules | From Modeling.ipynb | FP-Growth rules with lift, leverage |
| Topic Spread scores | From Modeling.ipynb | Per-itemset entropy over clusters |
| Topic graph edges | From Modeling.ipynb | Geometry + association graph edges |
| k-NN predictions | From Modeling.ipynb | Predicted vs true categories |
| Cleaned working sample | `Data/Processed/working_clean.csv` | Titles, categories, dates, `clean_text` |

---

## 3. Output Artifacts

| Artifact | Path | Description |
|---|---|---|
| Validation results table | `Data/Processed/evaluation_results.csv` | All metrics per configuration (grid results) |
| Topic cards | `Data/Processed/topic_cards.csv` | Per-topic: name, size, top terms, medoid titles, category mix |
| 2D topic map | `Data/Maps/topic_map.html` | Interactive UMAP/Plotly map colored by cluster |
| Topic names | `Data/Processed/topic_names.csv` | Manual names for each cluster |
| Final figures | `Data/Maps/*.png` | All report figures (F1–F12) |
| Evaluation summary | `Data/Processed/evaluation_summary.md` | Markdown summary of findings vs hypotheses |

---

## 4. Cell-by-Cell Breakdown

| Cell | Purpose | Output type |
|---|---|---|
| 1 | Setup & config: imports, theme, load all modeling outputs | Code |
| 2 | Validation grid results: internal, external, stability, semantic metrics per configuration | Code + results table (F4) |
| 3 | Best configuration selection: compare K-means vs AGNES vs DBSCAN vs HDBSCAN | Code + comparison plots |
| 4 | Topic naming: top TF-IDF terms per cluster, medoid titles, top closed itemsets | Code + topic cards table |
| 5 | External validation vs official categories: purity, ARI, NMI, confusion matrix | Code + confusion matrix heatmap |
| 6 | Human gold sample (optional): 300 abstracts labeled by both team members, Cohen's kappa | Code + agreement stats |
| 7 | Topic map: 2D UMAP projection colored by cluster, interactive hover with titles | Code + HTML map (F5) |
| 8 | Topic hierarchy: dendrogram + cluster distance heatmap | Code + plots (F6) |
| 9 | Association rules summary: top rules by lift, Topic Spread classification, bubble plot | Code + bubble plot (F8) |
| 10 | Topic graph: geometry + association graph side by side | Code + network plot (F9) |
| 11 | Hypothesis testing: H1–H4 vs observed results | Code + summary table |
| 12 | Final figures export: save all figures to `Data/Maps/` | Code + file listing |

---

## 5. Key Methods and Parameters

### Hypotheses to test (Plan §13)

| Hypothesis | Statement | Evaluation method |
|---|---|---|
| H1 | SBERT + cosine gives best external agreement and coherence; TF-IDF gives most interpretable labels | Compare NMI, ARI, NPMI across representations |
| H2 | HDBSCAN gives tighter topics but labels large share as noise | Compare silhouette vs noise share |
| H3 | Bridge concepts exist and are more cross-listed than topic signatures | Compare category diversity of high-spread vs low-spread itemsets |
| H4 | Emerging patterns concentrate in a few rising topics | Mann-Kendall trend test on topic shares per year |

### Figure mapping (Plan §14)

| # | Figure/table | Content |
|---|---|---|
| F1 | Pipeline diagram | Section 4 of Plan |
| F2 | Distance concentration plot | Relative contrast vs dimension |
| F3 | Neighbor quality bars | Precision@10 per representation and distance |
| F4 | Grid results table | All validation metrics per configuration |
| F5 | Interactive UMAP map | Papers colored by topic, hover shows title |
| F6 | Dendrogram + cluster distance heatmap | Topic hierarchy and proximity |
| F7 | Topic cards | Top terms, medoid titles, top itemsets, category mix |
| F8 | Rule bubble plot | Support vs lift, color = Topic Spread |
| F9 | Topic graph | Geometry + association graphs side by side |
| F10 | Stream plot | Topic shares per year |
| F11 | Emerging pattern bars | Top itemsets by growth rate |
| F12 | Outlier case studies | Table of titles with scores |

---

## 6. Dependencies

| Package | Purpose |
|---|---|
| `scikit-learn` | Metrics, confusion matrix, UMAP |
| `scipy.stats` | Mann-Kendall, Mantel test |
| `numpy` | Arrays |
| `pandas` | DataFrames |
| `matplotlib` | Plots styled with `Dark.mplstyle` |
| `plotly` | Interactive topic map (HTML) |
| `networkx` (optional) | Topic graph |

---

## 7. Alignment with Mapline Plan.md

| Plan.md section | Covered in this notebook |
|---|---|
| §8 Validation layers | Cells 2–5 |
| §13 Experimental design (hypotheses, baselines) | Cells 2, 11 |
| §14 Deliverables and figures (F1–F12) | Cells 7–12 |
| §15 Implementation skeleton | Cells 2–12 |
| §20 Report and presentation outline | All cells feed report sections 4–6 |

---

## 8. Next Steps / Downstream Consumers

- **Report:** All figures (F1–F12) and topic cards feed the 10–15 page CRISP-DM report.
- **Presentation:** Key figures (F5 topic map, F8 bubble plot, F10 stream plot) feed the 10-slide deck.
- **Deployment:** Topic table and map are the core deliverables; dashboard is optional extension.
