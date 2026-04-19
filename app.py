import os
import sqlite3
from datetime import datetime
from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
dt_model_path = os.path.join(BASE_DIR, 'dt_model.pkl')
kmeans_model_path = os.path.join(BASE_DIR, 'kmeans_model.pkl')
scaler_path = os.path.join(BASE_DIR, 'scaler.pkl')
classes_path = os.path.join(BASE_DIR, 'classes.pkl')
db_path = os.path.join(BASE_DIR, 'fitness.db')

# Load ML Models
try:
    dt_model = joblib.load(dt_model_path)
    kmeans_model = joblib.load(kmeans_model_path)
    scaler = joblib.load(scaler_path)
    classes = joblib.load(classes_path)
except FileNotFoundError:
    print("Warning: Model files not found. Please run model.py first.")

# Initialize Database
def init_db():
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            bmi REAL,
            calories INTEGER,
            protein INTEGER,
            goal TEXT,
            cluster INTEGER,
            timestamp DATETIME
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        name = request.form['name']
        age = int(request.form['age'])
        height_cm = float(request.form['height'])
        weight_kg = float(request.form['weight'])
        calories = int(request.form['calories'])
        protein = int(request.form['protein'])
        steps = int(request.form['steps'])
        workout = int(request.form['workout'])
        water = float(request.form['water'])

        # BMI Calculation
        height_m = height_cm / 100
        bmi = weight_kg / (height_m ** 2)

        # Prepare features array
        features = np.array([[age, height_cm, weight_kg, bmi, calories, protein, steps, workout, water]])
        
        # Scale features
        scaled_features = scaler.transform(features)

        # Prediction
        goal_pred = dt_model.predict(scaled_features)[0]
        
        # Clustering
        cluster_pred = kmeans_model.predict(scaled_features)[0]

        # Save to DB
        conn = sqlite3.connect(db_path)
        c = conn.cursor()
        c.execute('INSERT INTO predictions (name, age, bmi, calories, protein, goal, cluster, timestamp) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                  (name, age, round(bmi, 1), calories, protein, goal_pred, int(cluster_pred), datetime.now()))
        conn.commit()
        conn.close()

        result_data = {
            'name': name,
            'age': age,
            'bmi': round(bmi, 1),
            'goal': goal_pred,
            'cluster': int(cluster_pred),
            'calories': calories,
            'protein': protein,
            'steps': steps
        }

        return render_template('result.html', data=result_data)

    except Exception as e:
        return f"An error occurred: {str(e)}", 400

@app.route('/database')
def database():
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('SELECT * FROM predictions ORDER BY timestamp DESC')
    records = c.fetchall()
    conn.close()
    return render_template('records.html', records=records)

if __name__ == '__main__':
    app.run(debug=True)
