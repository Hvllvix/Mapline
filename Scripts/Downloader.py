import os
os.environ["KAGGLEHUB_CACHE"] = "../Data/Raw"

import kagglehub

path = kagglehub.dataset_download("Cornell-University/arxiv")
print("Saved to:", path)