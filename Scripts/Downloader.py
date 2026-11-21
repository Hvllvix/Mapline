import os
os.environ["KAGGLEHUB_CACHE"] = "../Data/Raw"

import kagglehub
# C:\Users\hp\Desktop\Things\Projects\Python\Data\Raw\datasets\Cornell-University\arxiv\versions\312
path = kagglehub.dataset_download("Cornell-University/arxiv", )
print("Saved to:", path)