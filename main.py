from pathlib import Path
from kaggle.api.kaggle_api_extended import KaggleApi

DOWNLOAD_DATASET = True  # Set to False to skip downloading
DATASET_ID = "hubertsidorowicz/steam-games-dataset-daily-updates"

def download_dataset(dataset: str, path: str = "./data"):
    data_path = Path(path)

    if not data_path.exists():
        data_path.mkdir(parents=True, exist_ok=True)

    api = KaggleApi()
    api.authenticate()

    api.dataset_download_files(
        dataset=dataset,
        path=str(data_path),
        unzip=True
    )

    print(f"Dataset downloaded to {data_path}")

if __name__ == '__main__':
    if DOWNLOAD_DATASET:
        download_dataset(DATASET_ID)
