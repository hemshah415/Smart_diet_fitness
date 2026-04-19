# Smart Diet & Fitness System
## PPT Presentation Content Guide

Copy and paste the text below into your PowerPoint slides.

---

### Slide 1: Title Slide
**Title:** Smart Diet & Fitness Prediction System
**Subtitle:** Data Warehousing and Mining - Micro Project Phase 3
**Presented By:** [Your Name/Team]

---

### Slide 2: Problem Statement & Objectives
**Problem Statement:**
Individuals struggle to find optimal fitness goals based on complex body and lifestyle metrics.

**Objectives:**
- Predict optimal fitness goals using Machine Learning.
- Discover natural health groupings via unsupervised clustering.
- Develop an interactive web dashboard for real-time predictions.

---

### Slide 3: Dataset Details
- **Source:** Synthetic generation mimicking real-world nutritional constraints.
- **Size:** 1,500 records.
- **Key Attributes:**
  - *Demographics:* Age, Height, Weight, BMI
  - *Diet:* Calories, Protein, Water Intake
  - *Activity:* Daily Steps, Workout Minutes
- **Target Variable:** Fitness Goal (e.g., Weight Loss, Muscle Gain)

---

### Slide 4: Data Warehouse Design
*Theoretical Design satisfying the DWM Rubric*

**Star Schema Proposed:**
- **Fact_User_Health:** Measures metrics like BMI, Calories, Steps.
- **Dim_User:** Tracks User ID, Name, Age.
- **Dim_Goal:** Stores Goal Descriptions.
- **Dim_Time:** Captures exact timestamp of prediction.

---

### Slide 5: ETL Process
- **Extract:** User data captured via Flask Web Form.
- **Transform:** 
  - Derived attributes calculated (e.g., BMI).
  - Data scaled using Scikit-Learn's `StandardScaler`.
- **Load:** Transformed data loaded into the AI model for prediction and into an `SQLite` database for historical archiving.

---

### Slide 6: Data Mining Implementation
**Techniques Applied:**
1. **Unsupervised Learning (K-Means Clustering):**
   - Segregates users into 4 health profile clusters.
2. **Supervised Learning (Decision Tree Classifier):**
   - `max_depth = 6`
   - Mimics human logic to assign discrete goals (Weight Loss, Maintain, etc.).

---

### Slide 7: Results & Visualization (Model Performance)
- **Model Performance Metrics:** 
  - **Accuracy:** 99.6%
  - **Precision:** 99.0%
  - **Recall:** 100.0%
- **Dynamic Visuals:** 
  - Chart.js integration generates real-time Bar Charts comparing the user's specific diet inputs.
  - Generates clear Heatmaps (Confusion Matrix) and Distribution plots.

---

### Slide 8: Interpretation of Results (Business Insights)
- **Hyper-Personalization:** The high accuracy model allows fitness businesses to automate premium diet coaching, reducing overhead costs.
- **Customer Segmentation:** K-Means clustering identifies distinct user groups (e.g., sedentary vs. highly active). This enables highly targeted marketing for supplements or gym memberships based directly on user data.

---

### Slide 9: Advanced Component: Web Dashboard
- **Modern UI:** Built a complete Flask application featuring a premium, glassmorphic design.
- **Database Integration:** Replaced static outputs with a dynamic "User Database" tab that stores and retrieves historical predictions via SQLite.

---

### Slide 9: Challenges & Solutions
- **Challenge:** Imbalanced feature scaling (e.g., 2000 Calories vs. 50g Protein) affecting visual representation.
- **Solution:** Standardized inputs locally inside `Chart.js` for clean visual comparison on a single graph.
- **Challenge:** Generating biologically accurate synthetic data.
- **Solution:** Applied strict conditional logic to bound BMI and workout metrics realistically.

---

### Slide 10: Conclusion & Future Scope
**Conclusion:**
Successfully mapped Data Warehousing pipelines to advanced Data Mining algorithms to create a robust, end-to-end fitness application.

**Future Scope:**
- Integration with Smartwatches via APIs for automatic data Extraction.
- Upgrading to a Cloud Data Warehouse (like Snowflake) to handle massive datasets.

---

### Slide 11: Final Demonstration
*(Showcase the Web App)*
- Demonstrate the Web Form.
- Show the Real-Time Chart Generation.
- Open the Database Records tab.
