# Mapline

Discovering research topics in AI papers from arXiv abstracts.

Mapline is a data mining project that turns AI paper abstracts into a readable map of research topics. It uses the text of abstracts to discover topics, measure how close they are, find terms that appear together, and check whether the discovered structure matches the official arXiv categories.

The core idea is simple: papers about the same topic use similar vocabulary. By representing abstracts as TF-IDF vectors, the project can group papers, name topics from their characteristic terms, and evaluate the result with transparent metrics.

## Project goals

| Business question | Data mining task | Method | Main output |
|---|---|---|---|
| How do we make text usable by an algorithm? | Represent each abstract as a numerical vector | Preprocessing + TF-IDF | Sparse document term matrix |
| Which abstracts are similar? | Measure similarity between documents | Cosine, Euclidean, Jaccard | Distance choice and comparison |
| Which topics exist, and how large are they? | Group abstracts without labels | K-means with k selection | Clusters and topic sizes |
| Which words define each topic? | Extract characteristic terms per cluster | Top terms from cluster centers | Topic names and descriptions |
| How are topics related, and how do they evolve? | Compare topics across space and time | Center similarity, SVD map, yearly shares | Topic map and trends |
| Which terms appear together? | Mine frequent word combinations | Apriori and FP-Growth | Association rules |
| Can text recover a paper's field? | Predict category from nearest neighbours | k-NN with cosine similarity | Accuracy, macro-F1, confusion matrix |
| Is the discovery correct? | Compare clusters with official categories | Purity, ARI, silhouette, Davies-Bouldin | Quality assessment |

## Data

- Source: arXiv metadata dataset (Cornell University / Kaggle snapshot), stored locally as `Data/Raw/arxiv.json`.
- Fields used: `title`, `abstract`, `categories`, `update_date`.
- Target categories: `cs.AI`, `cs.LG`, `cs.CL`, `cs.CV`, `cs.NE`, `cs.RO`, `cs.IR`, `stat.ML`.
- Time window: 2016 to 2026 (based on `update_date`).
- Samples:
  - Working sample: about 100,000 abstracts balanced by year (final models).
  - Development sample: 20,000 abstracts (fast exploration and parameter selection).

The raw dataset and generated large files are not meant to be committed to Git. The notebooks and scripts reproduce the processed artifacts.

## Repository structure

```text
Mapline/
  Dashboard/
    app.py                  Optional Streamlit entry point
    Pages/                  Dashboard pages
  Data/
    Raw/                    Raw dataset location (arxiv.json)
    Processed/              Generated CSV/NPZ/JSON artifacts
    Maps/                   Configuration and vocabulary maps
  Models/                   Saved models and heavy computed artifacts
  Notebooks/
    Pre-Processing.ipynb    Cleaning, sampling, TF-IDF
    Modeling-KMeans.ipynb   Distances, K-means, topic map
    Modeling-kNN.ipynb      Category validation with k-NN
    Modeling-Apriori.ipynb  Frequent itemsets and association rules
    Evaluation.ipynb        Consolidated evaluation
    Themes/
      Dark.mplstyle         Matplotlib dark theme
      Light.mplstyle        Matplotlib light theme
      Dark.css              Notebook HTML dark styling
      Light.css             Notebook HTML light styling
  Plan/
    BusinessUnderstanding.md
    PreProcessing.md
    Modeling.md
    Evaluation.md
    MaplinePlan.md
  Scripts/
    Downloader.py           Download helper for dataset
    Style.py                Universal notebook theme loader
    Tree.py                 Repository tree generator
    Zipper.py               Zip/unzip processed artifacts
  Skills/                   Project conventions (design, documentation, syntax)
  requirements.txt
  README.md
```

## Notebook workflow

Run notebooks in this order:

1. `Notebooks/Pre-Processing.ipynb`
   - Loads raw JSON.
   - Filters by target categories and year.
   - Removes duplicate abstracts.
   - Cleans and lemmatizes text.
   - Builds Working and Development samples.
   - Fits TF-IDF vectorizer and saves matrices/maps.

2. `Notebooks/Modeling-KMeans.ipynb`
   - Loads processed matrices.
   - Compares cosine, Euclidean, and Jaccard distance behavior.
   - Selects k using inertia, silhouette, Davies-Bouldin, and stability.
   - Fits final K-means model.
   - Produces topic table, topic profiles, similarity heatmap, and 2D SVD map.

3. `Notebooks/Modeling-kNN.ipynb`
   - Splits Working sample into train/validation/test.
   - Finds nearest neighbours with cosine similarity.
   - Selects k on validation.
   - Evaluates on test with accuracy, macro-F1, and confusion matrix.
   - Saves predictions and scores.

4. `Notebooks/Modeling-Apriori.ipynb`
   - Builds binary term transactions from the TF-IDF matrix.
   - Compares Apriori and FP-Growth behavior.
   - Mines frequent itemsets and association rules.
   - Produces global and topic-specific rules.

5. `Notebooks/Evaluation.ipynb`
   - Loads saved modeling outputs.
   - Reports internal and external quality.
   - Summarizes k-NN and association rule results.
   - Checks results against the project success criteria.

## Generated artifacts

The notebooks save reusable artifacts so expensive steps do not need to be recomputed.

### Data/Processed
- `Working.csv`, `Development.csv`: cleaned samples with `text` column.
- `WorkingMatrix.npz`, `DevelopmentMatrix.npz`: sparse TF-IDF matrices.
- `Vectorizer.joblib`: fitted TF-IDF vectorizer.
- `Labels.csv`: cluster assignment per abstract.
- `Topics.csv`: topic table (name, size, top terms).
- `KNNPred.csv`: test predictions.
- `KNNScores.csv`: k-NN metrics.
- `KNNReport.csv`: per-category classification report.
- `Rules.csv`: global association rules.
- `TopicRules.csv`: topic-specific association rules.

### Data/Maps
- `Stats.json`: filtering and sampling statistics.
- `Arxiv.json`: saved configuration snapshot.
- `Stopwords.json`: stopword list used by preprocessing.
- `MapVocab.json`: vocabulary to index mapping.
- `MapCategories.json`: category mapping.
- `TopTerms.json`: top TF-IDF terms overall and by category.

### Models
- `KMeans.joblib`: final K-means model.
- `Selection.csv`: k-selection metrics.
- `ValKNN.joblib`, `TestKNN.joblib`: cached nearest-neighbour results.
- `FreqItemsets.joblib`: cached frequent itemsets (Apriori notebook).

Note: the notebooks are written to be idempotent. If an artifact already exists, the corresponding heavy computation is skipped and the file is loaded instead.

## Theme system

The notebooks use a shared theme loader:

- `Scripts/Style.py` reads `user` from `.env` at the project root.
- If `user = Hvllvix`, the dark theme is applied.
- If `user = Wafae`, the light theme is applied.
- If `.env` is missing or `user` is not set, the light theme is used by default.

The loader applies:

- `Notebooks/Themes/Dark.mplstyle` or `Light.mplstyle` for plots.
- `Notebooks/Themes/Dark.css` or `Light.css` for notebook HTML/markdown styling.

Example `.env`:

```env
user = Hvllvix
```

## Setup

### 1. Create an environment and install dependencies

```bash
pip install -r requirements.txt
```

### 2. Add the dataset

Place the raw arXiv metadata file at:

```text
Data/Raw/arxiv.json
```

You can download it manually from Kaggle (Cornell University arXiv dataset) or adapt `Scripts/Downloader.py`.

### 3. Configure theme (optional)

Create `.env` in the project root:

```env
user = Hvllvix
```

Use `Wafae` for the light theme.

### 4. Run notebooks

Open Jupyter and run notebooks in the order listed above.

## Design and quality conventions

- Plots use the shared `Colors` palette and the project matplotlib themes.
- Notebook code follows the project syntax conventions (short meaningful names, minimal boilerplate, idempotent saves).
- Markdown cells use the project documentation structure (title, step boxes, interpretation boxes).
- Heavy computations are cached in `Models/` or `Data/Processed/` to keep reruns fast.

## Limits

- arXiv categories are author-provided labels and can overlap, especially `cs.AI`, `cs.LG`, and `stat.ML`.
- The primary label used in the project is the first matching target category in alphabetical order, which simplifies evaluation but introduces bias.
- TF-IDF captures lexical similarity, not full semantic meaning.
- Topic names are interpretations based on top terms and sampled titles.

## Authors

- Abdelhafid Ibn Mhand
- Wafae Ben Zhir

Supervised by Pr. Adil BAQACH.
