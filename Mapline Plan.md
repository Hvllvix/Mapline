# TopicAtlas

### Mining the hidden structure of AI research from arXiv abstracts

*Data Mining module project. Clustering, distances, association rules, emerging patterns and outlier detection, combined into one study.*

## Table of contents

1. [Executive summary](#1-executive-summary)
2. [What we improved](#2-what-we-improved)
3. [Research questions](#3-research-questions)
4. [Project at a glance](#4-project-at-a-glance)
5. [Data](#5-data)
6. [Preprocessing](#6-preprocessing)
7. [Pillar A: representations and distances](#7-pillar-a-representations-and-distances)
8. [Pillar B: clustering](#8-pillar-b-clustering)
9. [Pillar C: association rules](#9-pillar-c-association-rules)
10. [Pillar D: connecting clusters and associations](#10-pillar-d-connecting-clusters-and-associations)
11. [Pillar E: time and emerging patterns](#11-pillar-e-time-and-emerging-patterns)
12. [Pillar F: outliers and bridge papers](#12-pillar-f-outliers-and-bridge-papers)
13. [Experimental design](#13-experimental-design)
14. [Deliverables and figures](#14-deliverables-and-figures)
15. [Implementation skeleton](#15-implementation-skeleton)
16. [Plan and team split](#16-plan-and-team-split)
17. [Scope control](#17-scope-control)
18. [Risks and mitigations](#18-risks-and-mitigations)
19. [Mapping to the course syllabus](#19-mapping-to-the-course-syllabus)
20. [Report and presentation outline](#20-report-and-presentation-outline)
21. [References](#21-references)

## 1. Executive summary

There are hundreds of thousands of AI papers on arXiv and nobody can read them all. The original idea is to discover the research topics hidden in the abstracts and how they relate. That is a good question, but on its own it is just "run K-Means and print the top words", which is not enough for a data mining module.

TopicAtlas turns it into a complete data mining study built on one question:

> **What are the research topics in AI, how far apart are they, which concepts bind them together, and how is the landscape changing over time?**

Each part of that question maps to a core data mining task:

| Part of the question | Data mining task |
|:-|:-|
| What are the topics | Clustering (K-Means, hierarchical, density-based) |
| How far apart are they | Distance and similarity analysis |
| Which concepts bind them | Frequent itemsets and association rules |
| How is the landscape changing | Emerging pattern mining |
| Which papers do not fit | Outlier detection |

The clever part is that these are not five separate experiments. They are connected by a new **Topic Spread score** that tells us whether an association rule lives inside one topic or bridges several. Clusters give context to rules, and rules explain clusters.

## 2. What we improved

| Aspect | Original idea | TopicAtlas |
|:-|:-|:-|
| Topic discovery | One clustering run | Comparison of 3 representations, 4 distances and 4 algorithms with proper validation |
| Relations between topics | "How they relate" (vague) | Distance matrix, dendrogram, topic graph, statistical test of agreement |
| Associations | Not covered | FP-Growth on keyphrases, closed itemsets, lift, leverage, conviction |
| Time | Not covered | Emerging patterns, topic lifecycle (rising, stable, declining) |
| Outliers | Not covered | LOF, density scores, papers that sit between two topics |
| Evaluation | Not covered | Internal, external, stability, semantic coherence and a human labeled gold sample |
| Original contribution | None | Topic Spread score and cross-view agreement test (Mantel) |

## 3. Research questions

| ID | Question | Method | Output |
|:-|:-|:-|:-|
| RQ1 | Which representation, distance and algorithm yield the most coherent and stable topics? | Experimental grid and validation metrics | Ranked comparison table |
| RQ2 | How are topics arranged relative to each other? | Centroid distances, hierarchy, topic graph | Dendrogram, heatmap, graph |
| RQ3 | Which keyphrase associations exist, and which ones stay inside a topic versus bridge topics? | FP-Growth, lift, Topic Spread | Rule tables, bubble plot |
| RQ4 | Do topics close in text space also share strong associations? | Mantel test between distance matrices | Correlation and p-value |
| RQ5 | Which patterns and topics are emerging or fading? | Growth rate of itemsets, trend tests | Emerging pattern list, stream plot |
| RQ6 | Which papers are outliers or sit between topics? | LOF, bridge ratio, density scores | Case studies with titles |

## 4. Project at a glance

```mermaid
flowchart LR
    A[arXiv metadata] ==> B[Filter and sample]
    B ==> C[Clean text]
    C ==> D[Representations]
    C ==> E[Keyphrase transactions]

    subgraph CL[Clustering side]
        D ==> F[Clusters]
        F ==> I[Hierarchy and topic graph]
        F ==> K[Outliers and bridge papers]
    end

    subgraph AS[Association side]
        E ==> G[Frequent itemsets and rules]
        G ==> J[Emerging patterns]
    end

    F ==> H[Topic Spread score]
    G ==> H
    H ==> L[TopicAtlas report and interactive map]
    I ==> L
    J ==> L
    K ==> L
```

```mermaid
mindmap
  root((TopicAtlas))
    Data
      arXiv metadata
      Years 2016 to latest
      Eight CS and stat categories
    Distances
      Cosine
      Euclidean
      Jaccard
      Jensen Shannon
    Clustering
      K-Means
      Two level hierarchical
      HDBSCAN
      NMF baseline
    Associations
      FP-Growth
      Closed itemsets
      Lift and leverage
    Linking
      Topic Spread
      Topic graph
      Mantel test
    Time
      Emerging patterns
      Topic lifecycle
    Outliers
      LOF
      Bridge papers
```

## 5. Data

**Source.** The Cornell University arXiv metadata snapshot on Kaggle (one JSON record per paper). It is the standard dataset for this kind of work. As an alternative, the official arXiv API can be used for a smaller pull. Check the license on the dataset page and cite it in the report.

**Scope.**

| Setting | Choice |
|:-|:-|
| Categories | cs.AI, cs.LG, cs.CL, cs.CV, cs.NE, cs.RO, cs.IR, stat.ML |
| Years | 2016 to the latest snapshot |
| Working sample | About 100k abstracts, stratified by year with a cap per year so early years are not drowned out |
| Development sample | 20k abstracts for fast iteration |

**Fields used.**

| Field | Use |
|:-|:-|
| abstract | Main text for representations and keyphrases |
| title | Cluster interpretation (medoid titles) and case studies |
| categories | Weak labels for external validation and the cross-listing analysis |
| update_date or first version date | Time windows |

**Known caveats to state honestly in the report.**

- Only abstracts are used, not full text.
- Categories are chosen by the authors and are multi-label, so they are a sanity check and not ground truth. That is why we also build a small human labeled gold set (see section 8).
- Early and recent years are very unbalanced in raw arXiv, which is why we stratify.

## 6. Preprocessing

| Step | Detail | Why |
|:-|:-|:-|
| Cleaning | Remove LaTeX, URLs, numbers and extra whitespace, lowercase | Noise reduction |
| Language filter | Keep English abstracts | Consistent vocabulary |
| Stopwords | Standard list plus domain words such as paper, propose, show, results, method, approach | These words appear everywhere and flatten distances |
| Lemmatization | spaCy or NLTK | Merge word forms |
| Phrases | Bigrams and trigrams (for example "neural network", "reinforcement learning") | Multiword concepts carry the meaning in AI |
| Vocabulary pruning | Drop terms with document frequency below 20 or above 40 percent | Remove rare noise and generic terms |
| Weighting | TF-IDF with sublinear term frequency | Standard and strong baseline |
| Deduplication | Drop near duplicate abstracts (exact match or very high Jaccard on shingles) | Duplicates inflate support and bias clusters |

## 7. Pillar A: representations and distances

The distance is the heart of both clustering and neighbor analysis, so we study it explicitly and do not just pick one.

**Representations.**

| Name | Space | Dimension | Notes |
|:-|:-|:-|:-|
| TF-IDF | Sparse | Tens of thousands | Interpretable baseline |
| LSA | Dense | 150 | TruncatedSVD of TF-IDF, then L2 normalization |
| SBERT | Dense | 384 | Sentence embeddings, for example all-MiniLM-L6-v2 |
| NMF mixture | Dense, non negative | k topics | Used for probability based distances |

**Distances compared.**

| Distance | Applied to | When it makes sense |
|:-|:-|:-|
| Cosine | TF-IDF, LSA, SBERT | Text direction matters more than length |
| Euclidean | L2 normalized vectors | Equivalent in ranking to cosine on unit vectors, needed by Ward and K-Means |
| Jaccard | Keyphrase sets | Set overlap, no weights |
| Jensen Shannon | NMF topic mixtures | Symmetric divergence between distributions |

**Two small studies that make this pillar stand out.**

1. **Distance concentration.** In high dimensions, the gap between nearest and farthest neighbor shrinks. For a random sample of 2k papers, compute the relative contrast `(d_max - d_min) / d_min` for each representation and plot it against dimension. This justifies using LSA or embeddings before density based methods.
2. **Neighbor quality.** For each representation and distance, measure precision at 10: the fraction of a paper's 10 nearest neighbors that share its primary arXiv category. This evaluates distances independently from any clustering algorithm.

## 8. Pillar B: clustering

**Algorithms.**

| Algorithm | Space | Role | Notes |
|:-|:-|:-|:-|
| K-Means (mini batch, spherical via normalized vectors) | LSA, SBERT | Main partitioning method | Scales to full data |
| Two level hierarchical | Micro clusters then Ward or average linkage | Hierarchy of topics | Run K-Means with 200 micro clusters, then cluster the centroids. Scalable and gives a dendrogram |
| HDBSCAN | UMAP reduced space (about 10 dimensions) | Density based, finds noise | No need to choose k, handles uneven topic sizes |
| NMF | TF-IDF | Soft topic baseline | Comparison point, not distance based |

**Choosing the number of clusters.** Elbow on inertia, silhouette on a 10k sample, Davies-Bouldin, and stability. Two granularity levels: macro (about 15 to 40 topics) and micro (about 200 subtopics).

**Validation layers.**

| Layer | Metric | What it tells us |
|:-|:-|:-|
| Internal | Silhouette, Davies-Bouldin, Calinski-Harabasz | Compactness and separation |
| Stability | Mean adjusted Rand index over 20 runs on 80 percent subsamples | Are topics reproducible |
| External | NMI, ARI, homogeneity, completeness against primary category | Agreement with a weak label |
| Semantic | NPMI coherence of the top 10 terms per topic | Are topics human interpretable |
| Human | 300 abstracts labeled independently by both of us, Cohen's kappa for agreement, then ARI and NMI against the gold labels | A small but real ground truth |

**Interpreting each cluster.**

- Top terms (mean TF-IDF or class based TF-IDF)
- Five medoid titles (papers closest to the centroid)
- Top closed frequent itemsets (from Pillar C)
- Distribution over arXiv categories and over years
- A short manual name, for example "Diffusion models for image generation"

## 9. Pillar C: association rules

**Transactions.** One paper is one transaction. We use several views.

| View | Items | Question it answers |
|:-|:-|:-|
| Keyphrases (main) | Top 10 TF-IDF keyphrases per abstract, document frequency at least 50 | Which concepts co-occur |
| Categories | arXiv categories of each paper (cross-listing) | Which fields are tied together |
| Task and method (stretch) | Dictionary of about 50 tasks and 50 methods | Which methods go with which tasks |

**Mining.** FP-Growth (faster than Apriori on large data), then rule generation.

| Parameter | Starting value | Reason |
|:-|:-|:-|
| Minimum support | 0.2 percent (200 papers on 100k) | Keeps patterns meaningful, tune with the itemset count |
| Maximum itemset length | 4 | Readability and speed |
| Minimum confidence | 0.5 | Reliable rules |
| Minimum lift | 1.5 | Remove accidental co-occurrence |

**Metrics.**

```text
support(X)        = |{t : X subset of t}| / N
confidence(X->Y)  = support(X u Y) / support(X)
lift(X->Y)        = confidence(X->Y) / support(Y)
leverage(X->Y)    = support(X u Y) - support(X) * support(Y)
conviction(X->Y)  = (1 - support(Y)) / (1 - confidence(X->Y))
```

**Keeping rules interesting and not trivial.**

- Mine **closed itemsets** to remove redundant sub-patterns.
- Drop rules whose consequent is a generic word.
- Rank by lift and leverage, not by confidence alone.
- Group near duplicate rules, for example rules that differ by plural form.
- Report rule counts before and after each filter. That table is a good methodological result by itself.

Rule shape we expect to see, as an illustration only (to be verified on the data): `{self supervised, contrastive} -> {representation learning}`.

## 10. Pillar D: connecting clusters and associations

This is the original contribution of the project.

### 10.1 Topic Spread score

For an itemset X, let `p_X` be the distribution of the papers that contain X over the k macro clusters.

```text
Spread(X) = H(p_X) / log(k)        (entropy, normalized to the range 0 to 1)
```

A score near 0 means the pattern lives in one topic. A score near 1 means it appears evenly across many topics.

| | **Low spread** | **High spread** |
|:-|:-|:-|
| **High lift** | Topic signature: a pattern that defines one topic | **Bridge concept**: a strongly associated idea that connects topics |
| **Low lift** | Weak local pattern, usually noise | Generic vocabulary, usually removed |

The top right cell is the interesting one: concepts that are strongly associated and still shared between several topics. They explain how fields cross-fertilize, for example a method born in one area that spreads into others.

### 10.2 Topic graph

Nodes are macro topics (size is the number of papers). We build two graphs on the same nodes:

- **Geometry graph:** edge weight is the cosine similarity between centroids, keeping the k nearest neighbors per node.
- **Association graph:** edge weight is the number or total lift of rules whose items fall in two different topics.

```mermaid
graph LR
    CV((Vision)) ===|geometry| DIF((Diffusion))
    CV ===|geometry| SSL((Self supervised))
    SSL ===|rules| NLP((Language models))
    NLP ===|geometry| RL((Reinforcement learning))
    RL ===|rules| ROB((Robotics))
    CV ===|rules| ROB
```

*Illustrative mock-up of the graph. The real topics and edges come from the data.*

### 10.3 Cross-view agreement (RQ4)

Do topics that are close in text space also share strong associations? We compare the two topic by topic distance matrices with a **Mantel test** (permutation based correlation of distance matrices). A significant positive correlation says the two views tell the same story. A weak one is also interesting: it says associations reveal links that plain text distance misses.

### 10.4 Rule based labeling

Each cluster is also described by its top closed itemsets, which gives sharper and more readable labels than single words.

## 11. Pillar E: time and emerging patterns

```mermaid
timeline
    title Time windows for emerging pattern mining
    2016 to 2018 : T1 baseline window
    2019 to 2021 : T2 transition window
    2022 to latest : T3 recent window
```

**Topic lifecycle.** Using the global clustering, compute the share of each topic per year. Apply the Mann-Kendall trend test and the Theil-Sen slope to label each topic as rising, stable or declining. A stream (stacked area) plot shows the whole landscape moving.

**Emerging patterns.** Growth rate of an itemset X between two windows:

```text
GR(X) = support_T_new(X) / support_T_old(X)
```

- X is **emerging** if `GR(X) >= 3` and its support in the new window is above the minimum.
- X is a **jumping emerging pattern** if its support in the old window is zero.
- Use a small smoothing constant to avoid division by zero.

**Rule drift.** Compare rules mined separately in T1 and T3: which rules appear, which vanish, and which change their confidence.

## 12. Pillar F: outliers and bridge papers

| Method | Space | Finds |
|:-|:-|:-|
| Local Outlier Factor | LSA, cosine, 30 neighbors | Papers in sparse regions (unusual content) |
| Distance to nearest centroid | Macro clusters | Papers poorly explained by any topic |
| Bridge ratio `d1 / d2` | Distances to the two nearest centroids | Papers sitting between two topics (ratio close to 1) |
| HDBSCAN noise and outlier scores | UMAP space | Density based outliers |

**Validation.** A claim like "outliers are interdisciplinary" should be tested. Compare the share of papers cross-listed in three or more categories among the top 1 percent outliers versus the rest (enrichment ratio, Mann-Whitney test). Then read and report 10 to 15 case studies with titles.

## 13. Experimental design

```mermaid
flowchart LR
    R[Representation] ==> M[Distance]
    M ==> A[Algorithm]
    A ==> V[Validation layers]
    V ==> S[Ranked results table]
```

**Grid.**

| Axis | Values |
|:-|:-|
| Representation | TF-IDF, LSA, SBERT |
| Distance | Cosine, Euclidean, Jaccard (keyphrase sets), Jensen Shannon (NMF) |
| Algorithm | K-Means, two level hierarchical, HDBSCAN, NMF |

Not every combination is valid (Jaccard needs sets, Jensen Shannon needs distributions). The valid ones form a compact table of about 10 to 14 configurations.

**Baselines and controls.**

- Random labels with the same cluster sizes (lower bound for all metrics).
- Category labels used as a pseudo clustering (what the existing taxonomy already gives).
- Shuffled transactions to estimate how many rules appear by chance at our thresholds.

**Ablations.**

- With and without bigrams.
- With and without domain stopwords.
- LSA dimension 50, 100, 150, 300.
- Minimum support sensitivity curve (itemset count versus support).

**Hypotheses to test, not claims.**

- H1: SBERT with cosine gives the best external agreement and coherence, TF-IDF gives the most interpretable keyword labels.
- H2: HDBSCAN gives tighter topics but labels a large share of papers as noise.
- H3: Bridge concepts exist and are more cross-listed than topic signatures.
- H4: Emerging patterns concentrate in a few rising topics.

**Reproducibility.** Fixed random seeds, a single config file for all parameters, pinned package versions, cached intermediate matrices.

## 14. Deliverables and figures

| # | Figure or table | Content |
|:-|:-|:-|
| F1 | Pipeline diagram | Section 4 |
| F2 | Distance concentration plot | Relative contrast versus dimension |
| F3 | Neighbor quality bars | Precision at 10 per representation and distance |
| F4 | Grid results table | All validation metrics per configuration |
| F5 | Interactive UMAP map | Papers colored by topic, hover shows the title, built with Plotly (HTML file) |
| F6 | Dendrogram and cluster distance heatmap | Topic hierarchy and proximity |
| F7 | Topic cards | Top terms, medoid titles, top itemsets, category mix |
| F8 | Rule bubble plot | Support versus lift, color is Topic Spread |
| F9 | Topic graph | Geometry graph and association graph side by side |
| F10 | Stream plot | Topic shares per year |
| F11 | Emerging pattern bars | Top itemsets by growth rate |
| F12 | Outlier case studies | Table of titles with scores |

**Final deliverables.** Report (PDF), slides, GitHub repository, interactive map (HTML), cached results.

## 15. Implementation skeleton

**Stack.** Python, pandas, scikit-learn, mlxtend (FP-Growth), sentence-transformers, umap-learn, hdbscan, scipy, networkx, plotly, matplotlib, spaCy or NLTK.

**Repository layout.**

```text
topicatlas/
  README.md
  config.yaml
  data/              raw and processed, ignored by git
  notebooks/
    01_eda_and_cleaning.ipynb
    02_representations_and_distances.ipynb
    03_clustering_grid.ipynb
    04_association_rules.ipynb
    05_spread_graph_mantel.ipynb
    06_time_and_emerging_patterns.ipynb
    07_outliers.ipynb
  src/
    preprocess.py
    represent.py
    cluster.py
    rules.py
    evaluate.py
    viz.py
  reports/           figures and final report
```

**Representations.**

```python
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import Normalizer
from sklearn.pipeline import make_pipeline

tfidf = TfidfVectorizer(ngram_range=(1, 2), min_df=20, max_df=0.4,
                        sublinear_tf=True, stop_words=list(STOPWORDS))
X = tfidf.fit_transform(df["clean_text"])            # sparse, rows are L2 normalized

lsa = make_pipeline(TruncatedSVD(n_components=150, random_state=42),
                    Normalizer(copy=False))
Z = lsa.fit_transform(X)                             # dense, unit length rows
```

**Clustering and validation.**

```python
from sklearn.cluster import MiniBatchKMeans
from sklearn.metrics import (silhouette_score, davies_bouldin_score,
                             normalized_mutual_info_score, adjusted_rand_score)

km = MiniBatchKMeans(n_clusters=30, n_init=10, batch_size=4096, random_state=42)
labels = km.fit_predict(Z)

idx = np.random.default_rng(0).choice(len(Z), 10_000, replace=False)
sil = silhouette_score(Z[idx], labels[idx], metric="cosine")
dbi = davies_bouldin_score(Z, labels)
nmi = normalized_mutual_info_score(df["primary_cat"], labels)


def stability(Z, k, runs=20, frac=0.8, seed=0):
    rng = np.random.default_rng(seed)
    ref = MiniBatchKMeans(n_clusters=k, n_init=10, random_state=seed).fit(Z)
    scores = []
    for r in range(runs):
        sub = rng.choice(len(Z), int(frac * len(Z)), replace=False)
        m = MiniBatchKMeans(n_clusters=k, n_init=10, random_state=r + 1).fit(Z[sub])
        scores.append(adjusted_rand_score(ref.predict(Z[sub]), m.labels_))
    return np.mean(scores), np.std(scores)
```

**Scalable hierarchy (micro clusters, then dendrogram).**

```python
from scipy.cluster.hierarchy import linkage, fcluster, cophenet
from scipy.spatial.distance import pdist

micro = MiniBatchKMeans(n_clusters=200, n_init=5, random_state=42).fit(Z)
D = pdist(micro.cluster_centers_, metric="cosine")
tree = linkage(D, method="average")
macro_of_micro = fcluster(tree, t=30, criterion="maxclust")
macro_labels = macro_of_micro[micro.labels_]         # topic of each paper
coph, _ = cophenet(tree, D)                          # how faithful the tree is
```

**Association rules.**

```python
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import fpgrowth, association_rules

te = TransactionEncoder()
onehot = te.fit(transactions).transform(transactions, sparse=True)
basket = pd.DataFrame.sparse.from_spmatrix(onehot, columns=te.columns_)

freq = fpgrowth(basket, min_support=0.002, use_colnames=True, max_len=4)
# newer mlxtend versions also require num_itemsets=len(basket)
rules = association_rules(freq, metric="lift", min_threshold=1.5)
rules = rules[rules["confidence"] >= 0.5]
```

**Topic Spread, growth rate and bridge ratio.**

```python
from scipy.stats import entropy
from sklearn.metrics.pairwise import cosine_distances

col_idx = {item: i for i, item in enumerate(te.columns_)}

def topic_spread(itemset, labels, k):
    cols = [col_idx[i] for i in itemset]
    mask = np.asarray(onehot[:, cols].sum(axis=1)).ravel() == len(cols)
    p = np.bincount(labels[mask], minlength=k) / mask.sum()
    return entropy(p, base=2) / np.log2(k)           # 0 = one topic, 1 = uniform


def growth_rate(supp_old, supp_new, n_old):
    eps = 1.0 / n_old                                # smoothing for jumping patterns
    return (supp_new + eps) / (supp_old + eps)


d = cosine_distances(Z, km.cluster_centers_)
d.sort(axis=1)
bridge_ratio = d[:, 0] / d[:, 1]                     # close to 1 = between two topics
```

**Outliers.**

```python
from sklearn.neighbors import LocalOutlierFactor

lof = LocalOutlierFactor(n_neighbors=30, metric="cosine", n_jobs=-1)
lof.fit_predict(Z)                                   # use a 50k sample if memory is tight
outlier_score = -lof.negative_outlier_factor_
```

## 16. Plan and team split

Adjust the start date to the real deadline. The plan below assumes about six weeks.

```mermaid
gantt
    title TopicAtlas plan
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    section Data
    Download, filter, sample             :a1, 2026-11-23, 4d
    Cleaning and keyphrases              :a2, after a1, 5d
    section Distances and clustering
    Representations and distance study   :b1, after a2, 5d
    Clustering grid and validation       :b2, after b1, 8d
    Human gold sample                    :b3, after a2, 6d
    section Associations
    Transactions and FP-Growth           :c1, after a2, 7d
    Spread, graph and Mantel test        :c2, after b2, 5d
    section Time and outliers
    Emerging patterns and trends         :d1, after c1, 5d
    Outlier detection and case studies   :d2, after b2, 5d
    section Wrap up
    Figures and interactive map          :e1, after c2, 5d
    Report and slides                    :e2, after e1, 6d
```

**Suggested split for two people.**

| Person | Main ownership | Shared |
|:-|:-|:-|
| Person A | Data, preprocessing, representations, clustering grid, validation, gold sample | Reading and labeling the gold sample together |
| Person B | Transactions, FP-Growth, Topic Spread, Mantel test, emerging patterns, outliers | Interpreting results and writing the discussion together |

Both: weekly sync, shared repo, one person reviews the other's code before it is merged, report writing split by section.

## 17. Scope control

| Level | Content |
|:-|:-|
| **Must have** | Preprocessing, TF-IDF and LSA, K-Means and hierarchical clustering, internal and external validation, FP-Growth rules on keyphrases, Topic Spread, topic cards, basic emerging patterns, report |
| **Should have** | SBERT, HDBSCAN, stability analysis, human gold sample, Mantel test, topic graph, LOF outliers, interactive map |
| **Nice to have** | NMF baseline with Jensen Shannon, task and method rules, rule drift analysis, shuffled transaction control, rule based topic labels |

If time runs short, cut from the bottom of the table up. The must have level is already a complete data mining project.

## 18. Risks and mitigations

| Risk | Impact | Mitigation |
|:-|:-|:-|
| Too many rules, mostly trivial | Results unreadable | Closed itemsets, lift and leverage filters, generic word filter, shuffled control |
| Hierarchical clustering does not scale | Cannot run on 100k | Two level approach on 200 micro centroids |
| Density clustering fails in high dimension | Everything is noise | UMAP or LSA reduction first, tune min cluster size, report the noise share |
| Categories are a weak ground truth | Misleading external scores | Add the human gold sample and say clearly what the categories are |
| Limited RAM or compute | Slow iteration | Development sample, sparse matrices, mini batch methods, cached matrices |
| SBERT embedding takes long | Delay | Run on the 20k sample first, run the full set once, cache to disk |
| Results look random | Weak story | Report the random and category baselines, discuss honestly |
| Scope creep | Missed deadline | Follow the must have list first |

## 19. Mapping to the course syllabus

| Syllabus topic | Where it appears |
|:-|:-|
| Data cleaning and preprocessing | Section 6 |
| Feature extraction and dimensionality reduction | TF-IDF, LSA, UMAP (sections 6 to 8) |
| Similarity and distance measures | Section 7 (cosine, Euclidean, Jaccard, Jensen Shannon, distance concentration) |
| Partitioning clustering | K-Means (section 8) |
| Hierarchical clustering | Two level approach and dendrogram (section 8) |
| Density based clustering | HDBSCAN (section 8) |
| Cluster validation | Internal, external, stability, semantic, human (section 8) |
| Frequent itemsets and association rules | FP-Growth, closed itemsets, lift, leverage (section 9) |
| Emerging patterns | Growth rate and jumping patterns (section 11) |
| Outlier detection | LOF, bridge ratio, density scores (section 12) |
| Evaluation and statistical testing | Mantel test, Mann-Kendall, Mann-Whitney, baselines (sections 10 to 13) |

## 20. Report and presentation outline

**Report (about 12 to 15 pages).**

1. Introduction and research questions
2. Related work (topic modeling, clustering of scientific text, pattern mining)
3. Data and preprocessing
4. Methods: representations and distances, clustering, association rules, Topic Spread, temporal and outlier analysis
5. Experimental setup and metrics
6. Results, one subsection per research question
7. Discussion, limitations and threats to validity
8. Conclusion and future work
9. References and appendix (parameters, extra figures)

**Presentation (10 slides).**

1. The problem and the question
2. The data
3. Pipeline overview
4. Distances: what we compared
5. Clustering results and validation
6. The topic map (interactive demo)
7. Association rules and bridge concepts
8. Emerging patterns over time
9. Outliers and surprising papers
10. Conclusions and limits

## 21. References

- Agrawal, R. and Srikant, R. (1994). Fast algorithms for mining association rules. VLDB.
- Han, J., Pei, J. and Yin, Y. (2000). Mining frequent patterns without candidate generation. SIGMOD.
- Dong, G. and Li, J. (1999). Efficient mining of emerging patterns: discovering trends and differences. KDD.
- Ester, M., Kriegel, H.-P., Sander, J. and Xu, X. (1996). A density based algorithm for discovering clusters in large spatial databases with noise. KDD.
- Campello, R., Moulavi, D. and Sander, J. (2013). Density based clustering based on hierarchical density estimates. PAKDD.
- Breunig, M., Kriegel, H.-P., Ng, R. and Sander, J. (2000). LOF: identifying density based local outliers. SIGMOD.
- Rousseeuw, P. (1987). Silhouettes: a graphical aid to the interpretation and validation of cluster analysis. Journal of Computational and Applied Mathematics.
- Reimers, N. and Gurevych, I. (2019). Sentence-BERT: sentence embeddings using Siamese BERT networks. EMNLP.
- McInnes, L., Healy, J. and Melville, J. (2018). UMAP: uniform manifold approximation and projection for dimension reduction. arXiv.
- Roder, M., Both, A. and Hinneburg, A. (2015). Exploring the space of topic coherence measures. WSDM.
- Beyer, K. et al. (1999). When is nearest neighbor meaningful? ICDT.
- Mantel, N. (1967). The detection of disease clustering and a generalized regression approach. Cancer Research.
- Cornell University. arXiv Dataset (Kaggle). Check the license on the dataset page.
