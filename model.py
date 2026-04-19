import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.cluster import KMeans
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib
import os

np.random.seed(42)

def generate_diet_fitness_data(num_samples=1500):
    """Generates synthetic diet and fitness data."""
    student_ids = [f'USR{str(i).zfill(4)}' for i in range(1, num_samples + 1)]
    
    # Demographics & Body Metrics
    age = np.random.randint(18, 60, num_samples)
    height_cm = np.random.normal(170, 10, num_samples).clip(150, 195)
    weight_kg = np.random.normal(75, 15, num_samples).clip(45, 120)
    
    # BMI Calculation
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    
    # Lifestyle Metrics
    calories_consumed = np.random.normal(2500, 500, num_samples).clip(1200, 4500)
    protein_g = np.random.normal(90, 30, num_samples).clip(40, 200)
    steps_per_day = np.random.normal(7000, 3000, num_samples).clip(1000, 20000)
    workout_mins_per_day = np.random.normal(45, 20, num_samples).clip(0, 120)
    water_liters = np.random.normal(2.5, 0.8, num_samples).clip(1.0, 5.0)

    # Goal Classification Logic (Target Variable)
    goals = []
    for i in range(num_samples):
        b = bmi[i]
        cal = calories_consumed[i]
        work = workout_mins_per_day[i]
        
        if b < 18.5:
            goals.append("Weight Gain")
        elif b >= 25 and cal > 2800:
            goals.append("Weight Loss")
        elif b >= 25 and cal <= 2800 and work > 40:
            goals.append("Fat Loss / Muscle Gain") # Recomposition
        elif 18.5 <= b < 25 and work > 30 and protein_g[i] > 100:
            goals.append("Muscle Gain")
        else:
            goals.append("Maintain Fitness")

    df = pd.DataFrame({
        'User_ID': student_ids,
        'Age': age.astype(int),
        'Height_cm': height_cm.round(1),
        'Weight_kg': weight_kg.round(1),
        'BMI': bmi.round(2),
        'Calories': calories_consumed.astype(int),
        'Protein_g': protein_g.astype(int),
        'Steps': steps_per_day.astype(int),
        'Workout_Mins': workout_mins_per_day.astype(int),
        'Water_L': water_liters.round(1),
        'Fitness_Goal': goals
    })
    
    return df

def generate_visualizations(df):
    """Generates and saves visualizations."""
    os.makedirs('static/images', exist_ok=True)
    
    # Set style
    sns.set_theme(style="whitegrid")

    # 1. Goal Distribution
    plt.figure(figsize=(10, 6))
    sns.countplot(data=df, y='Fitness_Goal', palette='viridis', order=df['Fitness_Goal'].value_counts().index)
    plt.title('Distribution of Fitness Goals')
    plt.xlabel('Count')
    plt.ylabel('Goal')
    plt.tight_layout()
    plt.savefig('static/images/goal_distribution.png')
    plt.close()

    # 2. BMI vs Calories
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='BMI', y='Calories', hue='Fitness_Goal', palette='Set2', alpha=0.7)
    plt.title('BMI vs Daily Calories Intake')
    plt.xlabel('BMI')
    plt.ylabel('Calories')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('static/images/bmi_vs_calories.png')
    plt.close()

def main():
    print("Generating dataset...")
    df = generate_diet_fitness_data(1500)
    df.to_csv('diet_fitness_data.csv', index=False)
    print("Dataset saved to diet_fitness_data.csv")

    print("Generating visualizations...")
    generate_visualizations(df)
    print("Visualizations saved to static/images/")

    # Data Preprocessing
    features = ['Age', 'Height_cm', 'Weight_kg', 'BMI', 'Calories', 'Protein_g', 'Steps', 'Workout_Mins', 'Water_L']
    X = df[features]
    y = df['Fitness_Goal']

    # K-Means Clustering (For Unsupervised Mining Requirement)
    print("\n--- K-Means Clustering ---")
    scaler = StandardScaler()
    X_scaled_full = scaler.fit_transform(X)
    kmeans = KMeans(n_clusters=4, random_state=42)
    df['Cluster'] = kmeans.fit_predict(X_scaled_full)
    joblib.dump(kmeans, 'kmeans_model.pkl')
    print("K-Means Model saved.")

    # Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    X_train_scaled = scaler.transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Train Decision Tree (For Classification Requirement)
    print("\n--- Decision Tree Classification ---")
    dt_model = DecisionTreeClassifier(random_state=42, max_depth=6)
    dt_model.fit(X_train_scaled, y_train)
    dt_preds = dt_model.predict(X_test_scaled)
    
    acc = accuracy_score(y_test, dt_preds)
    print(f"Accuracy: {acc:.4f}")
    
    cm = confusion_matrix(y_test, dt_preds)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=dt_model.classes_, yticklabels=dt_model.classes_)
    plt.title('Confusion Matrix - Decision Tree')
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.xticks(rotation=45)
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.savefig('static/images/confusion_matrix.png')
    plt.close()

    print("\nSaving Decision Tree model and Scaler...")
    joblib.dump(dt_model, 'dt_model.pkl')
    joblib.dump(scaler, 'scaler.pkl')
    # Save the target classes to map predictions easily
    joblib.dump(dt_model.classes_, 'classes.pkl')
    print("Models and scaler saved successfully.")

if __name__ == '__main__':
    main()
