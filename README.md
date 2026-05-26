🎯 Rockfall Risk Prediction

📌 Problem statement
Many organizations that monitor slopes, highways, and infrastructure face difficulty predicting rockfall events in time to prevent damage or loss. Common challenges include:

- ❌ Sparse or imbalanced event data (few rockfalls vs many non-events)
- ❌ Mixed sensor, geological and weather inputs with different scales and units
- ❌ Risk-focused decisions that require high recall (catch events) while limiting false alarms

These issues reduce the usefulness of automated early-warning systems and make it hard to deploy models operationally.

💡 Proposed solution
We build a practical machine-learning pipeline that predicts whether a rockfall will occur (binary classification). The project emphasizes:

- realistic preprocessing (drop leaky features, careful encoding),
- class-balancing methods (SMOTE) or class-weighted models,
- simple, explainable baselines (Random Forest, Logistic Regression) and stronger learners (XGBoost), and
- clear evaluation (confusion matrices, ROC curves) so you can trade precision vs recall for your use case.

🚀 Key features (what this repo contains)

- 🧩 Data preparation: cleaning, leaky-feature removal, encoding, and optional stratified sampling for small-demo datasets
- ⚖️ Class balancing: SMOTE applied only to the training split to avoid leakage
- 🤖 Modeling: Random Forest, Logistic Regression, XGBoost examples with basic hyperparameter tuning
- 📈 Evaluation: classification reports, confusion matrices, ROC/AUC and threshold discussion
- 🧾 Reproducibility: scripts to create a small `data/sample_Rockfall.csv`, plus a utility to strip notebook outputs before committing

🗂️ Repo layout (important files)

- `README.md` — this file (overview + quick start)
- `model.ipynb` — modeling notebook (train, evaluate, visualize)
- `eda2.ipynb` — exploratory data analysis
- `main.py` — optional script entrypoint for scripted training (if present)
- `scripts_strip_nb_outputs.py` — notebook-cleaning utility
- `data/sample_Rockfall.csv` — small sample for demos (safe to push)
- `data/Rockfall.csv` — full dataset (kept out of repo by default)
- `archive/` — archived notebooks and experiments

---

📦 Quick start (Windows PowerShell)

1. Create & activate virtualenv

```powershell
python -m venv .venv
& .\.venv\Scripts\Activate.ps1
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

3. Create demo sample (optional)

```powershell
python .\scripts\create_stratified_sample.py
```

4. Open the notebook `model.ipynb` and run cells top-to-bottom. If you prefer automated execution:

```powershell
pip install nbconvert
jupyter nbconvert --ExecutePreprocessor.kernel_name=python3 --to notebook --execute model.ipynb --output model_executed.ipynb
```


---

📊 Model notes & interpretation

- Target: binary `Occurred` (1 = rockfall event, 0 = no event).
- Preprocessing: drop leaky features (fields that directly reveal the outcome), one-hot encode categoricals, scale/convert types where needed.
- Balancing: SMOTE on training set only.
- Evaluation: use confusion matrix and ROC to choose an operating point.

Practical takeaway: these models can be tuned for higher recall (catch more rockfalls) at the cost of more false positives — choose the trade-off that fits operational needs.

---

🛠️ Suggested next steps (pick one)

- Add `data/README.md` describing the sample creation and where to store full data.
- Update `.gitignore` to exclude `.venv/`, `.ipynb_checkpoints/`, and raw `data/*.csv` files.
- Implement `scripts/create_stratified_sample.py` and run it to populate `data/sample_Rockfall.csv`.
- Run `scripts_strip_nb_outputs.py` and move intermediate notebooks to `archive/` before committing.

---

🎯 Expected impact

- Faster prototyping and reproducible model training for rockfall prediction projects.
- A clear playground for testing feature engineering, class-balance strategies, and model selection with careful evaluation.

If you like the tone and structure of this README, I can:

- also create a `data/README.md`,
- update the `.gitignore`,
- add the `scripts/create_stratified_sample.py` script and run it locally to produce `data/sample_Rockfall.csv`.

Which of those should I do next? 🧭

---

## Quick project summary

- We removed leaky features that directly reveal the outcome (e.g., `Susceptibility_Score`, `Impact_Level`).
- We perform exploratory data analysis (EDA) to inspect distributions and correlations.
- We encode categorical variables with one-hot encoding and train models on a balanced training set (SMOTE).
- Models compared: Random Forest, Logistic Regression, and XGBoost. Evaluation includes classification reports, confusion matrices, and ROC curves.

---

## Repository layout (key files)

- `README.md` — this file.
- `pyproject.toml` / `requirements.txt` — project dependencies.
- `notebooks/model.ipynb` — final modeling notebook (train, evaluate, visualize).
- `notebooks/EDA.ipynb` (or `eda2.ipynb`) — EDA notebook.
- `scripts/create_stratified_sample.py` — script to generate a small representative sample of the dataset.
- `scripts/scripts_strip_nb_outputs.py` — utility script to remove outputs from Jupyter notebooks.
- `data/sample_Rockfall.csv` — small sample dataset for demos (safe to push).
- `archive/` — archived intermediate notebooks (kept for history, not part of the primary repo view).
- `data_archive/` — local archive of the full dataset (kept outside the repo by default).

> Note: Full raw data is intentionally not included in the `data/` folder by default. See the Data policy section below.

---

## Quick start (Windows PowerShell)

1. Open PowerShell and switch to the repository root (e.g., `E:\AIML\Rockfall`).

2. Create & activate a virtual environment (recommended):

```powershell
python -m venv .venv
& .\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
# or if you use pyproject.toml
pip install -e .
```

4. (Optional) Install extras for XGBoost / Parquet:

```powershell
pip install xgboost pyarrow
```

---

## Data policy — what to push to GitHub

- Do NOT push the full `data/Rockfall.csv` unless it is public and small. Large datasets bloat the repo.
- Keep a small stratified sample for demos: `data/sample_Rockfall.csv` (we recommend ~200–1000 rows depending on size).
- Store the full dataset locally in `data_archive/` or host it externally (S3, Google Drive) and provide a download script.

If you need to include large data in the repo, use Git LFS and document the process in `data/README.md`.

---

## Recommended workflow

1. Inspect EDA: open `notebooks/EDA.ipynb` to review distributions and correlations.
2. Create a sample: run `scripts/create_stratified_sample.py` to generate `data/sample_Rockfall.csv`.
3. Train & evaluate: open `notebooks/model.ipynb` and run top-to-bottom. The notebook performs:
	 - data loading and leaky-feature removal,
	 - encoding and train/test split,
	 - SMOTE balancing on training data,
	 - training of Random Forest, Logistic Regression, and XGBoost,
	 - evaluation using classification reports, confusion matrices, and ROC curves.
4. Strip outputs and archive intermediates before committing.

---

## How to clean notebooks before committing

- Use the `scripts/scripts_strip_nb_outputs.py` script (requires `nbformat`) to remove outputs and execution counts. This keeps commits small and diffs readable.

Example:

```powershell
& .\.venv\Scripts\Activate.ps1
pip install nbformat
python .\scripts\scripts_strip_nb_outputs.py
```

- Archive old / intermediate notebooks to `archive/` rather than leaving duplicates in the repo root.

---

## Model summary & interpretation

What we trained (example setup):

- Features: all non-leaky features after one-hot encoding.
- Train/test split: 60% train / 40% test (random_state=42).
- Balancing: SMOTE on training set.
- Models: Random Forest, Logistic Regression, XGBoost.

Typical evaluation outputs (from a representative run):

- Confusion matrix example (counts):
	- True Negatives: 4439
	- False Positives: 7915
	- False Negatives: 2916
	- True Positives: 24730

- Accuracy ≈ 72.9% (but accuracy can be misleading on imbalanced data).

Interpretation:
- The model tends to have high recall for the `Rockfall` class — it catches most actual rockfalls.
- It produces more false positives (false alarms) on the `No Rockfall` class. Depending on operational needs you can favor recall (catch events) or precision (fewer false alarms) by adjusting thresholds or tuning for different metrics.

---

## Reproducible runs (automation)

- Create the sample:

```powershell
python .\scripts\create_stratified_sample.py
```

- Execute the model notebook end-to-end (optional, requires nbconvert):

```powershell
pip install nbconvert
jupyter nbconvert --ExecutePreprocessor.kernel_name=python3 --to notebook --execute notebooks/model.ipynb --output notebooks/model_executed.ipynb
```

---

## Next steps & ideas to improve performance

- Feature engineering: interactions (e.g., slope × rainfall), temporal aggregations, spatial features derived from lat/lon (or rounded lat/lon to protect privacy).
- Try target encoding, frequency encoding or embeddings for high-cardinality categorical features.
- Use LightGBM or CatBoost with careful hyperparameter tuning (RandomizedSearchCV or Optuna).
- Ensemble models (stacking, voting) and threshold tuning for the metric that matters (recall, precision or F1).

