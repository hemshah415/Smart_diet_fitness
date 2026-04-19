# Smart Diet and Fitness System

A comprehensive Machine Learning Web Application designed to predict optimal fitness goals and provide data-driven lifestyle insights using modern Data Mining techniques.

![Home Page UI](static/images/home.png)

## Core Features

- **Automated Goal Prediction:** Utilizes a custom-trained **Decision Tree Classifier** to predict whether a user should focus on Weight Loss, Muscle Gain, Recomposition, or Maintenance.
- **Dynamic Chart.js Visualizations:** The dashboard renders beautiful, interactive bar charts comparing daily inputs (Calories, Protein, Steps) to visually track adherence to goals.
- **Historical Database Dashboard:** All predictions are securely logged to a robust **SQLite backend**, allowing trainers to view a chronological history of client assessments dynamically.
- **K-Means Clustering:** Employs unsupervised machine learning to group users into health clusters based on activity levels.
- **Premium Glassmorphic UI:** Built with an airy, bright-mode CSS design system mirroring top-tier professional web portals.

## Visual Walkthrough

### 1. Results Dashboard
Displays real-time model predictions alongside personalized visualizations for body metrics.
![Results Page UI](static/images/result.png)

### 2. User Database
Provides historical tracking of all queries, sorted chronologically with dynamic risk/goal badges.
![Database Page UI](static/images/database.png)

## Machine Learning Pipeline
1. **Extraction:** Form inputs are safely captured via Flask backend routing.
2. **Transformation:** Inputs are converted into derived features (like BMI) and scaled securely using `StandardScaler`.
3. **Mining Models:** 
    - **Accuracy:** 99.6%
    - **Precision:** 99.0%
    - **Recall:** 100.0%

## Tech Stack
- **Backend**: Python, Flask, SQLite
- **Machine Learning**: Scikit-Learn, Pandas, NumPy
- **Frontend**: HTML5, Vanilla CSS3, Chart.js
- **Browser Automation**: Playwright

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/hemshah415/Smart_diet_fitness.git
   cd Smart_diet_fitness
   ```

2. Install dependencies:
   ```bash
   pip install flask pandas numpy scikit-learn matplotlib seaborn
   ```

3. Launch the Server:
   ```bash
   python app.py
   ```

4. Open your browser to `http://127.0.0.1:5000/`.
