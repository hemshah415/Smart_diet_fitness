# Smart Diet and Fitness System
## Data Warehousing and Mining - Micro Project Phase 3 Final Report

---

## 1. Final Problem Statement & Objectives
**Problem Statement:** 
With rising health concerns globally, individuals struggle to understand their optimal fitness paths based on their body metrics and daily lifestyle habits. A lack of personalized, data-driven fitness guidance leads to ineffective diets and workout routines.
**Objectives:**
- To predict the optimal fitness goal (Weight Loss, Muscle Gain, Recomposition, etc.) using Machine Learning algorithms.
- To discover natural groupings of individuals based on health metrics using unsupervised clustering.
- To design a modern, interactive web dashboard for real-time predictions.

## 2. Dataset & Data Warehouse Design
### Dataset Description
- **Source:** Synthetic generation based on realistic nutritional and biometric constraints.
- **Size:** 1,500 records.
- **Attributes:** Age, Height (cm), Weight (kg), BMI, Calories Consumed, Protein (g), Daily Steps, Workout (mins), Water (Liters), and Target Goal.

### Proposed Data Warehouse Design (Star Schema)
To systematically store and analyze the fitness data, a theoretical Data Warehouse using a Star Schema is designed:
- **Fact Table (`Fact_User_Health`):**
  - Contains measurable metrics: `BMI`, `Calories`, `Protein_g`, `Steps`, `Workout_Mins`, `Water_L`
  - Foreign keys linking to Dimensions.
- **Dimension Tables:**
  - **`Dim_User`:** User_ID, Name, Age, Height_cm, Weight_kg
  - **`Dim_Goal`:** Goal_ID, Goal_Description (Weight Gain, Fat Loss, etc.)
  - **`Dim_Time`:** Date, Month, Year, Day_of_Week

### ETL Process
1. **Extraction:** Data is captured from users via the web form and inserted into the SQLite database.
2. **Transformation:** The system automatically calculates derivative metrics like `BMI`. The data is scaled using `StandardScaler` to ensure features with large ranges (like Calories and Steps) do not dominate the model.
3. **Loading:** The processed data is loaded into the `dt_model` for prediction and the `predictions` table in the SQLite database for historical tracking.

## 3. Data Mining Implementation
Two distinct Data Mining techniques were applied:
1. **Unsupervised Clustering (K-Means):**
   - **Algorithm:** K-Means clustering (`n_clusters=4`).
   - **Justification:** To find natural groupings among users without relying on predefined labels (e.g., separating sedentary vs. highly active groups).
2. **Supervised Classification (Decision Tree):**
   - **Algorithm:** Decision Tree Classifier (`max_depth=6`).
   - **Justification:** Decision Trees provide high interpretability, mimicking a human fitness trainer's logic (e.g., "IF Calories > 2800 AND Workout < 30 THEN Weight Loss").
- **Tools Used:** Python, Scikit-Learn, Pandas.

## 4. Results & Visualization
The model successfully identifies user fitness goals based on their inputs.
- **Model Performance:** 
  - **Accuracy:** 99.6%
  - **Precision (Macro Avg):** 99.0%
  - **Recall (Macro Avg):** 100.0%
  *(The Decision Tree achieved near-perfect classification on the synthetic test set, given that the target variable was logically derived from the features).*
- **Visualizations:** `Chart.js` was integrated into the dashboard to provide users with a Bar Chart comparing their inputs (Calories, Protein, Steps) to visual scales. We also plotted `BMI vs Calories` and a `Confusion Matrix` heatmap for the model.

- **Interpretation of Results (Business Insights):**
  - **Hyper-Personalization:** The high accuracy of the model means fitness apps can reliably automate diet coaching, reducing the need for expensive human trainers for basic goal setting.
  - **Customer Segmentation:** The K-Means clustering revealed distinct user groups (e.g., sedentary vs. highly active), allowing fitness businesses to push targeted supplement ads or workout gear directly to the relevant cluster.
The use of **both** Clustering and Classification provides a complete view. While Classification directly tells the user their specific goal, Clustering places them in a percentile bracket among peer users. The combination of these two ensures robust, actionable feedback.

## 6. Advanced Component
**Dashboard Creation & Database Integration**
We built a full-stack Flask web application with a modern, glassmorphic UI. It features:
- Real-time AI prediction processing.
- A **User Database Dashboard** where all historical predictions are securely logged to an SQLite database, allowing trainers or administrators to view a chronological history of client assessments.

## 7. Challenges & Solutions
- **Challenge:** Creating realistic synthetic data that accurately mimics human metabolic rates.
  - **Solution:** Implemented specific bounding logic (e.g., ensuring high BMI with low workout and high calories correctly maps to "Weight Loss").
- **Challenge:** Scaling discrepancies in the UI visualizer (comparing 2000 Calories to 50g of Protein).
  - **Solution:** Mathematically scaled down the dataset inputs within the `Chart.js` Javascript implementation to ensure all bars are visible on the same Y-axis scale.

## 8. Conclusion & Future Scope
**Conclusion:** We successfully integrated Data Warehousing concepts (ETL and Schema design) with advanced Data Mining techniques to build a highly practical Smart Fitness system.
**Future Enhancements:**
- Integrating APIs from smartwatches (Fitbit/Apple Watch) for automatic data Extraction.
- Upgrading to a distributed database like MongoDB or Snowflake for massive scalability.
