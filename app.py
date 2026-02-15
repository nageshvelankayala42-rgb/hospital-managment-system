from flask import Flask, render_template, request, redirect
import mysql.connector
import os
import sys

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "yourpassword")
DB_NAME = os.getenv("DB_NAME", "hospital_db")

try:
    db = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )
except mysql.connector.Error as e:
    print(f"ERROR: cannot connect to database ({e})")
    print("Tip: set DB_PASSWORD environment variable or fix credentials in `app.py`")
    sys.exit(1)

cursor = db.cursor()

@app.route('/')
def index():
    cursor.execute("SELECT * FROM doctors")
    doctors = cursor.fetchall()

    cursor.execute("SELECT * FROM patients")
    patients = cursor.fetchall()

    return render_template("index.html", doctors=doctors, patients=patients)

@app.route('/add_doctor', methods=['POST'])
def add_doctor():
    name = request.form['name']
    specialization = request.form['specialization']
    phone = request.form['phone']

    cursor.execute(
        "INSERT INTO doctors (name, specialization, phone) VALUES (%s,%s,%s)",
        (name, specialization, phone)
    )
    db.commit()
    return redirect('/')

@app.route('/add_patient', methods=['POST'])
def add_patient():
    name = request.form['name']
    age = request.form['age']
    disease = request.form['disease']
    doctor_id = request.form['doctor_id']

    cursor.execute(
        "INSERT INTO patients (name, age, disease, doctor_id) VALUES (%s,%s,%s,%s)",
        (name, age, disease, doctor_id)
    )
    db.commit()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)
