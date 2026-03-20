## 🔬 Ablation Study

This section compares the performance and behavior of two approaches:

1. **Text-Only Model (Journal Text)**
2. **Text + Metadata Model (Journal Text + Metadata)**

---

## ⚖️ Model Comparison

| Feature              | Text-Only Model             | Text + Metadata Model       |
| -------------------- | --------------------------- | --------------------------- |
| Input                | Journal text only           | Journal text + metadata     |
| Features Used        | TF-IDF                      | TF-IDF + encoded metadata   |
| Context Awareness    | Limited                     | Better (additional signals) |
| Handling Ambiguity   | Weak                        | Improved                    |
| Sensitivity to Input | High (depends only on text) | Balanced (text + metadata)  |
| Complexity           | Simple                      | Slightly more complex       |
| Robustness           | Moderate                    | Higher                      |

---

## 📊 Observations

### 📝 Text-Only Model

* Works well when:

  * Text is clear and expressive
* Fails when:

  * Input is short or ambiguous
* More dependent on wording

---

### 🧠 Text + Metadata Model

* Performs better when:

  * Metadata is accurate (mood, energy, etc.)
* Handles:

  * Ambiguous text
  * Low-information inputs
* Provides more stable predictions

---

## ⚠️ Limitations

### Text-Only Model

* Cannot capture external context
* Struggles with mixed or unclear emotions

### Text + Metadata Model

* Performance depends on metadata quality
* Incorrect metadata can mislead predictions

---

## 📈 Key Insight

* Adding metadata improves:

  * Prediction stability
  * Context understanding

* However:

  * Quality of metadata is critical
  * Poor metadata can reduce performance

---

## ✅ Conclusion

* **Text + Metadata model performs better overall**
* **Text-only model is simpler and still effective for clear inputs**
* Best approach:

  * Use metadata when available
  * Fall back to text-only when metadata is missing

---
