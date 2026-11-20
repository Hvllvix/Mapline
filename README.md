# Mapline: Discovering Research Topics in AI Papers from arXiv Abstracts

> Data Mining mini-project (Prof. BAQACH Adil, 2026-2027), following CRISP-DM.
> Methods: preprocessing, TF-IDF, distances, clustering (K-means, AGNES, DBSCAN), association rules, k-NN.

## 1. Goal

There are too many AI papers for anyone to read. Mapline uses only the text of the abstracts to discover the main research topics, their size, their vocabulary and how they relate to each other. We then check our clusters against the official arXiv categories (cs.CV, cs.CL, cs.LG, cs.AI, cs.RO).

**One-sentence pitch:** a map of the AI research landscape, built automatically from abstracts.

## 2. Team and ownership

| Part | Owner | Branch | Main notebook / script |
|---|---|---|---|
| A. Data preparation (loading, filtering, sampling, EDA) | [Colleague] | Hvllvix | `Scripts/`, `Notebooks/Data-Preparation.ipynb` |
| B. Pre-processing (text cleaning, TF-IDF, normalization) | Wafae | Wafae | `Notebooks/Pre-Processing.ipynb` |
| C. Modeling | shared (see section 5) | each on own branch | `Notebooks/Modeling.ipynb` |
| D. Evaluation and themes | shared | each on own branch | `Notebooks/Evaluation.ipynb`, `Notebooks/Themes/` |
| E. Dashboard and final report | shared | each on own branch | `Dashboard/`, report |

Rules: one owner per notebook, `git pull` before starting, merge into `main` through a Pull Request only when a notebook runs from start to end. Never commit datasets, `venv/` or `kaggle.json`.

## 3. Project structure

```
Mapline/
  Data/          raw + processed data (git-ignored, see section 4)
  Scripts/       download + sampling scripts
  Notebooks/     one notebook per phase
    Themes/      cluster names and interpretation
  Models/        saved vectorizer, clusters, rules (small files only)
  Dashboard/     final interactive visualization
  README.md
  requirements.txt
```

## 4. Data contract between the two of us

Each phase reads a file and writes a file, so we can work in parallel.

| Step | Input | Output |
|---|---|---|
| A. Data preparation | `Data/arxiv-metadata-oai-snapshot.json` | `Data/arxiv_sample.csv` (columns: id, title, abstract, categories, update_date) |
| B. Pre-processing | `Data/arxiv_sample.csv` | `Data/clean_abstracts.csv` + `Models/tfidf_vectorizer.pkl` + `Data/tfidf_matrix.npz` |
| C. Modeling | `Data/tfidf_matrix.npz` | `Data/clusters_*.csv`, `Data/rules.csv` |
| D. Evaluation | clusters + `categories` | metrics tables, figures, `Notebooks/Themes/` |

Agree on these file names and columns on day 1 and do not change them without telling each other.

## 5. Phases and tasks (CRISP-DM)

### Phase 1: Business understanding (wafae, 1 page)
- [ ] Problem, goal, target user (a newcomer choosing a research subject)
- [ ] Success criteria: clusters match real fields, readable topic names, useful rules

### Phase 2: Data understanding and preparation (Part A, [Colleague])
- [ ] Read the 1.8 GB JSON line by line, never with pandas directly
- [ ] Filter categories (cs.CV, cs.CL, cs.LG, cs.AI, cs.RO) and a period (e.g. 2018-2025) with `update_date`
- [ ] Drop columns we do not need (submitter, authors, comments, journal-ref, doi, versions)
- [ ] Remove duplicates and empty abstracts
- [ ] Sample about 20,000 abstracts, balanced or documented if not balanced
- [ ] EDA: papers per category and per year, abstract length, multi-label papers
- [ ] Justify every choice in the notebook (why these categories, years, sample size)

### Phase 3: Pre-processing (Part B, Wafae)
- [ ] Clean text: lowercase, LaTeX and formulas, URLs, numbers, punctuation
- [ ] Tokenization, stopwords, plus domain stopwords ("paper", "propose", "results", "method", "show")
- [ ] Lemmatization vs stemming: test both, keep one, justify
- [ ] Bigrams (e.g. "neural network", "language model")
- [ ] TF-IDF: choose `min_df`, `max_df`, `max_features`, n-gram range, with a short comparison
- [ ] Normalization (L2) and why it matters for cosine distance
- [ ] Optional dimensionality reduction (TruncatedSVD) for DBSCAN and visualization
- [ ] Save the vectorizer and the matrix (section 4)

### Phase 4: Modeling (Part C)
Suggested split, to be confirmed:
- **Wafae:** distances (cosine vs Euclidean vs Jaccard, with justification), K-means (elbow + silhouette for k)
- **[Colleague]:** AGNES (linkage choice, dendrogram), DBSCAN (eps with k-distance plot), association rules (Apriori on top words, support / confidence / lift)
- **Together:** k-NN (predict the category of an abstract with cosine distance, confusion matrix)

### Phase 5: Evaluation (Part D)
- [ ] Internal metrics: silhouette, Davies-Bouldin
- [ ] External metrics against arXiv categories (never used for training): purity, ARI, NMI
- [ ] Compare K-means vs AGNES vs DBSCAN in one table
- [ ] Name each cluster from its top TF-IDF words and 10 sample abstracts (`Notebooks/Themes/`)
- [ ] Keep association rules with high lift and interpret them

### Phase 6: Deployment (Part E)
- [ ] Final table: topic, size, top words, closest topics
- [ ] Dashboard (Streamlit or HTML) in `Dashboard/`
- [ ] Report (10 to 15 pages, CRISP-DM structure, every choice justified) and final README

## 6. What makes the project special

Only the module's methods are required. These additions are what make it stand out:
1. **Topic map:** 2D visualization of the clusters (SVD then t-SNE or UMAP), colored by cluster and by official category.
2. **Topic trends over time:** how the share of each topic changes from 2018 to 2025 (for example the rise of language-model topics).
3. **Overlap between fields:** papers between cs.CV and cs.CL (multimodal research) found through clusters and rules.
4. **Honest comparison:** cosine vs Euclidean, K-means vs AGNES vs DBSCAN, with reasons, not just results.
5. **Interactive dashboard:** type a keyword or paste an abstract and see its topic (via the k-NN step).
6. **Reproducibility:** one command per phase, fixed random seeds, a clean `requirements.txt`.

## 7. Setup

```bash
git clone https://github.com/Hvllvix/Mapline.git
cd Mapline
git switch <your-branch>
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Dataset: https://www.kaggle.com/datasets/Cornell-University/arxiv (file `arxiv-metadata-oai-snapshot.json`, put it in `Data/`).

## 8. Timeline (to adjust)

| Week | Goal |
|---|---|
| 1 | Business understanding, sample ready (A), pre-processing started (B) |
| 2 | TF-IDF saved, distances, K-means, AGNES, DBSCAN |
| 3 | Association rules, k-NN, evaluation |
| 4 | Themes, visualizations, dashboard |
| 5 | Report, README, presentation, repo made public |

## 9. Before making the repo public
- [ ] No dataset, `kaggle.json` or token anywhere in the history
- [ ] Notebooks run from start to end
- [ ] README describes each member's contribution