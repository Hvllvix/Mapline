# Notebooks

This folder contains the main Mapline analysis notebooks and the shared visual themes used by plots and HTML-styled markdown cells.

## Run Order

1. `Pre-Processing.ipynb`
   Loads and filters raw arXiv data, cleans text, creates samples, builds TF-IDF matrices, and saves processed artifacts/maps.
2. `Modeling-KMeans.ipynb`
   Explores distances, selects the number of clusters, fits K-means, and exports topic labels/tables and map data.
3. `Modeling-kNN.ipynb`
   Validates the representation by predicting arXiv categories with k-NN and cosine similarity.
4. `Modeling-Apriori.ipynb`
   Mines frequent itemsets and association rules from TF-IDF-derived transactions.
5. `Evaluation.ipynb`
   Consolidates saved outputs and reports project-level evaluation metrics.

## Notebook Roles

- **Notebook**: `Pre-Processing.ipynb`; **Main inputs**: `Data/Raw/arxiv.json`; **Main outputs**: `Data/Processed/*`, `Data/Maps/*`
- **Notebook**: `Modeling-KMeans.ipynb`; **Main inputs**: `Data/Processed/*`; **Main outputs**: `Models/KMeans/*` (artifacts + caches)
- **Notebook**: `Modeling-kNN.ipynb`; **Main inputs**: `Data/Processed/*`; **Main outputs**: `Models/KNN/*` (artifacts + caches)
- **Notebook**: `Modeling-Apriori.ipynb`; **Main inputs**: `Data/Processed/*`, `Models/KMeans/Artifacts/*`; **Main outputs**: `Models/Apriori/*` (artifacts + caches)
- **Notebook**: `Evaluation.ipynb`; **Main inputs**: `Models/*/Artifacts/*`, `Data/Maps/*`; **Main outputs**: Report/evaluation summaries and figures (project workflow)

## Themes

The `Themes/` folder contains the shared visual styles:

- `Dark.mplstyle` / `Light.mplstyle`: matplotlib plot themes.
- `Dark.css` / `Light.css`: notebook HTML/markdown styling.

Theme selection is handled by `Scripts/Style.py`:

- Reads `user` from the project-root `.env` file.
- `user = Hvllvix` selects the dark theme.
- `user = Wafae` selects the light theme.
- Missing/unknown user defaults to the light theme.

## Notes

- Notebooks are written to reuse saved artifacts when possible (idempotent workflow).
- Some notebooks depend on artifacts produced by earlier notebooks, especially Apriori and Evaluation.
- The project uses a custom HTML documentation style in notebook markdown cells (see `Skills/Notebooks/SKILL.md`).
