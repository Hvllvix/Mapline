# Business Understanding — Mapline

**Project:** Mapline — Discovering research topics in AI papers from arXiv abstracts  
**Module:** Data Mining  
**Academic Year:** 2026–2027  
**Realized by:** Wafae BEN ZHIR, Abdelhafid Ibn Mhand  
**Supervised by:** Pr. Adil BAQACH  
**Field:** Data Engineering and Artificial Intelligence

---

## 1. Context

| Aspect | Detail |
|---|---|
| Platform | arXiv — free preprint repository for scientific papers |
| Domain | Artificial Intelligence (AI) research |
| Data per paper | Title, abstract (150–250 words), author-chosen categories (e.g. cs.CV, cs.CL, cs.LG, cs.AI) |
| Problem scale | Hundreds of thousands of AI papers; no one can read them all to know which topics exist, how big each is, or how they relate |

---

## 2. Problem and Motivation

**The situation.** AI research grows very fast, with thousands of new papers every month. Nobody can read them all to know which research topics exist, how large each one is, and how they are connected.

**The limits of the usual approach.** Keyword search has two limits:
1. It only works if you already know what to search for.
2. It returns papers about one topic, never the full picture of the field.

**Who is affected.** A newcomer — for example, a student who must choose a research subject — has no overview of the landscape and cannot tell which topics are large, which are emerging, or how they relate to each other.

**Our motivation.** Papers about the same topic use similar vocabulary. So the text of the abstracts already contains the structure of the field, and data mining techniques can extract it automatically, without anyone reading the papers or knowing the topics in advance.

**Research question.** Can we automatically discover the main research topics of AI, and the relations between them, using only the text of paper abstracts?

---

## 3. Business Objective

**Main objective.** Build an automatic map of AI research topics that a newcomer can read in a few minutes, instead of reading thousands of papers.

A "map" means a structured summary of the field: its topics, their sizes, their vocabulary, and their relations.

**What the map must answer — four questions:**

| # | Question |
|---|---|
| 1 | Which topics exist? The list of the main research topics, discovered without being given in advance. |
| 2 | How large is each topic? The number of papers in each one within our sample, showing which topics are most represented. |
| 3 | Which words define each topic? The characteristic vocabulary, which gives each topic a clear name. |
| 4 | How are the topics related? Which topics are close to each other, and which terms appear together. |

**Users and uses of the map:**

| User | Use of the map |
|---|---|
| A student choosing a subject | Sees the whole field and the relative size of each topic before choosing |
| A researcher entering a new area | Finds the vocabulary and the neighbouring topics |
| A team following the field | Identifies which topics are large and which are small |

**What makes the result valuable.** The map is built automatically, with no prior knowledge of the topics, so the same method can be applied to any collection of texts.

**Boundary of the project.** We discover and describe topics, and we observe how their share changes over the years in our sample. We do not rank papers by quality and we do not forecast future trends.

---

## 4. Data Mining Objectives

Each business question becomes one data mining task, solved by one method of the module and checked by one measurable result.

| Business question | Data mining task | Method | Output |
|---|---|---|---|
| How do we make text usable by an algorithm? | Represent each abstract as a numerical vector | Preprocessing + TF-IDF | Document-term matrix |
| Which abstracts are similar? | Measure similarity between documents | Cosine, Euclidean and Jaccard distances | A justified distance choice |
| Which topics exist, and how large are they? | Group abstracts without labels | K-means, with k chosen by elbow, silhouette, Davies-Bouldin and stability | Clusters with their size |
| Which words define each topic? | Extract the most characteristic terms of each cluster | Top terms of each cluster centre | A name for each topic |
| How are the topics related, and how do they evolve? | Compare topics with each other and over the years | Similarity between cluster centres, 2D map (SVD + t-SNE), share of each topic per year | Topic families, topic map, topic trends |
| Which terms appear together? | Mine frequent word combinations | Apriori and FP-Growth (support, confidence, lift), on the whole corpus and inside each topic | Association rules |
| Can the text alone recover a paper's field? | Predict the category of an abstract from its nearest neighbours | k-NN with cosine distance | Accuracy, macro-F1 and confusion matrix |
| Is the discovery correct? | Compare clusters with the official categories | Purity, Adjusted Rand Index, silhouette, Davies-Bouldin | A quality score |

**Key principle.** The official arXiv categories (cs.AI, cs.CL, cs.CV, cs.IR, cs.LG, cs.NE, cs.RO and stat.ML) are never given to the algorithms that build the clusters. They are used only at the end, as a hidden answer key. If the algorithms find the real fields without seeing them, the text alone carries the topic structure, which answers our research question. The k-NN step is the only place where the categories act as labels, and it serves to validate the text representation, not to build the topics.

**Type of task.** Clustering and association rule mining are unsupervised, because they use no labels. k-NN is the only supervised step, and it is used for validation. The labels appear only in the evaluation and in this validation.

---

## 5. Success Criteria

Success criteria are fixed before we run the models, so we do not choose metrics after seeing the results. Four kinds of criteria are used because one number cannot judge a topic discovery.

| Criterion | Metric | Good result |
|---|---|---|
| Cluster structure (internal quality) | Silhouette, Davies-Bouldin, stability across random seeds | Better than the other settings tested |
| Agreement with real fields (external quality) | Purity, ARI, k-NN accuracy and macro-F1 | Clearly above a random baseline |
| Meaning of topics (interpretability) | Top words + manual reading | Every main cluster can be named |
| Rules (association rules) | Support, confidence, lift | Lift above 1; rules make sense |

**Details:**

- **Internal quality.** Silhouette score measures how close a document is to its own cluster compared with other clusters (higher is better). Davies-Bouldin index measures how separated the clusters are (lower is better). Stability is the Adjusted Rand Index between runs with different random seeds. These measures are used to choose the number of clusters.
- **External quality.** Purity is the share of documents in each cluster that belong to its dominant official category. ARI is the agreement between our clusters and the official categories, corrected for chance. Both are compared with a random baseline obtained by shuffling the categories, and are also computed at a coarse level (vision, language, other) because several categories overlap. For the k-NN step, accuracy and macro-F1 are compared with the rate of always answering the largest category. The categories are used here and in the k-NN validation, never during clustering.
- **Interpretability.** Each cluster must receive a clear name from its top terms. We read a sample of abstract titles from each cluster to check the name is right. A cluster whose words cannot be named is counted as a failure.
- **Association rules.** We set minimum support and confidence, and keep rules with lift greater than 1 (a lift of 1 means no real link between the terms). We then check that the strongest rules are meaningful — for example terms of the same topic — and not just fixed expressions or very frequent words.

**Realistic expectations.** We do not expect a perfect match with the official categories, for two reasons:
1. cs.LG, cs.AI and stat.ML overlap strongly, because many papers could belong to several of them and the authors choose the label themselves.
2. TF-IDF vectors have tens of thousands of dimensions, so silhouette scores are usually low in absolute value, even for good clusters.

We judge results by comparison (between methods and values of k) and by interpretation, not by a fixed threshold copied from other domains.

---

## 6. Assessment of the Situation

### Resources

| Resource | Detail |
|---|---|
| Data | arXiv Dataset (Cornell University, Kaggle), with title, abstract, categories and update date of about 2 million papers |
| Hardware | A standard laptop or Google Colab, with no GPU |
| Tools | Python, pandas, scikit-learn, scipy, NLTK for text preprocessing, mlxtend for Apriori and FP-Growth |
| Team and time | Two students and one semester, with a shared GitHub repository (one branch per person, merged into main) |

### Constraints

| Constraint | Detail |
|---|---|
| Size | The full file is about 1.8 GB, so we cannot cluster all papers. We work on a Working sample of about 100,000 abstracts (final models) and a Development sample of 20,000 abstracts (fast exploration). |
| Cost of clustering | TF-IDF vectors have tens of thousands of dimensions. Hierarchical clustering needs a distance matrix that grows with the square of the number of documents, which is not feasible for 100,000 abstracts. K-means is used because it scales linearly. |
| Cost of association rules | Apriori builds the list of candidate word pairs, which grows with the square of the number of frequent words and exceeds the memory of a laptop at low support. FP-Growth, which gives the same itemsets, is used for low support. |
| Methods | Only the methods of the module are used (preprocessing, distances, clustering, association rules, k-NN). Supervised models from the Machine Learning module are not part of the scope, and k-NN is used only to validate the text representation. |
| Labels | Categories are chosen by the authors, so they are an imperfect answer key. |

### Assumptions

1. Papers about the same topic use similar vocabulary, so the text carries the topic structure.
2. The abstract is enough to represent a paper.

### Risks and planned responses

| Risk | Consequence | Planned response |
|---|---|---|
| cs.LG, cs.AI and stat.ML overlap strongly | Low agreement with the official labels | Report it as a limit, compute the scores also with the categories listed by the authors and at a coarse level (vision, language, other) |
| Generic academic words ("system", "use", "provide", "however") dominate the TF-IDF | A cluster that cannot be named | Domain stopwords, `min_df` and `max_df` thresholds, and a report of the remaining generic cluster as a limit |
| LaTeX symbols and noise in abstracts | Meaningless terms in the vocabulary | Clean formulas and special characters during preprocessing |
| High dimensionality | Distances between documents are concentrated, silhouette is low | Choose cosine distance, limit the vocabulary with `min_df` and `max_df`, justify each threshold, and read the scores by comparison |
| Label noise | The primary category is the first target category in alphabetical order, not the one chosen first by the authors | Document it, and also use the categories listed by the authors |
| Association rules made of fixed expressions or word forms ("artificial → intelligence", "llms → llm") | Rules with a high lift that teach nothing | Mine the rules inside each topic and keep only those that are much more frequent in the topic than in the corpus |
| Apriori runs out of memory at low support | Rules cannot be mined with a low support | Use FP-Growth, and report the comparison of the two algorithms |
| Sampling bias | The sample does not represent the field | Random sample with a fixed seed, balanced by year, with the choice documented |

---

## 7. Scope and Methods

**In scope:**
- Text preprocessing of the abstracts and their representation with TF-IDF.
- Comparison of three distances (cosine, Euclidean and Jaccard) on the TF-IDF vectors.
- K-means clustering, with the number of clusters chosen on the Development sample and the final model fitted on the Working sample.
- Naming each cluster from its most characteristic terms, and reading sample titles to check the names.
- Relations between topics (similarity between cluster centres, 2D map) and their evolution over the years.
- Mining of frequent word combinations with Apriori and FP-Growth, on the whole corpus and inside each topic.
- k-NN with cosine distance, to check that the text alone carries enough information to recover the official categories.
- Evaluation of the clusters against the official arXiv categories.

**Considered and not retained:**
- **DBSCAN.** It needs a contrast between close and distant documents. In our vectors, the median cosine distance between two abstracts is 0.985, and half of the pairs lie between 0.977 and 0.991, so no useful density threshold exists.
- **AGNES (hierarchical clustering).** The distance matrix of 100,000 abstracts has 10 billion values, which does not fit in memory. The relations between topics are obtained instead from the similarity between the K-means cluster centres.

**Out of scope:**
- Supervised models from the Machine Learning module (they could be added only as a comparison, not as part of the main work). k-NN is a method of this module and is not concerned by this exclusion.
- Deep learning and language models for text representation (embeddings), because the project focuses on the classical methods of the module.
- Ranking papers by quality, citations or authors.
- Forecasting future research trends. We only describe how topics evolve in our sample.

**Methods and why we use them:**

| Step | Method | Why this method |
|---|---|---|
| Text representation | TF-IDF (1 to 3 words, `min_df` 20, `max_df` 0.40, sublinear term frequency, L2 normalisation) | Gives more weight to words that are frequent in a document but rare in the corpus, so it highlights topic words. The L2 normalisation makes abstracts of different lengths comparable |
| Similarity | Cosine distance (main choice), compared with Euclidean and Jaccard | Cosine compares the direction of the vectors, not their length. On normalised vectors it ranks pairs exactly like the Euclidean distance. The comparison with Jaccard shows what changes when term weights are ignored |
| Clustering | K-means | Scales to 100,000 abstracts, gives a fixed number of topics, and its centres give the top terms. The number of clusters is chosen with the elbow method, silhouette, Davies-Bouldin and stability across seeds |
| Relations between topics | Similarity between cluster centres, truncated SVD + t-SNE map | Shows which topics share vocabulary, and gives a visual map |
| Word associations | Apriori and FP-Growth | Find terms that appear together, with support, confidence and lift. The two algorithms give the same itemsets, only their cost differs |
| Validation | k-NN with cosine distance | Checks that similar abstracts share the same official category, using a method of the module |
| Evaluation | Silhouette, Davies-Bouldin, purity, ARI | Judge the structure of the clusters and their agreement with the real fields |

---

## 8. Data Source

### Origin

| Item | Detail |
|---|---|
| Dataset | arXiv Dataset, published by Cornell University on Kaggle, under the CC0 license (free to use) |
| Content | Metadata of about 2 million scientific papers, stored in one JSON Lines file (about 1.8 GB once extracted), where each line is one paper |

### Fields used

| Field | Role in the project |
|---|---|
| abstract | The main text, used to build the TF-IDF vectors |
| title | Kept for reading and naming clusters |
| categories | Official labels, used only for the evaluation and for the k-NN validation |
| update_date | Used to filter the period and to observe the evolution of topics |

The other fields (authors, submitter, comments, journal reference, DOI, versions) are dropped because they do not describe the topic of the paper.

### Sampling strategy

| Setting | Choice |
|---|---|
| Categories | Eight categories: cs.AI, cs.CL, cs.CV, cs.IR, cs.LG, cs.NE, cs.RO and stat.ML. A paper is kept if it lists at least one of them. Its label (called "primary" in the notebooks) is the first of these categories in alphabetical order, which is not always the category chosen first by the authors. |
| Period | From 2016 to 2026 according to `update_date`, so the sample covers the period before and after the rise of transformers and large language models. The last year is incomplete because the snapshot ends in 2026. |
| Working sample | About 100,000 abstracts (99,990, then 99,989 after removing one abstract that is empty after cleaning), with the same number of abstracts for each year (9,090). It is used for the final models. |
| Development sample | 20,000 abstracts drawn at random from all the papers kept. It is used for fast exploration, such as the choice of the number of clusters. It overlaps with the Working sample, so it is never used to test a model. |
| Random selection | Abstracts are drawn at random with a fixed seed (205), not taken in the order of the file, so the sample can be reproduced. |
| Balance | The Working sample is balanced by year, not by category. The categories keep their natural unequal sizes (the largest holds about 28 % of the sample and the smallest about 1.3 %), and recent years, which publish far more papers, are under-represented compared with arXiv. We say so when we interpret the sizes of the topics. |
| Cleaning | Exact duplicate abstracts and empty abstracts are removed. The text is put in lower case, then LaTeX formulas, links, numbers and punctuation are removed, and words are lemmatised. English stopwords and a list of generic academic words (paper, propose, show, result, method, approach…) are removed. |

### Known limits of the data

- Labels are chosen by the authors, so they can be subjective, and cs.LG, cs.AI and stat.ML overlap.
- The label used in the notebooks is the first target category in alphabetical order, which inflates cs.AI and under-counts cs.CL and stat.ML. This is why the scores are also given with the categories listed by the authors.
- `update_date` is the date of the last update, not necessarily the first publication date, so the evolution of topics is approximate.
- The eight categories do not cover all of AI or computer science (for example, speech and some applied fields are only partly covered).

### Data protection and files

The raw dataset and the large processed files (cleaned texts, matrices, models) are never pushed to GitHub. Only the notebooks and scripts are shared, so both team members can recreate the same sample.

---

## 9. Deployment Plan

Deployment is the last CRISP-DM phase, but we plan it here so the project has a clear purpose. It describes how the results would be used outside the notebook.

**What is delivered:**

| Deliverable | Content |
|---|---|
| Topic table | For each topic, its name, its number of papers, and its top keywords |
| Visual topic map | A 2D plot of the abstracts colored by cluster, where close topics appear close together |
| Relations between topics | Similarity between topics, and the families of topics they form |
| Association rules | The strongest word combinations, on the whole corpus and inside each topic, ranked by lift |
| Topic evolution | A view of how the share of each topic changes over the years in our sample |
| Category recovery | The accuracy of k-NN and its confusion matrix |
| Reproducible pipeline | The notebooks and scripts, so the same analysis can be repeated on a new sample |

**Who uses it and how:**

| User | Use |
|---|---|
| A student choosing a subject | Reads the topic table and the map to see the field and pick a direction |
| A researcher entering a new area | Uses the keywords of a topic as search terms for a literature review |
| A team following the field | Reruns the pipeline on recent papers to see which topics grow |

**Possible extension.** A small dashboard where a user types a paper abstract and gets back its closest topic and the most similar papers, using the same TF-IDF vectors and cosine distance. It is built only if the core phases are finished first, because the quality of the preparation and of the interpretation matters more than the number of features.

**Maintenance and limits:**
- The vocabulary of AI changes quickly, so the pipeline must be rerun on new data, and the stopword list and the number of clusters must be checked again.
- The topics are statistical groups, not official fields, so their names are an interpretation and should be reviewed by a person.
- The deliverables above are produced in the notebooks and the report. The dashboard is optional and is described as an extension.

---

## 10. Project Plan

The plan fixes the order of the work, so each phase has a clear output and both team members can work in parallel.

**Phases and deliverables:**

| Phase | Notebook | Main output |
|---|---|---|
| Data understanding, sampling and preparation | `Pre-Processing.ipynb` | Clean text, TF-IDF matrices for the Working and Development samples |
| Modelling: distances and K-means | `Modeling_Distances_KMeans.ipynb` | Choice of the distance, choice of k, 18 topics, topic names, relations, topic map |
| Modelling: k-NN | `Modeling_kNN.ipynb` | Accuracy, macro-F1, confusion matrix, error analysis |
| Modelling: association rules | `Modeling_Apriori.ipynb` | Comparison of Apriori and FP-Growth, global and topic-level rules |
| Evaluation | `Evaluation.ipynb` | Consolidated metrics and comparison with the official categories |
| Deployment | Report | Topic table, map, report, and the dashboard if time allows |

**Distribution of phases:**

| Phase | Responsible |
|---|---|
| Business understanding | Wafae |
| Data understanding, sampling and pre-processing | Abdelhafid |
| Modelling (distances, K-means, k-NN, association rules) | Wafae |
| Evaluation | Shared |
| Deployment and report | Shared |

**Final deliverables.** A clean notebook that runs from start to end (50 %) and a 10 to 15 page report in CRISP-DM structure (50 %).

---

## Revision note

This document was first written as a plan, before the data had been prepared. It was updated in December 2026 so that it describes the sample and the methods actually used: eight categories instead of four, the years 2016 to 2026, a Working sample balanced by year, FP-Growth next to Apriori, and the removal of DBSCAN and AGNES with the reasons above.

---

## Alignment with Mapline Plan.md

| Business Understanding section | Mapline Plan.md section |
|---|---|
| 3. Business Objective | Section 1 (Executive summary), Section 3 (Research questions) |
| 4. Data Mining Objectives | Section 15 (Implementation skeleton), Section 19 (Mapping to the course syllabus) |
| 5. Success Criteria | Section 8 (Pillar B validation layers), Section 13 (Experimental design) |
| 6. Assessment of the Situation | Section 5 (Data), Section 18 (Risks and mitigations) |
| 7. Scope and Methods | Section 17 (Scope control) |
| 8. Data Source | Section 5 (Data) |
| 9. Deployment Plan | Section 14 (Deliverables and figures), Section 20 (Report and presentation outline) |
| 10. Project Plan | Section 16 (Plan and team split) |