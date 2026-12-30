# PechaKucha 20×20 — English Version
**Format:** 20 Slides × 20 Seconds = **6 Minutes 40 Seconds**
**Thesis Title:** Nutritional Status Classification and Stunting Risk Detection in Toddlers Using Stacking Ensemble (Random Forest and XGBoost) with SMOTE-NC Handling
**Presenter:** Zikri Zildan (Gunadarma University)

> **Presentation Tips:** Each slide advances automatically every 20 seconds. Keep **1 main visual** (image, chart, or diagram) per slide with minimal text, and deliver the script (~45–55 words) at a steady pace.

---

## Slide 1: Opening & Introduction (00:00 – 00:20)
- **Visual:** Photo/illustration of a healthy toddler, short title *"AI-Driven Early Stunting Detection"*, presenter name, and Gunadarma University logo.
- **Script:**
  > Good morning/afternoon, everyone. I am Zikri Zildan from Gunadarma University. Today, I will present my research on nutritional status classification and stunting risk detection in toddlers using a Stacking Ensemble approach with SMOTE-NC.

## Slide 2: Why Stunting Matters (00:20 – 00:40)
- **Visual:** Visual comparison of normal vs. stunted child growth + bold highlight *"First 1,000 Days of Life"*.
- **Script:**
  > Stunting is not merely a height issue; it is a chronic growth impairment caused by early-life malnutrition. Its impact is long-term, affecting a child's cognitive development, overall health, and future productivity.

## Slide 3: The Real-World Problem (00:40 – 01:00)
- **Visual:** Photo of a local health post (Posyandu) with manual scales and height boards + question mark icon.
- **Script:**
  > In the field, community health workers still rely heavily on manual recording and nutritional classification. This process is time-consuming, prone to human error, and risks delaying critical early interventions.

## Slide 4: Proposed Solution (01:00 – 01:20)
- **Visual:** Simple flow diagram: *Anthropometric Data → Machine Learning → Stunting Risk Detection*.
- **Script:**
  > To address this, my research introduces an automated classification system powered by Machine Learning. The goal is to help health workers assess toddler nutritional status quickly, objectively, and accurately using basic anthropometric data.

## Slide 5: Problem Statement & Objectives (01:20 – 01:40)
- **Visual:** 2 large icons: *(1) Data Imbalance* & *(2) Model Accuracy*.
- **Script:**
  > We tackle two core challenges: first, how to handle severe class imbalance in toddler health data; and second, how to combine two strong algorithms—Random Forest and XGBoost—to achieve optimal predictive performance.

## Slide 6: Research Dataset (01:40 – 02:00)
- **Visual:** Infographic: **1,000 Toddler Records** (800 Training, 200 Testing) with Age, Gender, Weight, and Height.
- **Script:**
  > We utilized a nutritional status dataset containing 1,000 toddler records, split into 800 training samples and 200 testing samples. The key input features are age in months, gender, weight, and height.

## Slide 7: Three Anthropometric Indicators (02:00 – 02:20)
- **Visual:** 3 icon cards: **Height-for-Age** (Stunting), **Weight-for-Age** (Underweight), and **Weight-for-Height** (Wasting).
- **Script:**
  > Classification is performed across three WHO standard indicators: Height-for-Age to detect stunting, Weight-for-Age to identify underweight toddlers, and Weight-for-Height to detect acute malnutrition or wasting.

## Slide 8: The Class Imbalance Challenge (02:20 – 02:40)
- **Visual:** Skewed bar chart: Normal (638) towering over *Stunted* (86) and *Severely Stunted* (76).
- **Script:**
  > In our training data, the Normal class dominates with 638 samples, while Stunted and Severely Stunted cases are much fewer. Left untreated, models become biased and fail to recognize the children who need help the most.

## Slide 9: Handling Imbalance with SMOTE-NC (02:40 – 03:00)
- **Visual:** Before vs. After SMOTE-NC bar chart (balanced classes: 638 : 638 : 638).
- **Script:**
  > To solve this imbalance, we applied SMOTE-NC to the training set. Unlike standard SMOTE, SMOTE-NC accurately generates synthetic samples for mixed datasets containing both numerical measurements and categorical features like gender.

## Slide 10: Why Stacking Ensemble? (03:00 – 03:20)
- **Visual:** Illustration of 2 experts (Random Forest + XGBoost) reporting to 1 decision-maker (*Meta-Learner*).
- **Script:**
  > Instead of relying on a single algorithm, we implemented a Stacking Ensemble. The core idea is to combine the strengths of two distinct models so they complement each other and reduce individual prediction errors.

## Slide 11: Model Architecture (03:20 – 03:40)
- **Visual:** Architecture diagram: *Base Learners (Random Forest + XGBoost) → Meta-Learner (Logistic Regression) → Final Prediction*.
- **Script:**
  > Our architecture uses Random Forest and XGBoost as base learners in the first layer. Their predicted probabilities are then fed into a Logistic Regression meta-learner to produce the final, refined classification.

## Slide 12: Experimental Scenarios (03:40 – 04:00)
- **Visual:** Clean comparison table: **Scenario A (Without SMOTE-NC)** vs. **Scenario B (With SMOTE-NC)**.
- **Script:**
  > To validate our approach, we evaluated all models under two scenarios: Scenario A without imbalance handling, and Scenario B with SMOTE-NC, backed by 5-fold Cross-Validation to ensure reliability.

## Slide 13: Evaluation Metrics (04:00 – 04:20)
- **Visual:** 4 metric icons: *Accuracy, Precision, Macro F1-Score, ROC-AUC*.
- **Script:**
  > Because the original data is imbalanced, accuracy alone is not enough. We prioritized Macro F1-Score and ROC-AUC to ensure the model performs fairly across all classes, especially the minority risk groups.

## Slide 14: Results — Impact of SMOTE-NC (04:20 – 04:40)
- **Visual:** Bar chart comparing *Macro F1-Score* before and after applying SMOTE-NC.
- **Script:**
  > Our experimental results show that applying SMOTE-NC significantly boosts the model's ability to detect Stunted and Severely Stunted cases compared to models trained on raw, imbalanced data.

## Slide 15: Stacking Ensemble Performance (04:40 – 05:00)
- **Visual:** Performance comparison chart: Random Forest vs. XGBoost vs. Stacking Ensemble.
- **Script:**
  > When compared against standalone models, the Stacking Ensemble delivers more stable and consistent results across nutritional indicators, proving that combining both algorithms yields a more robust decision boundary.

## Slide 16: Most Influential Features (05:00 – 05:20)
- **Visual:** Feature Importance chart (Height, Age, Weight, Gender).
- **Script:**
  > Feature importance analysis reveals that height and age are the most dominant factors in determining stunting risk, which aligns closely with established WHO anthropometric medical standards.

## Slide 17: Web System Implementation (05:20 – 05:40)
- **Visual:** Screenshot of the web application (`app.py`) showing the toddler input form and prediction output.
- **Script:**
  > The best-performing model does not stay on paper. We deployed it into an interactive web application, allowing health workers or parents to input toddler data and receive instant risk assessments.

## Slide 18: Real-World Impact (05:40 – 06:00)
- **Visual:** Photo of a mother, toddler, and smiling health worker with a green checkmark icon.
- **Script:**
  > With this system, nutritional screening becomes faster and more standardized. Health workers can immediately prioritize nutritional interventions for toddlers identified as high-risk.

## Slide 19: Conclusion & Future Work (06:00 – 06:20)
- **Visual:** 3 short bullet points: *(1) SMOTE-NC Works, (2) Robust Stacking, (3) Ready to Use* + future immunization data icon.
- **Script:**
  > In conclusion, combining Stacking Ensemble with SMOTE-NC is effective for nutritional classification and early stunting detection. In the future, this system can be expanded by integrating dietary history and immunization records.

## Slide 20: Closing & Thank You (06:20 – 06:40)
- **Visual:** Bold **"Thank You"** + contact info or QR code to the app/repository.
- **Script:**
  > That concludes my presentation. I hope this research can make a meaningful contribution to stunting prevention efforts. Thank you for your attention, and I welcome any questions.
