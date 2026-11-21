# Pre-Processing — Mapline

**Notebook:** `Notebooks/Pre-Processing.ipynb`  
**CRISP-DM phase:** Data preparation  
**Project:** Mapline — Discovering research topics in AI papers from arXiv abstracts  
**Owner:** Wafae BEN ZHIR  
**Depends on:** `Data/Raw/arxiv.json` (raw dataset)

---

## 1. Notebook Objective

Turn raw arXiv abstracts into a clean, vectorized corpus ready for clustering and association-rule mining. This notebook implements **Mapline Plan.md §5 (Data)** and **§6 (Preprocessing)**, and answers the first data mining objective from **Business Understanding §1.4**: *"How do we make text usable by an algorithm? → Preprocessing + TF-IDF → Document-term matrix."*

Categories filter the corpus and later serve as a hidden answer key — they are **never** given to the clustering algorithms.

---

## 2. Input Artifacts

| Artifact | Path | Description |
|---|---|---|
| Raw arXiv dataset | `Data/Raw/arxiv.json` | ~5.7 GB JSON, ~2 million papers with title, abstract, categories, update_date |
| Configuration | `ArxivConfig` dict (in-cell) | Target categories, year range, sample sizes, TF-IDF thresholds |

---

## 3. Output Artifacts

| Artifact | Path | Description | Consumed by |
|---|---|---|---|
| Working sample (cleaned) | `Data/Processed/working_clean.csv` | ~100k stratified abstracts with `clean_text` column | Modeling, Evaluation |
| Dev sample (cleaned) | `Data/Processed/dev_clean.csv` | 20k random abstracts with `clean_text` column | Modeling, Evaluation |
| TF-IDF matrix (working) | `Data/Processed/tfidf_working.npz` | Sparse document-term matrix, working sample | Modeling, Evaluation |
| TF-IDF matrix (dev) | `Data/Processed/tfidf_dev.npz` | Sparse document-term matrix, dev sample | Modeling, Evaluation |
| Fitted vectorizer | `Data/Processed/tfidf_vectorizer.joblib` | Fitted `TfidfVectorizer` (vocabulary, idf, ngram settings) | Modeling, Evaluation (transform new papers) |

All writes are **idempotent** — each file is saved only if it does not already exist.

---

## 4. Cell-by-Cell Breakdown

| Cell | Purpose | Output type |
|---|---|---|
| 1 | Setup & config: imports, NLTK downloads, `ArxivConfig`, theme style | Code |
| 2 | Load raw `arxiv.json` into `RAW` dataframe | Code + `display()` |
| 3 | Filter: 8 target categories, year ≥ 2016, non-empty abstracts; compute `primary_cat` | Code + bar plot (documents per year) |
| 4 | Deduplicate exact abstract duplicates | Code + bar plot (removed vs remaining) |
| 5 | `cleantext()`: remove LaTeX, URLs, numbers, braces, lowercase | Code (function def) |
| 6 | Lemmatization + stopwords → build `CleanRAW` | Code + `display()` sample |
| 7 | Stratified `Working` sample (100k) + random `Dev` sample (20k) | Code + bar plot (docs per category) |
| 8 | `TfidfVectorizer(ngram_range=(1,3), min_df=20, max_df=0.40, sublinear_tf=True)` → matrices | Code + bar plot (top TF-IDF terms) |
| 9 | Idempotent save of all artifacts to `Data/Processed/` | Code + `display()` file list |
| 10 | Sanity checks: top terms overall, top terms per top-5 category | Code + bar plots per category |

---

## 5. Key Methods and Parameters

| Parameter | Value | Source |
|---|---|---|
| Target categories | cs.AI, cs.LG, cs.CL, cs.CV, cs.NE, cs.RO, cs.IR, stat.ML | Plan §5 |
| Minimum year | 2016 | Plan §5 |
| Working sample size | 100,000 (stratified by year) | Plan §5 |
| Dev sample size | 20,000 (random) | Plan §5 |
| N-gram range | (1, 3) — unigrams + bigrams + trigrams | Plan §6 |
| min_df | 20 | Plan §6 |
| max_df | 0.40 | Plan §6 |
| sublinear_tf | True | Plan §6 |
| Stopwords | NLTK English + domain words (paper, propose, show, result, method, approach, study, work, present, based, using, via, proposed, introduce) | Plan §6, Business §6 |

**Cleaning steps:**
1. Remove LaTeX inline math (`\(...\)`) and display math (`\[...\]`)
2. Remove LaTeX commands (`\command`)
3. Remove URLs
4. Remove numbers
5. Remove non-alphabetic characters
6. Lowercase and collapse whitespace

**Lemmatization:** NLTK `WordNetLemmatizer` with POS tagging (noun, verb, adverb, adjective mapping)

---

## 6. Dependencies

| Package | Purpose |
|---|---|
| `pandas` | DataFrames |
| `numpy` | Arrays |
| `scipy.sparse` | Save/load sparse matrices |
| `scikit-learn` | `TfidfVectorizer` |
| `nltk` | Stopwords, lemmatization, POS tagging |
| `joblib` | Save fitted vectorizer |
| `matplotlib` | Bar plots styled with `Dark.mplstyle` |
| `pathlib` | Path handling |

Theme: `Notebooks/Themes/Dark.mplstyle`

---

## 7. Alignment with Mapline Plan.md

| Plan.md section | Covered in this notebook |
|---|---|
| §5 Data (scope, fields, caveats) | Cells 1–3 (load, filter, sample) |
| §6 Preprocessing (all 9 steps) | Cells 4–8 (dedup, clean, lemmatize, vectorize) |
| §15 Implementation skeleton (TF-IDF code pattern) | Cell 8 (`TfidfVectorizer` with `ngram_range`, `min_df`, `max_df`, `sublinear_tf`) |

---

## 8. Next Steps / Downstream Consumers

- **Modeling.ipynb** consumes `tfidf_working.npz`, `tfidf_dev.npz`, and `tfidf_vectorizer.joblib` to run distances and clustering.
- **Evaluation.ipynb** consumes the same artifacts plus `working_clean.csv` for validation metrics and topic naming.
- Only after this notebook runs successfully can Modeling and Evaluation proceed.
