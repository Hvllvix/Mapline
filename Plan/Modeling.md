# Modeling — Mapline

**Notebook:** `Notebooks/Modeling.ipynb`  
**CRISP-DM phase:** Modelling  
**Project:** Mapline — Discovering research topics in AI papers from arXiv abstracts  
**Owner:** Shared (Wafae: distances + K-means; Colleague: AGNES, DBSCAN, Apriori; Together: k-NN)  
**Depends on:** `Data/Processed/tfidf_working.npz`, `tfidf_dev.npz`, `tfidf_vectorizer.joblib`, `working_clean.csv`

---

## 1. Notebook Objective

Run the full experimental grid of representations, distances, and clustering algorithms on the preprocessed TF-IDF corpus, plus association-rule mining and k-NN validation. Implements **Mapline Plan.md §7–§9 (Pillars A–C)** and **§13 (Experimental design)**.

---

## 2. Input Artifacts

| Artifact | Path | Description |
|---|---|---|
| TF-IDF matrix (working) | `Data/Processed/tfidf_working.npz` | Sparse document-term matrix, ~100k docs |
| TF-IDF matrix (dev) | `Data/Processed/tfidf_dev.npz` | Sparse document-term matrix, 20k docs |
| Fitted vectorizer | `Data/Processed/tfidf_vectorizer.joblib` | Vocabulary and idf for feature names |
| Cleaned working sample | `Data/Processed/working_clean.csv` | Titles, categories, dates, `clean_text` |
| Cleaned dev sample | `Data/Processed/dev_clean.csv` | Titles, categories, dates, `clean_text` |

---

## 3. Output Artifacts

| Artifact | Path | Description | Consumed by |
|---|---|---|---|
| Cluster labels (per algorithm) | In-memory / saved | K-means, AGNES, DBSCAN, HDBSCAN labels | Evaluation |
| Distance matrices | In-memory | Cosine, Euclidean, Jaccard matrices | Evaluation, Topic graph |
| Topic centroids | In-memory | K-means centroids for topic naming | Evaluation |
| Association rules | Saved (CSV) | FP-Growth rules with lift, leverage, conviction | Evaluation |
| Topic Spread scores | Saved (CSV) | Per-itemset spread across clusters | Evaluation |
| Topic graph edges | Saved (CSV) | Geometry and association graph edges | Evaluation |
| k-NN predictions | In-memory | Predicted categories vs true categories | Evaluation |

---

## 4. Cell-by-Cell Breakdown

| Cell | Purpose | Output type |
|---|---|---|
| 1 | Setup & config: imports, theme, load artifacts | Code |
| 2 | Representations: TF-IDF → LSA (TruncatedSVD 150 + Normalizer), optionally SBERT | Code + explained variance plot |
| 3 | Distance study: cosine, Euclidean, Jaccard; distance concentration + neighbor quality (precision@10) | Code + bar plots |
| 4 | Clustering grid: K-means (k sweep), AGNES (two-level), HDBSCAN, NMF | Code + silhouette / Davies-Bouldin table |
| 5 | Validation layers: internal (silhouette, DB), stability (subsample ARI), external (NMI, ARI vs primary_cat) | Code + comparison table |
| 6 | Association rules: FP-Growth on keyphrase transactions, closed itemsets, lift/leverage/conviction filters | Code + rule table + bubble plot |
| 7 | Topic Spread: per-itemset entropy over clusters, bridge vs signature classification | Code + spread histogram |
| 8 | Topic graph: geometry graph (centroid cosine) + association graph (rule lift between topics) | Code + network plot |
| 9 | Cross-view agreement: Mantel test between geometry and association distance matrices | Code + correlation result |
| 10 | k-NN validation: predict primary category from nearest neighbours, accuracy + confusion matrix | Code + confusion matrix heatmap |

---

## 5. Key Methods and Parameters

### Clustering algorithms

| Algorithm | Space | Role | Notes |
|---|---|---|---|
| K-Means (mini batch) | LSA, SBERT | Main partitioning | Scales to full data |
| Two-level hierarchical | Micro clusters (200) → Ward/average | Hierarchy of topics | Dendrogram |
| HDBSCAN | UMAP-reduced (~10 dims) | Density-based, noise detection | No k needed |
| NMF | TF-IDF | Soft topic baseline | Comparison point |

### Clustering parameter grid

| Parameter | Values |
|---|---|
| n_clusters (macro) | 15, 20, 25, 30, 35, 40 |
| n_clusters (micro) | 200 |
| Distance | Cosine, Euclidean, Jaccard |
| Representation | TF-IDF, LSA, SBERT |

### Association rules (FP-Growth)

| Parameter | Starting value | Reason |
|---|---|---|
| Minimum support | 0.002 (200/100k) | Keeps patterns meaningful |
| Maximum itemset length | 4 | Readability and speed |
| Minimum confidence | 0.5 | Reliable rules |
| Minimum lift | 1.5 | Remove accidental co-occurrence |

**Metrics:** support, confidence, lift, leverage, conviction. Closed itemsets mined to remove redundant sub-patterns.

### Validation layers

| Layer | Metric | What it tells us |
|---|---|---|
| Internal | Silhouette, Davies-Bouldin, Calinski-Harabasz | Compactness and separation |
| Stability | Mean ARI over 20 runs on 80% subsamples | Topic reproducibility |
| External | NMI, ARI, homogeneity, completeness vs primary category | Agreement with weak labels |
| Semantic | NPMI coherence of top 10 terms per topic | Human interpretability |

---

## 6. Dependencies

| Package | Purpose |
|---|---|
| `scikit-learn` | Clustering, LSA, k-NN, metrics |
| `scipy.sparse` | Sparse matrix ops |
| `numpy` | Arrays |
| `pandas` | DataFrames |
| `mlxtend` | FP-Growth, association rules |
| `matplotlib` | Plots styled with `Dark.mplstyle` |
| `scipy.stats` | Mantel test |
| `networkx` (optional) | Topic graph |

---

## 7. Alignment with Mapline Plan.md

| Plan.md section | Covered in this notebook |
|---|---|
| §7 Pillar A (representations, distances) | Cells 2–3 |
| §8 Pillar B (clustering, validation) | Cells 4–5 |
| §9 Pillar C (association rules) | Cells 6–7 |
| §10 Pillar D (Topic Spread, topic graph, Mantel) | Cells 7–9 |
| §13 Experimental design (grid, baselines, ablations) | Cells 4–5 |
| §15 Implementation skeleton (code patterns) | Cells 2–10 |

---

## 8. Next Steps / Downstream Consumers

- **Evaluation.ipynb** consumes all modeling outputs for final metrics, topic naming, 2D map, and report figures.
- Modeling outputs feed directly into the report deliverables (topic cards, rule bubble plot, topic graph, stream plot).
