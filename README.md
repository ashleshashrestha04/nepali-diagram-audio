<<<<<<< HEAD
# DrishtiVaani

DrishtiVaani is a deep-learning project for visual and auditory educational content.
The repository includes data preparation, component classification, relationship
prediction, audio generation, training outputs, and reports.

## Project structure

- `src/data_preparation/` - Dataset loading and preprocessing.
- `src/component_classification/` - Models for identifying components in visual content.
- `src/relationship_prediction/` - Models for predicting relationships between components.
- `src/audio_generation/` - Conversion of model outputs into educational audio.
- `dataset/` - Source datasets.
- `notebooks/` - Jupyter notebooks for experiments and analysis.
- `models/` - Saved model artifacts.
- `results/` - Training metrics and prediction outputs.
- `reports/` - Reports and supporting documentation.

## Setup

### 1. Create a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Add datasets

Place datasets under `dataset/` and update the paths in scripts or notebooks where needed.

## Running notebooks

```powershell
jupyter notebook notebooks
```

## Output locations

- Trained models are written to `models/`.
- Experimental outputs and metrics are written to `results/`.
- Generated reports are written to `reports/`.

## Reproducibility

Use a dedicated virtual environment and keep dataset, model, and dependency versions
consistent when reproducing experiments.
=======
# nepali-diagram-audio
A deep learning-based system for generating relationship-aware Nepali audio descriptions of school science diagrams to support students
>>>>>>> 33a901084d4c81ce3ecfdc129e33ac5f178aaebb
