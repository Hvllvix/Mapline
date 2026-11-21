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

**Boundary of the project.** We discover and describe topics, and we can observe how their share changes over the years in our sample. We do not rank papers by quality and we do not forecast future trends.

---

## 4. Data Mining Objectives

Each business question becomes one data mining task, solved by one method of the module and checked by one measurable result.

| Business question | Data mining task | Method | Output |
|---|---|---|---|
| How do we make text usable by an algorithm? | Represent each abstract as a numerical vector | Preprocessing + TF-IDF | Document-term matrix |
| Which abstracts are similar? | Measure similarity between documents | Cosine, Euclidean and Jaccard distances | A justified distance choice |
| Which topics exist, and how large are they? | Group abstracts without labels | K-means, AGNES, DBSCAN | Clusters with their size |
| Which words define each topic? | Extract the most characteristic terms of each cluster | Top TF-IDF terms per cluster | A name for each topic |
| Which terms appear together? | Mine frequent word combinations | Apriori (support, confidence, lift) | Association rules |
| Can the text alone recover a paper's field? | Predict the category of an abstract from its nearest neighbours | k-NN with cosine distance | Accuracy and confusion matrix |
| Is the discovery correct? | Compare clusters with the official categories | Purity, Adjusted Rand Index, silhouette | A quality score |


**Key principle.** The official arXiv categories (cs.CV, cs.CL, cs.LG, cs.AI) are never given to the algorithms that build the clusters. They are used only at the end, as a hidden answer key. If the algorithms find the real fields without seeing them, the text alone carries the topic structure, which answers our research question. The k-NN step is the only place where the categories act as labels, and it serves to validate the text representation, not to build the topics.

**Type of task.** Clustering and association rule mining are unsupervised, because they use no labels. k-NN is the only supervised step, and it is used for validation. The labels appear only in the evaluation and in this validation.

---

## 5. Success Criteria

Success criteria are fixed before we run anything, so we do not choose metrics after seeing the results. Four kinds of criteria are used because one number cannot judge a topic discovery.

| Criterion | Metric | Good result |
|---|---|---|
| Cluster structure (internal quality) | Silhouette, Davies-Bouldin | Better than the other settings tested |
| Agreement with real fields (external quality) | Purity, ARI | Clearly above a random baseline |
| Meaning of topics (interpretability) | Top words + manual reading | Every main cluster can be named |
| Rules (association rules) | Support, confidence, lift | Lift above 1; rules make sense |

**Details:**

- **Internal quality.** Silhouette score measures how close a document is to its own cluster compared with other clusters (higher is better). Davies-Bouldin index measures how separated the clusters are (lower is better). Used to choose the number of clusters and to compare K-means, AGNES and DBSCAN.
- **External quality.** Purity is the share of documents in each cluster that belong to its dominant official category. ARI is the agreement between our clusters and the official categories, corrected for chance. The categories are used here only, never during clustering.
- **Interpretability.** Each cluster must receive a clear name from its top TF-IDF words. We read a sample of abstracts from each cluster to check the name is right. A cluster whose words cannot be named is counted as a failure.
- **Association rules.** We set minimum support and confidence, and keep rules with lift greater than 1 (a lift of 1 means no real link between the terms). We then check that the strongest rules are meaningful — for example terms of the same topic — and not just very frequent words.

**Realistic expectations.** We do not expect a perfect match with the official categories, for two reasons:
1. cs.LG and cs.AI overlap strongly, because many papers could belong to both and the authors choose the label themselves.
2. TF-IDF vectors have thousands of dimensions, so silhouette scores are usually low in absolute value, even for good clusters.

We judge results by comparison (between methods and values of k) and by interpretation, not by a fixed threshold copied from other domains. Numerical targets will be fixed after a first run and agreed within the team.

---

## 6. Assessment of the Situation

### Resources

| Resource | Detail |
|---|---|
| Data | arXiv Dataset (Cornell University, Kaggle), with title, abstract, categories and update date of about 2 million papers |
| Hardware | A standard laptop or Google Colab, with no GPU |
| Tools | Python, pandas, scikit-learn, NLTK or spaCy for text preprocessing, mlxtend for Apriori |
| Team and time | Two students and one semester, with a shared GitHub repository (one branch per person, merged into main) |

### Constraints

| Constraint | Detail |
|---|---|
| Size | The full file is about 1.8 GB, so we cannot cluster all papers. We work on a balanced sample of about 20,000 abstracts. |
| Cost of clustering | TF-IDF vectors have thousands of dimensions, and AGNES needs a distance matrix that grows with the square of the number of documents. The sample size must stay compatible with this. |
| Methods | Only the methods of the module are used (preprocessing, distances, clustering, association rules, k-NN). Supervised models from the Machine Learning module are not part of the scope, and k-NN is used only to validate the text representation. |
| Labels | Categories are chosen by the authors, so they are an imperfect answer key. |

### Assumptions

1. Papers about the same topic use similar vocabulary, so the text carries the topic structure.
2. The abstract is enough to represent a paper.

### Risks and planned responses

| Risk | Consequence | Planned response |
|---|---|---|
| cs.LG and cs.AI overlap strongly | Low agreement with the official labels | Report it as a limit, and also compare at the level of cs.CV, cs.CL and the general group |
| Generic academic words ("paper", "propose", "results") dominate the TF-IDF | Clusters that cannot be named | Add domain stopwords and set min_df and max_df thresholds |
| LaTeX symbols and noise in abstracts | Meaningless terms in the vocabulary | Clean formulas and special characters during preprocessing |
| High dimensionality | Distances become less discriminating, low silhouette | Choose cosine distance, limit the vocabulary size, justify each threshold |
| DBSCAN is sensitive to its parameters | Most points marked as noise | Choose epsilon with a k-distance plot and compare with K-means |
| Sampling bias | The sample does not represent the field | Balanced sample per category, and the choice is documented |


---

## 7. Scope and Methods

**In scope:**
- Text preprocessing of the abstracts and their representation with TF-IDF.
- Comparison of three distances (cosine, Euclidean and Jaccard) on the TF-IDF vectors.
- Clustering with three methods: K-means, AGNES and DBSCAN, and a comparison between them.
- Naming each cluster from its most characteristic terms.
- Mining of frequent word combinations with Apriori.
- k-NN with cosine distance, to check that the text alone carries enough information to recover the official categories.
- Evaluation of the clusters against the official arXiv categories.

**Out of scope:**
- Supervised models from the Machine Learning module (they could be added only as a comparison, not as part of the main work). k-NN is a method of this module and is not concerned by this exclusion.
- Deep learning and language models for text representation (embeddings), because the project focuses on the classical methods of the module.
- Ranking papers by quality, citations or authors.
- Forecasting future research trends. We only describe how topics evolve in our sample.

**Methods and why we use them:**

| Step | Method | Why this method |
|---|---|---|
| Text representation | TF-IDF | Gives more weight to words that are frequent in a document but rare in the corpus, so it highlights topic words |
| Similarity | Cosine distance (main choice), compared with Euclidean and Jaccard | Cosine compares the direction of the vectors, not their length, so long and short abstracts are comparable. The comparison with the two other distances justifies this choice |
| Clustering | K-means | Fast, gives a fixed number of topics, and its centers give the top terms |
| Clustering | AGNES (hierarchical) | Shows how topics merge into broader topics, which gives the relations between them |
| Clustering | DBSCAN | Finds dense groups without choosing k and marks isolated papers as noise |
| Word associations | Apriori | Finds terms that appear together, with support, confidence and lift |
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
| categories | Official labels, used only for the final evaluation and for the k-NN validation |
| update_date | Used to filter the period and to observe the evolution of topics |
| id | Unique identifier of each paper |

The other fields (authors, submitter, comments, journal reference, DOI, versions) are dropped because they do not describe the topic of the paper.

### Sampling strategy

| Setting | Choice |
|---|---|
| Categories | cs.CV, cs.CL, cs.LG and cs.AI, which are the main fields of AI. Papers are selected by their first (primary) category, so each paper belongs to one group. |
| Period | From 2018 to 2025, so the vocabulary reflects modern AI (transformers, large language models, diffusion), and the topics are comparable in time. |
| Size | About 5,000 abstracts per category, so about 20,000 in total. This size keeps the vectorization and clustering runnable on a laptop. |
| Random selection | Within each category, abstracts are drawn at random among all the papers of the period, not taken in the order of the file. The file is roughly ordered by date, so taking the first papers would concentrate the sample in the first months and would make any analysis over the years meaningless. |
| Balance | The same number per category, so that a large category such as cs.LG does not dominate the clusters. The consequence is that cluster sizes in our sample do not reflect the real size of each field, and we must say so when we interpret the topic sizes. |
| Cleaning | Duplicates and empty abstracts are removed before sampling. |

### Known limits of the data

- Labels are chosen by the authors, so they can be subjective, and cs.LG and cs.AI overlap.
- `update_date` is the date of the last update, not necessarily the first publication date.
- A sample of four categories does not cover all of AI (robotics, speech and other fields are left out).

### Data protection and files

The raw dataset is never pushed to GitHub. Only the script that builds the sample is shared, so both team members can recreate the same sample.


---

## 9. Deployment Plan

Deployment is the last CRISP-DM phase, but we plan it here so the project has a clear purpose. It describes how the results would be used outside the notebook.

**What is delivered:**

| Deliverable | Content |
|---|---|
| Topic table | For each topic, its name, its number of papers, and its top keywords |
| Visual topic map | A 2D plot of the abstracts colored by cluster, where close topics appear close together |
| Association rules | The strongest word combinations, ranked by lift |
| Topic evolution | A view of how the share of each topic changes over the years in our sample |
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
| Data understanding and sampling | Data understanding notebook | Description and exploration of the sample |
| Data preparation | Pre-Processing.ipynb | Clean text, TF-IDF matrix |
| Modelling | Modeling.ipynb | Distances, K-means, AGNES, DBSCAN, Apriori, k-NN |
| Evaluation | Evaluation.ipynb | Metrics, topic names, 2D map |
| Deployment | — | Topic table, map, report, and the dashboard if time allows |

**Distribution of phases:**

| Phase | Responsible | Main output |
|---|---|---|
| Business understanding | Wafae | Objectives, criteria, plan |
| Data understanding and sampling | Colleague | Filtered random sample of about 20,000 abstracts, exploration |
| Pre-processing | Wafae | Clean text, TF-IDF matrix |
| Modelling | Shared | Wafae: distances and K-means. Colleague: AGNES, DBSCAN, Apriori. Together: k-NN |
| Evaluation | Shared | Metrics, topic names, comparison table |
| Deployment | Shared | Topic table, map, report, and the dashboard if time allows |

**Final deliverables.** A clean notebook that runs from start to end (50 %) and a 10 to 15 page report in CRISP-DM structure (50 %).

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
