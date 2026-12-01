# Data Science

## Github Pages

https://jean-h77.github.io/DS/intro.html

## Setup

Before running the Python scripts, install the required dependencies.

Make sure Python and pip are installed, then run the following command in the project directory:

```bash
python -m pip install -r requirements.txt
```

This will install all the necessary Python packages listed in `requirements.txt`.

## Kaggle Authentication

Before downloading datasets, you must authenticate with your Kaggle account.

Run the following command in your terminal:

```bash
kaggle auth login
```

Follow the instructions to authenticate your Kaggle account.

Authentication is required to download datasets using the Kaggle API.

## Downloading the Dataset

Once authenticated, run the Python script to download the Steam Games dataset into the `./data` directory.
