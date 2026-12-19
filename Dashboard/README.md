# Dashboard

This folder is reserved for a lightweight Streamlit dashboard for exploring Mapline results.

## Current Status

- `app.py` is currently a placeholder (empty file).
- `Pages/` exists for future multi-page Streamlit views.

## Intended Direction

The planned dashboard is a simple way to present the project outputs, such as:

- Topic overview (names, sizes, top terms)
- Topic map / cluster exploration
- Category validation summaries (k-NN results)
- Example association rules

## Running (when implemented)

From the project root:

```bash
streamlit run Dashboard/app.py
```

For now, use the notebooks and report artifacts in `Models/`, `Data/Maps/`, and `Report/` as the primary interfaces to the results.
