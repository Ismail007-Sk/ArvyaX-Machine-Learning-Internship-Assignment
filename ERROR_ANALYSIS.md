## ❌ Failure Case Analysis

This section analyzes common failure cases observed in the model, along with reasons and possible improvements.

---

### 1. Very Short Input

* **Example:** "ok", "fine"
* **What went wrong:** Model predicts random or neutral emotion
* **Why it failed:** Insufficient textual information for feature extraction
* **How to improve:**

  * Add minimum text length validation
  * Use contextual prompts to encourage detailed input

---

### 2. Ambiguous Text

* **Example:** "I don’t know how I feel"
* **What went wrong:** Incorrect or inconsistent emotion prediction
* **Why it failed:** No clear emotional keywords present
* **How to improve:**

  * Use contextual embeddings (BERT-like models)
  * Add uncertainty-aware responses

---

### 3. Conflicting Emotions

* **Example:** "I am happy but also stressed"
* **What went wrong:** Model predicts only one emotion
* **Why it failed:** Logistic Regression assumes single-label output
* **How to improve:**

  * Use multi-label classification
  * Detect mixed emotions explicitly

---

### 4. Sarcasm / Irony

* **Example:** "Great, another bad day"
* **What went wrong:** Predicted as positive
* **Why it failed:** TF-IDF cannot capture tone or sarcasm
* **How to improve:**

  * Use transformer-based models
  * Include sarcasm-labeled data

---

### 5. Noisy / Informal Text

* **Example:** "feelin low nd tired"
* **What went wrong:** Reduced accuracy
* **Why it failed:** Vocabulary mismatch in TF-IDF
* **How to improve:**

  * Apply text normalization (spelling correction, slang mapping)
  * Use subword/token-based models

---

### 6. Missing Metadata

* **Example:** `previous_day_mood = None`
* **What went wrong:** Slight drop in prediction quality
* **Why it failed:** Imputation cannot fully replace real signal
* **How to improve:**

  * Encourage user to fill all fields
  * Use more robust imputation strategies

---

### 7. Conflicting Metadata vs Text

* **Example:**

  * Text: "I feel very low"
  * Mood: "happy"
* **What went wrong:** Model confusion → incorrect output
* **Why it failed:** Conflicting signals between features
* **How to improve:**

  * Assign feature weights
  * Add conflict detection logic

---

### 8. Noisy Labels in Training Data

* **Example:** Incorrect emotion labels in dataset
* **What went wrong:** Model learns wrong patterns
* **Why it failed:** Supervised learning depends on label quality
* **How to improve:**

  * Clean dataset manually
  * Use label validation or consensus labeling

---

### 9. Out-of-Distribution Input

* **Example:** Irrelevant or unusual text
* **What went wrong:** Unreliable prediction
* **Why it failed:** Model has not seen similar data during training
* **How to improve:**

  * Add diverse training data
  * Use uncertainty threshold to flag such cases

---

### 10. Intensity Misclassification

* **Example:** Strong emotion predicted as medium
* **What went wrong:** Incorrect intensity level
* **Why it failed:** Limited features capturing emotional strength
* **How to improve:**

  * Add intensity-specific features
  * Use regression or ordinal classification

---

## 🔍 Key Insights

* Model performs well on **clear and structured inputs**
* Major limitations:

  * Ambiguity
  * Mixed emotions
  * Sarcasm
  * Data quality issues
* Metadata helps but can also introduce noise if incorrect
* Confidence + uncertainty flag helps identify unreliable predictions

---

## ✅ Conclusion

* The system is effective for general use cases
* Reliability improves with:

  * Better input quality
  * Cleaner training data
  * Advanced NLP models (BERT, etc.)
* Future work should focus on:

  * Handling ambiguity
  * Multi-label emotion detection
  * Robust uncertainty modeling
