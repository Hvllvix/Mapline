# Mission

You are going to write the final report of a data mining project as a complete LaTeX document, and compile it to a PDF. This is the most important deliverable of the project. I want a report that reads like a polished master's thesis chapter: detailed, argued, visual, and rich. The length does not matter, depth and quality do. Work like the best technical writer and data scientist you can be, and finish everything yourself without asking me questions, except for the cover information below if a field is still empty.

I will attach three kinds of input: `EvaluationResults.json` (every measured result of the project), `tree.txt` (the repository structure), and a folder of PNG figures exported from my notebooks (names listed in section 5).

# 1. The project

**Mapline** maps the landscape of AI research from arXiv abstracts. The question it answers: can unsupervised and supervised methods recover, describe and relate the research topics of AI from the text of abstracts alone, and do the results agree with the official arXiv categories?

Pipeline, in the order the notebooks run (the repository tree shows the same order):
1. **Pre-Processing**: the raw arXiv metadata is cleaned and split into a working sample (99,989 abstracts after removing empty ones) and a development sample. Abstracts are vectorized with TF-IDF (76,666 terms), stored as sparse matrices.
2. **Modeling-KMeans**: K-means with cosine geometry, K = 18 topics, random state 205. The notebook compares cosine and Jaccard distances, chooses K from silhouette, Davies-Bouldin and relative gain, checks stability across seeds, names the topics from their top terms, studies cohesion, topic similarity and topic evolution over the years, and validates the clusters against the official arXiv categories (purity, adjusted Rand index and related scores). A t-SNE map visualizes the topics.
3. **Modeling-kNN**: a k-nearest-neighbours classifier predicts the official primary category from the abstract, with cosine and Jaccard compared, a weighted vote, k chosen on a validation set, and a final test evaluation. Three label definitions are used: strict (the prediction equals the primary category), lenient (the prediction is any category listed on the paper), and coarse (broad groups of categories).
4. **Modeling-Apriori**: association rules over the vocabulary, with Apriori compared against FP-Growth (mlxtend), a support sweep, global rules, and topic-specific rules with an enrichment measure.
5. **Evaluation**: loads all saved results, recomputes the headline numbers, judges them against explicit success criteria, and writes `EvaluationResults.json`.

I do not remember every number, and you must not either. Every number in the report comes from the JSON or from a figure (see the data rules).

# 2. Cover information (use exactly this, do not invent anything else)

- Title: Mapline: Mapping the Landscape of AI Research from arXiv Abstracts
- Authors: [FILL: author names]
- Module / course: [FILL: module name]
- Institution: [FILL: university and programme]
- Supervisor: [FILL or leave out if empty]
- Academic year: 2026/2027
- Language: English

If a field still says FILL, leave a clean empty placeholder in the LaTeX and list it at the end of your answer. Never invent names.

# 3. Hard style rules (non negotiable)

1. **No emojis**, anywhere, in any file you create.
2. **No dashes used as punctuation.** Do not use the em dash, the en dash, or double or triple hyphens in prose, captions, table cells or titles. In LaTeX that means no `---`, no `--`, and no Unicode dash characters. Write ranges as "from 2 to 5", join clauses with commas, colons, semicolons or parentheses. Hyphens inside compound words (k-nearest, cross-validation) and the minus sign of negative numbers in math mode (`$-0.12$`) are fine. Avoid command line examples with double hyphens; if one is truly needed, put it inside a verbatim environment.
3. **Fill the page.** I do not want skinny tables or skinny plots:
   - Every figure uses the full text width (`width=\textwidth`). My notebook figures are wide (20 by 4 or 20 by 10 inches), so they must be placed one per row, at full width, never shrunk into a narrow column. Two figures side by side are allowed only if each is genuinely a half-width design.
   - Every table spans the full text width: use `tabularx` with `X` columns (or `tabular*`) so the table touches both margins; use `\small` or `\footnotesize` for wide tables and `longtable` for long ones. Landscape pages (`pdflscape`) for very wide tables are welcome.
   - Use narrow margins (about 2.2 cm) to give content room.
   - Avoid large white gaps from floats (`placeins`, `[!htbp]`, sensible ordering).
4. **Rich and argued.** Every table and figure must come with prose that explains: what it shows, how to read it, what the numbers mean, why the method was chosen over alternatives, and what it implies for the research question. Give reasons and arguments, compare alternatives, state trade-offs and be honest about weaknesses. Use captions of one to three sentences, not labels.
5. Consistent, elegant look: one colour palette across all generated plots and tables, `booktabs` rules, light row shading where it helps reading, `tcolorbox` boxes for key findings, running headers, a title page, abstract, table of contents, list of figures, list of tables.

# 4. Data rules (this is where reports usually go wrong)

- **Every number must come from `EvaluationResults.json`.** Do not type results from memory and do not round in your head. Write one Python script (`build_assets.py`) that reads the JSON and generates: (a) a `numbers.tex` file of `\newcommand` macros for every number quoted in the prose, so the text and the tables can never disagree; (b) all LaTeX tables as `.tex` files in `tables/`; (c) all generated plots in `figures/` as PDF or high resolution PNG. The prose then uses the macros.
- Fix one rounding policy and state it once (for example scores to 3 decimals, percentages to 1 decimal) and apply it everywhere.
- First inspect the JSON completely and print an inventory of every key and its shape. Handle odd key names (they contain spaces, brackets and symbols), missing values and NaN safely.
- If the narrative needs a number the JSON does not hold, either compute it from the JSON, read it from a figure only if it is clearly legible, or say plainly in the text that it is not reported. List such gaps at the end under "Data requests". Never invent a value, a reference, or a result.
- After generating, write a verification step that checks that every number printed in the generated tables equals the JSON value, and fail loudly if not.

## Structure of `EvaluationResults.json`

Top-level sections and their contents:
- `Meta`: project name, random state, number of abstracts, empty abstracts removed, vocabulary terms, number of clusters, input signature.
- `Data`: abstracts per primary category, abstracts per year.
- `KMeans`: K; silhouette (cosine, sample of 10,000 abstracts); Davies-Bouldin; percentage of negative silhouettes; `Selection` (scores per candidate K); `Topics` (topic table with names and top terms); `Topic quality` (per topic); `Weak topics`; `Composition (% of cluster)` (official categories inside each topic); `Share per year (%)`; `Change between first and last year`; `Closest topic pairs`; `Mean similarity to the other topics`; `External agreement` with `Scores`, `Per topic`, `Purity (any listed category)` and `Largest category share (%)`.
- `KNN`: `Saved scores` and `Report` (per category precision, recall, F1); `Accuracy` with `Strict`, `Lenient` and `Coarse`; `Baselines` (always the largest category, random by category share, lenient accuracy of a constant answer); `Confusion matrix (abstracts)` and its percentage version; `Ten largest confusions`; `Recall by category (%)`; `Accuracy by confidence quartile`; `Accuracy by year`.
- `Apriori`: number of global rules, counts by minimum lift, `Top global rules by lift`, number of topic-specific rules, topics with and without a rule, rules per topic, `Best rule per topic`, `All topic-specific rules`.
- `Success criteria`: a list of records with Criterion, Metric, Result, Reference and Verdict. This is the backbone of the final verdict chapter.

# 5. Figures from my notebooks

All images are PNG files that I will place in `figures/` next to the main `.tex` file. Use exactly these names. Give each one its own place in the argument, a full-width float, a detailed caption, and a paragraph of reading and interpretation. Read the images yourself (you can view them) so that your description of what they show is accurate; quote a number from an image only when it is clearly legible, otherwise describe the pattern qualitatively.

| File | Source (notebook, step) | What it shows |
| --- | --- | --- |
| `pipeline.png` | Pre-Processing | Diagram of the full pipeline |
| `CategoryDistribution.png` | Pre-Processing | Abstracts per primary category |
| `YearDistribution.png` | Pre-Processing | Abstracts per year |
| `MatrixStats.png` | Pre-Processing | TF-IDF matrix statistics |
| `TopTermsOverall.png` | Pre-Processing | Most important terms overall |
| `TopTermsByCategory.png` | Pre-Processing | Most important terms per category |
| `DistanceAgreement.png` | KMeans, 1.2 | Agreement between cosine and Jaccard distance rankings |
| `DistanceHistograms.png` | KMeans, 1.3 | Distribution of the pairwise distances |
| `DistanceNeighbours.png` | KMeans, 1.3 | Neighbour agreement across distance metrics, by rank |
| `KSelection.png` | KMeans, 2.1 | Cluster sizes, relative gain of each step, silhouette against Davies-Bouldin (choice of K) |
| `KStability.png` | KMeans, 2.2 | K-means stability across random seeds |
| `KCandidateTerms.png` | KMeans, 2.2 | Top terms of the largest clusters for K = 10, 18 and 24 |
| `ClusterSizes.png` | KMeans, 3.3 | Abstracts per topic, shares and cumulative coverage |
| `TopicTerms.png` | KMeans, 3.4 | Characteristic terms of each of the 18 topics |
| `ClusterSilhouette.png` | KMeans, 3.5 | Cohesion: similarity to the centre, silhouette per cluster, negative silhouettes, size against silhouette |
| `TopicSimilarity.png` | KMeans, 3.6 | Similarity between topics, topic tree, closest pairs |
| `TopicEvolution.png` | KMeans, 3.7 | Share of each topic per year and the topics that change most |
| `TopicComposition.png` | KMeans, 4.1 | Official categories inside each topic, purity per topic |
| `PurityLabels.png` | KMeans, 4.2 | Purity under two label definitions against a random baseline |
| `TopicMap.png` | KMeans, 6.2 | t-SNE map of the topics (10,000 abstracts) |
| `TopicMapContext.png` | KMeans, 6.3 | The map coloured by category, by year, and the generic cluster |
| `KNNValidation.png` | kNN, 2.1 | Validation neighbour similarity and category agreement by neighbour rank |
| `KNNKSweep.png` | kNN, 2.3 | Validation score for each k and the gain from the weighted vote |
| `KNNMetrics.png` | kNN, 4.1 | Cosine against Jaccard on the validation set |
| `KNNMetricGap.png` | kNN, 4.2 | Difference between cosine and Jaccard |
| `KNNTestScores.png` | kNN, 3.2 | Test accuracy, macro-F1 and F1 per category, with baselines |
| `KNNCategoryScores.png` | kNN, 3.3 | Precision and recall per category, official against predicted volumes |
| `KNNConfusions.png` | kNN, 5.1 | Most frequent confusions between categories |
| `KNNLabelDefinitions.png` | kNN, 5.2 | Accuracy under strict, lenient and coarse labels, broad-group confusion |
| `KNNRecall.png` | kNN, 5.2 | Strict and lenient recall per category |
| `KNNConfidence.png` | kNN, 5.3 | Confidence and accuracy by quartile, vote shares, accuracy against coverage |
| `KNNConstantBaseline.png` | kNN, 5.5 | Constant-answer baselines against k-NN |
| `AprioriTransactions.png` | Apriori, 1.3 | Transaction size, cumulative size and item frequency by rank |
| `AprioriSupport.png` | Apriori, 2.1 | Itemset counts, runtime and growth by minimum support |
| `AprioriVsFPGrowth.png` | Apriori, 2.3 | Runtime, itemsets found, speed-up and agreement of the two algorithms |
| `FPGrowthLowSupport.png` | Apriori, 2.4 | FP-Growth at lower support levels |
| `GlobalRules.png` | Apriori, 3.1 | Rule counts by lift, support against confidence, lift distribution |
| `TopicRules.png` | Apriori, 4.1 | Topic rules mined and kept, enrichment and lift, most enriched rules |
| `EvalTopicQuality.png` | Evaluation, 1.1 | Silhouette by topic, negative silhouettes, size against silhouette |
| `EvalPurity.png` | Evaluation, 2.1 | Purity against the random level |
| `EvalAgreement.png` | Evaluation, 2.2 | Agreement of each topic with the official categories |
| `KNNConfusionMatrix.png` | Evaluation, 3.1 | Confusion matrix (%), top confusions, confidence quartiles, accuracy by year |
| `EvalRules.png` | Evaluation, 3.2 | Topic-specific rules per topic, lift of the global rules |
| `EvalBestRules.png` | Evaluation, 3.2 | Enrichment and lift of the best rule of each topic |
| `SuccessVerdicts.png` | Evaluation, 4.1 | Verdicts by group of criteria and overall |

**Robustness requirement:** define a macro (for example `\safefigure{name}{caption}{label}`) that includes the image at full width when `figures/name.png` exists, and otherwise draws a clearly visible placeholder box with the file name and writes a warning to the log, so the document always compiles. At the end of your answer, list every figure that was missing.

In addition to my figures, **generate your own plots and tables from the JSON** wherever they add insight that my notebooks do not show. Good candidates: a heatmap of the topic composition (official category by topic, from `Composition (% of cluster)`), topic share per year as a stacked area chart, the full confusion matrix as an annotated heatmap, per-category precision, recall and F1 as grouped bars, k-NN accuracy against its three baselines, the success-criteria dashboard, the top global and topic rules by lift as horizontal bars, topic quality as a scatter of size against silhouette with labels. All generated plots must be wide (aspect close to 5:1 or 2:1), fill the text width, use one palette, have readable fonts (at least 9 pt when placed), axis labels with units, and titles that state the finding. No chart junk, no default matplotlib look.

# 6. Report structure (adapt and extend, but cover all of it)

1. Title page, abstract (what was done, key numbers, main conclusion), table of contents, lists of figures and tables.
2. **Introduction**: motivation, problem statement, research question, objectives, contributions, reading guide.
3. **Background**: TF-IDF, cosine and Jaccard distance, K-means, silhouette, Davies-Bouldin, purity and adjusted Rand index, k-NN with weighted voting, precision, recall, F1, macro averaging, Apriori, FP-Growth, support, confidence, lift, enrichment. Keep each concept precise, with the formula and the reason it is used here.
4. **Data and pre-processing**: the corpus, categories, years, cleaning decisions and their justification, TF-IDF settings, the matrix statistics, working and development samples, class imbalance and what it implies for evaluation.
5. **Methodology and design decisions**: the pipeline diagram and a justification of each choice against its alternatives (why cosine, why K-means, why K = 18, why k-NN, why a weighted vote, why topic-level rules).
6. **Topic discovery with K-means**: metric choice, selection of K with all evidence, stability, the final model, a full topic table (name, size, quality, top terms), cohesion, relations between topics, evolution over the years with the topics that grow and shrink, the map, weak topics and the generic cluster.
7. **External validation against the official categories**: purity, adjusted Rand index and related scores against the random baseline, composition of the topics, per-topic agreement, where and why the unsupervised topics disagree with the official taxonomy.
8. **Classification with k-NN**: split, choice of k, cosine against Jaccard, weighted vote, the test results, the three label definitions and why each exists, baselines, per-category analysis, the confusion structure and its causes, calibration of the vote confidence, behaviour across years.
9. **Association rules**: item filtering, Apriori against FP-Growth (runtime and equality of the output), support sweep, global rules, topic-specific rules, enrichment, examples of the most interesting rules interpreted in plain language.
10. **Success criteria and overall verdict**: the full criteria table from the JSON with verdicts, a plain assessment of which criteria were met and which were not, and the answer to the research question.
11. **Discussion**: strengths, limitations and threats to validity (author-assigned labels, cross-listing, TF-IDF fitted on the full sample, the silhouette in high dimensions, the generous lenient metric, the 99,989-abstract sample, topic names written by hand), and what a reader should and should not conclude.
12. **Conclusion and future work.**
13. **Appendices**: A. repository structure (render `tree.txt` as a tidy tree with a one-line purpose per folder and the notebook run order); B. complete tables (all topic-specific rules in a `longtable`, the full confusion matrix, the K-selection table, the topic table with every column); C. metric glossary; D. reproducibility (environment, run order, random state, how the artifacts and caches are named); E. the list of all figures with their source notebook.
14. **References**: a BibTeX file with only real, well-known works you are certain about (for example Salton and Buckley on TF-IDF, Lloyd on K-means, Rousseeuw 1987 on silhouettes, Davies and Bouldin 1979, Hubert and Arabie 1985 on the adjusted Rand index, Cover and Hart 1967 on nearest neighbours, Agrawal and Srikant 1994 on Apriori, Han, Pei and Yin 2000 on FP-Growth, van der Maaten and Hinton 2008 on t-SNE, Pedregosa et al. 2011 on scikit-learn, Raschka 2018 on mlxtend). Double check every detail; never fabricate a reference.

Write in a clear academic voice, first person plural ("we"). Prefer precise sentences over filler. Every chapter opens with a short roadmap and closes with a short takeaway box.

# 7. Technical requirements for the LaTeX

- One main file `MaplineReport.tex` that `\input`s files from `sections/`, `tables/` and `numbers.tex`. Use only packages available in a standard TeX Live (no shell-escape, no `minted`). Suggested: `geometry`, `lmodern`, `microtype`, `booktabs`, `tabularx`, `longtable`, `array`, `colortbl`, `xcolor`, `graphicx`, `caption`, `subcaption`, `placeins`, `pdflscape`, `tcolorbox`, `fancyhdr`, `titlesec`, `enumitem`, `amsmath`, `siunitx`, `cleveref`, `hyperref` (loaded last, clean colours), `listings` for the tree.
- Use `\label` and `\cref` for every figure, table, section and equation reference; no hard-coded numbers.
- UTF-8 input, `T1` font encoding.
- Build with `latexmk -pdf` (or three `pdflatex` passes plus `bibtex`/`biber`) from a clean state.

# 8. Quality gate (you must do this before answering)

Compile the document and iterate until all of this is true, then show me the evidence:
1. The build finishes with zero errors and zero undefined references or citations.
2. No overfull `\hbox` wider than 1 pt and no underfull-box warnings that leave ugly stretched lines.
3. A `grep` over every `.tex` file (including generated tables) finds no em dash, no en dash, no `--` outside verbatim blocks, and no emoji.
4. Every table is as wide as the text, every figure is full width. Rasterize the PDF pages (for example with `pdftoppm`) and inspect them yourself page by page: look for skinny floats, overflow into the margin, blank pages, orphan headings, captions detached from their figure, and unreadable text. Fix what you find and rebuild.
5. The numbers verification script passes.
6. The page count, the number of figures and the number of tables are reported.

# 9. Deliverables

A single zip (and the compiled `MaplineReport.pdf` on its own) containing: `MaplineReport.tex`, `sections/`, `tables/`, `figures/` (my images plus the ones you generate), `numbers.tex`, `references.bib`, `build_assets.py`, a `README.md` that explains how to rebuild everything with two commands, and the final PDF.

Your final message must be short: what you built, the page count, which figures were missing, which cover fields are still empty, and the list of data requests. Do not paste the report into the chat.

# 10. The bar

I want to open this PDF and be proud of it: a report where every claim is backed by a number, every number is traceable to the data, every figure is large and beautiful, and every decision of the project is explained so well that a reader who never saw the code understands why it was done. Take your time, be thorough, be ambitious, and go beyond this list wherever you see a chance to make the report better. Make it something I will thank you for.
