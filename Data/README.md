# Data

This folder contains the data used by the Mapline pipeline: the raw arXiv snapshot (local only), generated processed artifacts, configuration maps, and zip bundles.

## Structure

```text
Data/
  Maps/       Small JSON configuration and vocabulary files used across notebooks
  Processed/  Cleaned samples, TF-IDF matrices, and fitted vectorizer outputs
  Raw/        Local raw dataset location (not tracked)
  Zipped/     Zip bundle for Maps + Processed (`Data.zip`)
```

## Folder Notes

### `Raw/`

- Expected file: `Data/Raw/arxiv.json` (JSON Lines, one record per line).
- The raw file is large and is ignored by Git.
- Setup instructions: [Raw/README.md](Raw/README.md)

### `Processed/`

Generated mainly by `Notebooks/Pre-Processing.ipynb`:

- `CleanWorking.csv`: cleaned working sample (final modeling sample).
- `CleanDevelopment.csv`: cleaned development sample (exploration/selection).
- `WorkingMatrix.npz`, `DevelopmentMatrix.npz`: sparse TF-IDF matrices.
- `Vectorizer.joblib`: fitted TF-IDF vectorizer.

These files are reproducible and can be regenerated from the raw dataset.

### `Maps/`

Small JSON files used for configuration and inspection:

- `ArxivConfig.json`: pipeline configuration snapshot (paths, categories, years, sample sizes, TF-IDF settings).
- `Stats.json`: filtering/sampling counts.
- `Stopwords.json`: stopword list used during preprocessing.
- `MapCategories.json`, `MapVocab.json`: category/vocabulary mappings.
- `TopTerms.json`: top TF-IDF terms globally and by category.

### `Zipped/`

- `Data.zip` bundles `Data/Maps` and `Data/Processed` for easy transfer.
- Use `python Scripts/Zipper.py Data` from the project root to zip or restore.

## Reproducibility

If you have `Data/Raw/arxiv.json`, run `Notebooks/Pre-Processing.ipynb` to regenerate processed artifacts and maps. If you already have `Data/Zipped/Data.zip`, you can restore the bundled folders with the zipper script.
