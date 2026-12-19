# Scripts

Utility scripts that support the Mapline workflow.

## Files

- **`Downloader.py`**: Downloads the arXiv dataset via `kagglehub` (manual move to `Data/Raw/arxiv.json` may be needed)
- **`Style.py`**: Loads the notebook theme (Light/Dark) based on the project-root `.env` `user` value and exposes `Colors`, `Theme`, and `ApplyTheme()`
- **`Zipper.py`**: Zips or restores project data/model bundles (`Data/Zipped/Data.zip`, `Models/Zipped/Models.zip`)
- **`Tree.py`**: Generates a repository tree and writes it to `tree.txt`

## Usage

Run scripts from the project root when possible:

```bash
python Scripts/Downloader.py
python Scripts/Zipper.py
python Scripts/Zipper.py Data
python Scripts/Zipper.py Models (rebuild archive mode: use the rezip flag)
python Scripts/Tree.py
```

## Script Notes

### `Downloader.py`

- Uses `kagglehub.dataset_download(...)`.
- Prints the download location; place or rename the file so the preprocessing notebook can read `Data/Raw/arxiv.json`.

### `Style.py`

- Looks for `.env` starting from the current working directory and parent folders.
- Loads matplotlib style from `Notebooks/Themes/<Theme>.mplstyle`.
- Loads notebook CSS from `Notebooks/Themes/<Theme>.css` into `ThemeCss`.

### `Zipper.py`

- Default behavior per job: unzip if the archive exists, otherwise create the archive.
- Supports rebuild mode (`rezip` flag) and overwrite mode (`force` flag) when restoring conflicting files.
- Includes safety checks (checksums, path validation, duplicate detection).

### `Tree.py`

- Ignores common generated folders like `.git`, `__pycache__`, `.ipynb_checkpoints`, `.venv`.
- Writes the tree to `tree.txt` in the current working directory.
