# Data/Raw

This folder holds the raw arXiv metadata snapshot. The file is about 5 GB, so it is not stored in the repository.

## Expected file

```
Data/Raw/arxiv.json
```

The file is JSON Lines: one JSON record per line, not a single JSON document. Read it line by line.

## How to get it

Source: the Kaggle dataset `Cornell-University/arxiv`.

1. Run the downloader from the repository root:
   ```bash
   python Scripts/Downloader.py
   ```
2. Move the downloaded `arxiv.json` into this folder.

Or download it manually from https://www.kaggle.com/datasets/Cornell-University/arxiv and place it here.

## How it is used

`Notebooks/Pre-Processing.ipynb` reads it through `ArxivConfig['raw']`:

```python
'raw' : '../Data/Raw/arxiv.json'
```

The notebook filters it by category and year, removes duplicates, samples the working and development sets, and writes the results to `Data/Processed` and `Data/Maps`. Once those outputs exist, the raw file is no longer read on re-runs.