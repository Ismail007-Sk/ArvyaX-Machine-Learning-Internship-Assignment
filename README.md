# 📄 AryaVX Internship Project – README

## 🔧 Setup Instructions

```bash
git clone https://github.com/Ismail007-Sk/ArvyaX-Machine-Learning-Internship-Assignment.git
cd <project_folder>

uv venv --python 3.10.0
venv\Scripts\activate   # Windows

uv pip install -r requirements.txt
```

---

## 🧠 Approach

This project predicts **emotional_state** and **intensity** from journal input and generates actionable suggestions using a structured ML pipeline.

---

### 📊 Data Understanding

* Performed in `data_analysis.ipynb`
* Dataset is carefully analyzed to understand:

  * Feature importance
  * Patterns and distributions
  * Missing values

---

### 🏗 Model Building

Two separate approaches are implemented:

1. **Journal Text Based Model**
2. **Journal Text + Metadata Based Model**

Each approach builds **two models**:

* `emotional_state` prediction model
* `intensity` prediction model

---

### 📁 Model Storage Structure

```
Models/
 ├── journal_text/
 │    ├── Jpipeline_intensity.pkl
 │    ├── Jpipeline_state.pkl
 │
 ├── journal_text_meta_data/
      ├── JMpipeline_intensity.pkl
      ├── JMpipeline_state.pkl
```

---

### ⚙️ Pipeline Design

* End-to-end pipelines are used for both approaches:

  * Missing value handling (SimpleImputer)
  * Feature encoding
  * Text vectorization (TF-IDF)
  * Model training

* Ensures:

  * Consistent preprocessing
  * No data leakage
  * Smooth inference on new data

---

### 🧩 Decision Engine

* Implemented in:

  * `journal_text.ipynb`
  * `journal_text_meta_data.ipynb`

* Uses predicted:

  * `emotional_state`
  * `intensity`

* Generates:

  * `what_to_do`
  * `when_to_do`

---
### 🧩 Human like Supportive Message

This function creates a simple, human-like message using model predictions.
  Takes:
    * emotional_state, intensity, action, when
    *Selects a random template to avoid repetition
    *Adjusts tone based on intensity (high → supportive, low → light)
    *Returns a natural sentence combining emotion and suggestion

👉 Makes the output more user-friendly and easy to understand.


### 📤 Predictions

Prediction files are generated after applying models + decision engine:

```
prediction/
 ├── journal_text/
 │    ├── Jprediction.csv
 │
 ├── journal_text_meta_data/
      ├── JMprediction.csv
```

Each prediction file includes:

* id
* predicted_state
* predicted_intensity
* confidence
* uncertain_flag
* what_to_do
* when_to_do

---

## ⚙️ Feature Engineering

* Most features are relevant → no aggressive feature selection applied

### Key Steps:

* Handling missing values:

  * `face_emotion_hint`
  * `previous_day_mood`

* Encoding categorical features

* Text processing using TF-IDF

* All preprocessing handled inside pipeline for robustness

---

## 🤖 Model Choice

**Algorithm Used:** Logistic Regression

### 📌 Reasons:

* Suitable for **small to medium datasets**
* Fast and efficient
* Interpretable outputs
* Handles **high-dimensional TF-IDF features well**
* Provides **probability scores** (important for uncertainty modeling)
* Easily integrates with sklearn pipelines

---

## 📉 Confidence & Uncertainty Calculation

Confidence is calculated using model prediction probabilities:

```python
state_conf = pipeline_state.predict_proba(X_test).max(axis=1)
intensity_conf = pipeline_intensity.predict_proba(X_test).max(axis=1)

confidence = (state_conf + intensity_conf) / 2

uncertain_flag = (confidence < 0.6).astype(int)
```

### Explanation:

* `predict_proba()` gives probability of each class
* Maximum probability is taken as confidence
* Final confidence = average of:

  * emotional_state confidence
  * intensity confidence
* If confidence < 0.6:

  * Marked as **uncertain (1)**
  * Else **confident (0)**

This is added to the final prediction CSV.

---

## ▶️ How to Run

```bash
venv\Scripts\activate
streamlit run app.py
```

---

### 🌐 Application Usage

* Opens a web interface using Streamlit

* Two model options available:

  * Journal Text Model
  * Journal Text + Metadata Model

* User selects model and provides input to get:

  * emotional_state
  * intensity
  * what_to_do
  * when_to_do
  * confidence
  * uncertainty flag
  * Human like Supportive Message

---

## ⚠️ Notes

* All preprocessing handled using trained pipelines
* Works for both:

  * Batch input (test data)
  * Single user input
* Missing values handled using stored training statistics
* No manual preprocessing required during inference

---

## ✅ Summary

* Two modeling approaches (Text / Text + Metadata)
* Two targets (State + Intensity) → Total 4 models
* End-to-end pipelines for reliability
* Decision engine for actionable output
* Confidence + uncertainty handling included
* Supportive Message Generator 

---
