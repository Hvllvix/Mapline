# Mapline

Discovering research topics in AI papers from arXiv abstracts.

Mapline is a data mining project that turns AI paper abstracts into a readable map of research topics. It represents abstracts as TF-IDF vectors, groups similar papers with K-means, validates the structure with k-NN classification, and mines recurring term combinations with association rules. The goal is practical: give a newcomer a structured view of the AI research landscape without reading thousands of papers.

## Highlights

- End-to-end CRISP-DM workflow, from raw arXiv metadata to evaluated topic outputs.
- Reproducible notebook pipeline with saved artifacts for expensive steps.
- Topic discovery with 18 named clusters built from 99,989 cleaned abstracts.
- Validation from multiple angles: internal clustering quality, agreement with arXiv categories, and k-NN recovery of categories.
- Association rule mining (Apriori/FP-Growth workflow) for global and topic-specific term patterns.
- Shared theme system for notebook plots and styled markdown outputs.

## Research Questions

- **Business question**: How do we make text usable by an algorithm:; **Data mining task**: Represent each abstract as a numerical vector; **Method**: Preprocessing + TF-IDF; **Main output**: Sparse document-term matrix
- **Business question**: Which abstracts are similar:; **Data mining task**: Measure similarity between documents; **Method**: Cosine, Euclidean, Jaccard; **Main output**: Distance choice and comparison
- **Business question**: Which topics exist, and how large are they:; **Data mining task**: Group abstracts without labels; **Method**: K-means with k selection; **Main output**: Clusters and topic sizes
- **Business question**: Which words define each topic:; **Data mining task**: Extract characteristic terms per cluster; **Method**: Top terms from cluster centers; **Main output**: Topic names and descriptions
- **Business question**: How are topics related:; **Data mining task**: Compare topics across the vector space; **Method**: Center similarity and 2D SVD map; **Main output**: Topic map and proximity view
- **Business question**: Which terms appear together:; **Data mining task**: Mine frequent word combinations; **Method**: Apriori and FP-Growth; **Main output**: Association rules
- **Business question**: Can text recover a paper's field:; **Data mining task**: Predict category from nearest neighbors; **Method**: k-NN with cosine similarity; **Main output**: Accuracy, macro-F1, confusion matrix
- **Business question**: Is the discovery correct:; **Data mining task**: Compare clusters with official categories; **Method**: Purity, ARI, silhouette, Davies-Bouldin; **Main output**: Quality assessment

## Data

- Source: Cornell University arXiv metadata snapshot (Kaggle), stored locally as `Data/Raw/arxiv.json`.
- Fields used: `title`, `abstract`, `categories`, `update_date`.
- Target categories: `cs.AI`, `cs.CL`, `cs.CV`, `cs.IR`, `cs.LG`, `cs.NE`, `cs.RO`, `stat.ML`.
- Time window: 2016 to 2026 (based on `update_date`).
- Filtered corpus: 667,858 papers matching the target scope; 667,723 remaining after removing 135 exact duplicate abstracts.
- Working sample: 99,990 abstracts balanced by year (9,090 per year), used for final models.
- Development sample: 20,000 abstracts, used for fast exploration and parameter selection.

The raw dataset and large generated files are not committed to Git. The notebooks and scripts reproduce the processed artifacts.

## Notebook Pipeline

Run the notebooks in this order:

1. `Notebooks/Pre-Processing.ipynb`
   Loads raw JSON, filters by category and year, removes duplicates, cleans and lemmatizes text, builds working/development samples, fits TF-IDF, and saves matrices/maps.
2. `Notebooks/Modeling-KMeans.ipynb`
   Compares distances, selects `k`, fits the final K-means model, and produces topic labels, topic tables, similarity views, and a 2D topic map.
3. `Notebooks/Modeling-kNN.ipynb`
   Splits the working sample, selects `k` on validation, evaluates on test, and saves prediction/score artifacts.
4. `Notebooks/Modeling-Apriori.ipynb`
   Builds transactions from TF-IDF features, mines frequent itemsets and association rules, and saves global and topic-specific rules.
5. `Notebooks/Evaluation.ipynb`
   Consolidates saved outputs, reports quality metrics, and checks results against the project criteria.

Detailed notebook notes: [Notebooks/README.md](Notebooks/README.md)

## Repository Guide

```text
Mapline/
  Dashboard/      Streamlit entry point (prototype)
  Data/           Raw data location, processed artifacts, maps, zipped bundles
  Models/         Trained model artifacts and cached intermediate results
  Notebooks/      Main analysis notebooks and visual themes
  Plan/           CRISP-DM planning and phase documents
  Report/         LaTeX report, generated assets, and evaluation results
  Scripts/        Utility scripts (download, theme loader, zipper, tree)
  Skills/         Project conventions for design, docs, notebooks, and syntax
  README.md
  requirements.txt
```

Folder documentation:

- [Data/README.md](Data/README.md)
- [Data/Raw/README.md](Data/Raw/README.md)
- [Models/README.md](Models/README.md)
- [Notebooks/README.md](Notebooks/README.md)
- [Plan/README.md](Plan/README.md)
- [Scripts/README.md](Scripts/README.md)
- [Dashboard/README.md](Dashboard/README.md)
- [Report/README.md](Report/README.md)
- [Skills/README.md](Skills/README.md)

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Add the raw dataset

Place the arXiv metadata file at:

```text
Data/Raw/arxiv.json
```

See [Data/Raw/README.md](Data/Raw/README.md) for download options.

### 3. Restore bundled artifacts (optional)

If you have the zip bundles and want to restore generated data/models locally:

```bash
python Scripts/Zipper.py
```

This uses the project zipper workflow. See [Scripts/README.md](Scripts/README.md) and [Models/README.md](Models/README.md) for details.

### 4. Configure notebook theme (optional)

Create a `.env` file in the project root:

```env
user = Hvllvix
```

Use `Hvllvix` for the dark theme or `Wafae` for the light theme. If `.env` is missing or `user` is not set, the light theme is used by default.

## Reproducing the Results

1. Prepare `Data/Raw/arxiv.json`.
2. Run `Notebooks/Pre-Processing.ipynb` to generate cleaned samples, TF-IDF matrices, and maps.
3. Run `Notebooks/Modeling-KMeans.ipynb` to generate topic artifacts in `Models/KMeans/`.
4. Run `Notebooks/Modeling-kNN.ipynb` to generate classification artifacts in `Models/KNN/`.
5. Run `Notebooks/Modeling-Apriori.ipynb` to generate rule artifacts in `Models/Apriori/`.
6. Run `Notebooks/Evaluation.ipynb` to consolidate metrics and figures.

The notebooks are designed to be idempotent: when expected artifacts already exist, heavy computations are skipped and files are loaded instead.

## Key Outputs

### Data artifacts

- `Data/Processed/CleanWorking.csv` and `Data/Processed/CleanDevelopment.csv`: cleaned samples.
- `Data/Processed/WorkingMatrix.npz` and `Data/Processed/DevelopmentMatrix.npz`: TF-IDF matrices.
- `Data/Processed/Vectorizer.joblib`: fitted TF-IDF vectorizer.
- `Data/Maps/Stats.json`, `Data/Maps/ArxivConfig.json`, `Data/Maps/TopTerms.json`: preprocessing stats and configuration snapshots.

### Modeling artifacts

- `Models/KMeans/Artifacts/TopicTable.csv`: topic names, sizes, and top terms.
- `Models/KMeans/Artifacts/KMeansLabels.csv`: cluster assignment per abstract.
- `Models/KNN/Artifacts/KNNScores.csv` and `KNNTestPredictions.csv`: classification evaluation outputs.
- `Models/Apriori/Artifacts/GlobalRules.csv` and `TopicRules.csv`: association rules.

### Report artifacts

- `Report/MaplineReport.tex` and `Report/MaplineReport.pdf`: report source and compiled report.
- `Report/EvaluationResults.json`: consolidated evaluation values used by report assets.

## Evaluation Snapshot

Current saved k-NN test results (`Models/KNN/Artifacts/KNNScores.csv`):

- **k**: 10
- **Distance**: cosine
- **Accuracy (strict)**: 0.646
- **Macro-F1**: 0.566
- **Accuracy (lenient)**: 0.775
- **Accuracy (coarse)**: 0.804

The topic model produces 18 clusters. The largest cluster is a general AI/ML systems topic (15.39% of the working sample), while more specific topics capture areas such as NLP, vision-language models, robotics, optimization, and 3D vision.

## Design and Documentation Conventions

- Plots use a shared palette and matplotlib themes from `Notebooks/Themes/`.
- Notebook styling is loaded through `Scripts/Style.py`.
- Project conventions are documented in [Skills/README.md](Skills/README.md).
- Phase-level planning documents are available in [Plan/README.md](Plan/README.md).

## Limits

- arXiv categories are author-provided labels and overlap, especially `cs.AI`, `cs.LG`, and `stat.ML`.
- The primary label used for evaluation is the first matching target category in alphabetical order, which simplifies analysis but introduces bias.
- TF-IDF captures lexical similarity, not full semantic meaning.
- Topic names are interpretations based on top terms and sampled titles.
- The dashboard is currently a placeholder (`Dashboard/app.py` is empty).

## Authors

- Abdelhafid Ibn Mhand
- Wafae Ben Zhir

Supervised by Pr. Adil BAQACH.
