# Steam Games - Data Science Project

## Project Description

This is a group data science project for our class using the [Steam Games dataset](https://www.kaggle.com/datasets/hubertsidorowicz/steam-games-dataset-daily-updates) from Kaggle. The project has three parts:

1. Exploring the data (EDA)
2. Cleaning the data and comparing review scores for Indie vs Action games
3. Predicting a game's price from its genres using linear regression, ridge regression, and gradient boosting

The notebooks are also published as a Jupyter Book on GitHub Pages: https://jean-h77.github.io/DS/intro.html

## Environment Setup

You need Python 3 and pip installed. Install the required packages from the project folder:

```bash
python -m pip install -r requirements.txt
```

This installs pandas, numpy, matplotlib, seaborn, scikit-learn, kaggle, jupyter-book, and the other packages listed in `requirements.txt`.

You also need a Kaggle account to download the dataset. Log in with:

```bash
kaggle auth login
```

## How to Run

1. Download the dataset into the `data/` folder:

   ```bash
   python main.py
   ```

2. Open the notebooks in the `notebooks/` folder (in Jupyter, VS Code, or PyCharm) and run them in order:
   - `01_eda.ipynb`
   - `02_clean.ipynb`
   - `03_model.ipynb`

3. (Optional) Build the Jupyter Book locally:

   ```bash
   jupyter-book build .
   ```

   The HTML output goes to `_build/html/`.

## File Structure

```
DS/
├── data/                  # dataset CSVs (downloaded by main.py, not on GitHub)
├── notebooks/
│   ├── 01_eda.ipynb       # first look at the data
│   ├── 02_clean.ipynb     # cleaning + Indie vs Action review scores
│   └── 03_model.ipynb     # predicting price from genre
├── .devcontainer/         # dev container setup
├── .github/workflows/     # GitHub Action that builds and deploys the book
├── main.py                # downloads the dataset from Kaggle
├── requirements.txt       # Python packages
├── intro.md               # intro page for the Jupyter Book
├── _config.yml            # Jupyter Book settings
├── _toc.yml               # Jupyter Book table of contents
└── README.MD
```
