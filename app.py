import os

os.environ["TEMP"] = "C:\\Temp"
os.environ["TMP"] = "C:\\Temp"

import sqlite3
import pandas as pd
import joblib

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

from collections import Counter

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    session,
    flash,
    send_file,
    jsonify
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from report_generator import generate_report

app = Flask(__name__)

app.secret_key = "ai_health_secret_key"

DATABASE = "database/users.db"
MODEL_PATH = "models/disease_model.pkl"

os.makedirs("database", exist_ok=True)
os.makedirs("models", exist_ok=True)
os.makedirs("reports", exist_ok=True)
os.makedirs("uploads", exist_ok=True)
os.makedirs("static/charts", exist_ok=True)

# ======================
# DATABASE
# ======================

def create_tables():

    conn = sqlite3.connect(DATABASE)

    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        profile_image TEXT DEFAULT 'default.png'
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS predictions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        symptoms TEXT,
        disease TEXT,
        confidence REAL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS reports(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        filename TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS chat_history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        message TEXT,
        response TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


create_tables()

# ======================
# DATABASE CONNECTION
# ======================

def get_db():

    return sqlite3.connect(DATABASE)

# ======================
# CHART FUNCTIONS
# ======================

def disease_bar_chart():

    db = get_db()

    cur = db.cursor()

    cur.execute(
        "SELECT disease FROM predictions"
    )

    diseases = [row[0] for row in cur.fetchall()]

    db.close()

    if len(diseases) == 0:
        return

    counts = Counter(diseases)

    plt.figure(figsize=(6,4))

    plt.bar(
        counts.keys(),
        counts.values()
    )

    plt.title("Disease Distribution")

    plt.ylabel("Patients")

    plt.xticks(rotation=20)

    plt.tight_layout()

    plt.savefig(
        "static/charts/bar_chart.png"
    )

    plt.close()


def disease_pie_chart():

    db = get_db()

    cur = db.cursor()

    cur.execute(
        "SELECT disease FROM predictions"
    )

    diseases = [row[0] for row in cur.fetchall()]

    db.close()

    if len(diseases) == 0:
        return

    counts = Counter(diseases)

    plt.figure(figsize=(5,5))

    plt.pie(
        counts.values(),
        labels=counts.keys(),
        autopct="%1.1f%%"
    )

    plt.title("Disease Distribution")

    plt.tight_layout()

    plt.savefig(
        "static/charts/pie_chart.png"
    )

    plt.close() 
    # ======================
# TRAIN MODEL
# ======================

def train_model():

    train = pd.read_csv("Training.csv")
    test = pd.read_csv("Testing.csv")

    train = train.loc[
        :,
        ~train.columns.str.contains("^Unnamed")
    ]

    test = test.loc[
        :,
        ~test.columns.str.contains("^Unnamed")
    ]

    X_train = train.drop(
        "prognosis",
        axis=1
    )

    y_train = train["prognosis"]

    X_test = test.drop(
        "prognosis",
        axis=1
    )

    y_test = test["prognosis"]

    X_test = X_test.reindex(
        columns=X_train.columns,
        fill_value=0
    )

    dt = DecisionTreeClassifier(
        random_state=42
    )

    rf = RandomForestClassifier(
        n_estimators=200,
        random_state=42
    )

    dt.fit(
        X_train,
        y_train
    )

    rf.fit(
        X_train,
        y_train
    )

    dt_acc = accuracy_score(
        y_test,
        dt.predict(X_test)
    )

    rf_acc = accuracy_score(
        y_test,
        rf.predict(X_test)
    )

    print(
        "Decision Tree Accuracy:",
        dt_acc
    )

    print(
        "Random Forest Accuracy:",
        rf_acc
    )

    best_model = (
        rf
        if rf_acc >= dt_acc
        else dt
    )

    joblib.dump(
        best_model,
        MODEL_PATH
    )


if not os.path.exists(
    MODEL_PATH
):
    train_model()

model = joblib.load(
    MODEL_PATH
)


# ======================
# HOME
# ======================

@app.route("/")
def home():

    if "user_id" in session:
        return redirect(
            "/dashboard"
        )

    return redirect(
        "/login"
    )


# ======================
# REGISTER
# ======================

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        name = request.form[
            "name"
        ]

        email = request.form[
            "email"
        ]

        password = request.form[
            "password"
        ]

        db = get_db()

        cur = db.cursor()

        cur.execute(
            """
            SELECT *
            FROM users
            WHERE email=?
            """,
            (email,)
        )

        existing = cur.fetchone()

        if existing:

            flash(
                "Email already exists."
            )

            db.close()

            return redirect(
                "/register"
            )

        hashed_password = (
            generate_password_hash(
                password
            )
        )

        cur.execute("""
            INSERT INTO users
            (
                name,
                email,
                password
            )
            VALUES
            (?,?,?)
        """, (
            name,
            email,
            hashed_password
        ))

        db.commit()

        db.close()

        flash(
            "Registration successful."
        )

        return redirect(
            "/login"
        )

    return render_template(
        "register.html"
    )


# ======================
# LOGIN
# ======================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        email = request.form[
            "email"
        ].strip()

        password = request.form[
            "password"
        ]

        db = get_db()

        cur = db.cursor()

        cur.execute("""
            SELECT *
            FROM users
            WHERE email=?
        """, (
            email,
        ))

        user = cur.fetchone()

        db.close()

        if user:

            stored_password = user[3]

            try:

                valid = (
                    check_password_hash(
                        stored_password,
                        password
                    )
                )

            except Exception:

                flash(
                    "Invalid account. Please register again."
                )

                return redirect(
                    "/register"
                )

            if valid:

                session[
                    "user_id"
                ] = user[0]

                session[
                    "name"
                ] = user[1]

                flash(
                    "Login successful."
                )

                return redirect(
                    "/dashboard"
                )

        flash(
            "Invalid email or password."
        )

    return render_template(
        "login.html"
    )


# ======================
# LOGOUT
# ======================

@app.route("/logout")
def logout():

    session.clear()

    flash(
        "Logged out successfully."
    )

    return redirect(
        "/login"
    ) 
#==================
#Dashboard
#==================
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db()
    cur = db.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM predictions
        WHERE user_id=?
    """, (session["user_id"],))

    total_predictions = cur.fetchone()[0]

    cur.execute("""
        SELECT COUNT(DISTINCT disease)
        FROM predictions
    """)

    total_diseases = cur.fetchone()[0]

    cur.execute("""
        SELECT COUNT(*)
        FROM reports
        WHERE user_id=?
    """, (session["user_id"],))

    total_reports = cur.fetchone()[0]

    db.close()

    return render_template(
        "dashboard.html",
        name=session["name"],
        total_predictions=total_predictions,
        total_reports=total_reports,
        total_diseases=total_diseases
    )

# ======================
# CHAT PAGE
# ======================

@app.route("/chat")
def chat():

    if "user_id" not in session:
        return redirect("/login")

    return render_template(
        "chatbot.html"
    )


# ======================
# AI CHAT
# ======================

@app.route("/ask", methods=["POST"])
def ask():

    if "user_id" not in session:

        return jsonify({
            "response":
            "Please login first."
        })

    message = request.form["message"]

    response = f"""
🩺 AI Health Assistant

Symptoms:
{message}

Recommendations:

• Drink enough water.
• Take proper rest.
• Eat nutritious food.
• Avoid self-medication.
• Consult a doctor if symptoms persist.

⚠ This is not professional medical advice.
"""

    db = get_db()

    cur = db.cursor()

    cur.execute("""
        INSERT INTO chat_history
        (
            user_id,
            message,
            response
        )
        VALUES (?,?,?)
    """, (
        session["user_id"],
        message,
        response
    ))

    db.commit()

    db.close()

    return jsonify({
        "response": response
    })


# ======================
# PREDICTION
# ======================

@app.route("/predict", methods=["POST"])
def predict():

    if "user_id" not in session:
        return redirect("/login")

    symptoms = request.form["symptoms"]

    data = pd.read_csv(
        "Training.csv"
    )

    data = data.loc[
        :,
        ~data.columns.str.contains(
            "^Unnamed"
        )
    ]

    columns = data.drop(
        "prognosis",
        axis=1
    ).columns

    user_symptoms = [
        s.strip().lower()
        for s in symptoms.split(",")
    ]

    vector = []

    for col in columns:

        if col.lower() in user_symptoms:
            vector.append(1)
        else:
            vector.append(0)

    disease = model.predict(
        [vector]
    )[0]

    try:

        confidence = round(
            max(
                model.predict_proba(
                    [vector]
                )[0]
            ) * 100,
            2
        )

    except:

        confidence = 95.0

    disease_data = {

        "Fungal infection": {
            "medicine": "Antifungal medicines",
            "diet": "Fresh vegetables and fruits",
            "exercise": "Walking",
            "doctor": "Dermatologist",
            "severity": "Low"
        },

        "Migraine": {
            "medicine": "Pain relievers",
            "diet": "Avoid caffeine",
            "exercise": "Yoga",
            "doctor": "Neurologist",
            "severity": "Medium"
        },

        "Common Cold": {
            "medicine": "Paracetamol",
            "diet": "Warm fluids",
            "exercise": "Rest",
            "doctor": "General Physician",
            "severity": "Low"
        },

        "Diabetes": {
            "medicine": "Blood sugar medication",
            "diet": "Low sugar diet",
            "exercise": "Daily walking",
            "doctor": "Endocrinologist",
            "severity": "High"
        },

        "Hypertension": {
            "medicine": "Blood pressure medicine",
            "diet": "Low salt diet",
            "exercise": "Cardio exercise",
            "doctor": "Cardiologist",
            "severity": "High"
        }

    }

    info = disease_data.get(
        disease,
        {
            "medicine":
            "Consult physician",

            "diet":
            "Balanced diet",

            "exercise":
            "Light walking",

            "doctor":
            "General Physician",

            "severity":
            "Medium"
        }
    )

    medicines = info["medicine"]

    diet = info["diet"]

    exercise = info["exercise"]

    doctor = info["doctor"]

    severity = info["severity"]

    if severity == "High":

        warning = (
            "⚠ Immediate medical consultation is recommended."
        )

    elif severity == "Medium":

        warning = (
            "⚠ Monitor symptoms and consult a doctor."
        )

    else:

        warning = (
            "Maintain proper rest and hydration."
        )

    db = get_db()

    cur = db.cursor()

    cur.execute("""
        INSERT INTO predictions
        (
            user_id,
            symptoms,
            disease,
            confidence
        )
        VALUES (?,?,?,?)
    """, (
        session["user_id"],
        symptoms,
        disease,
        confidence
    ))

    db.commit()

    # Generate graphs

    disease_bar_chart()

    disease_pie_chart()

    db.close()

    return render_template(
        "report.html",

        disease=disease,

        confidence=confidence,

        symptoms=symptoms,

        medicines=medicines,

        diet=diet,

        exercise=exercise,

        doctor=doctor,

        severity=severity,

        warning=warning
    ) 
# ======================
# HISTORY
# ======================

@app.route("/history")
def history():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db()

    cur = db.cursor()

    cur.execute("""
        SELECT
        disease,
        confidence,
        created_at
        FROM predictions
        WHERE user_id=?
        ORDER BY id DESC
    """, (
        session["user_id"],
    ))

    records = cur.fetchall()

    db.close()

    return render_template(
        "history.html",
        records=records
    )


#@app.route("/analytics")
def analytics():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db()
    cur = db.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM predictions
    """)
    total_predictions = cur.fetchone()[0]

    cur.execute("""
        SELECT COUNT(DISTINCT disease)
        FROM predictions
    """)
    total_diseases = cur.fetchone()[0]

    cur.execute("""
        SELECT disease, COUNT(*)
        FROM predictions
        GROUP BY disease
        ORDER BY COUNT(*) DESC
        LIMIT 1
    """)

    row = cur.fetchone()

    if row:
        common_disease = row[0]
    else:
        common_disease = "None"

    db.close()

    return render_template(
        "analytics.html",
        total_predictions=total_predictions,
        total_diseases=total_diseases,
        common_disease=common_disease
    )
# ======================
# PROFILE
# ======================

@app.route("/profile", methods=["GET", "POST"])
def profile():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db()

    cur = db.cursor()

    if request.method == "POST":

        name = request.form["name"]

        cur.execute("""
            UPDATE users
            SET name=?
            WHERE id=?
        """, (
            name,
            session["user_id"]
        ))

        db.commit()

        session["name"] = name

        flash("Profile updated successfully.")

    cur.execute("""
        SELECT *
        FROM users
        WHERE id=?
    """, (
        session["user_id"],
    ))

    user = cur.fetchone()

    db.close()

    return render_template(
        "profile.html",
        user=user
    )


# ======================
# DOWNLOAD REPORT
# ======================

@app.route("/download/<disease>")
def download(disease):

    if "user_id" not in session:
        return redirect("/login")

    filename = f"reports/{disease}.pdf"

    generate_report(
        filename,
        session["name"],
        disease,
        disease,
        95,
        "Consult physician",
        "Healthy diet",
        "Walking",
        "Visit doctor"
    )

    db = get_db()

    cur = db.cursor()

    cur.execute("""
        INSERT INTO reports
        (
            user_id,
            filename
        )
        VALUES (?,?)
    """, (
        session["user_id"],
        filename
    ))

    db.commit()

    db.close()

    return send_file(
        filename,
        as_attachment=True
    )


# ======================
# SEARCH
# ======================

@app.route("/search")
def search():

    keyword = request.args.get(
        "q",
        ""
    )

    db = get_db()

    cur = db.cursor()

    cur.execute("""
        SELECT disease,
               confidence
        FROM predictions
        WHERE disease LIKE ?
    """, (
        "%" + keyword + "%",
    ))

    results = cur.fetchall()

    db.close()

    return jsonify(results)


# ======================
# CHAT HISTORY API
# ======================

@app.route("/chat_history")
def chat_history():

    if "user_id" not in session:
        return jsonify([])

    db = get_db()

    cur = db.cursor()

    cur.execute("""
        SELECT
        message,
        response,
        created_at
        FROM chat_history
        WHERE user_id=?
        ORDER BY id ASC
    """, (
        session["user_id"],
    ))

    chats = cur.fetchall()

    db.close()

    return jsonify(chats)


# ======================
# CLEAR CHAT
# ======================

@app.route("/clear_chat")
def clear_chat():

    if "user_id" not in session:
        return jsonify({"status":"error"})

    db = get_db()
    cur = db.cursor()

    cur.execute("""
        DELETE FROM chat_history
        WHERE user_id=?
    """, (
        session["user_id"],
    ))

    db.commit()
    db.close()

    return jsonify({
        "status":"success"
    })

# ======================
# ERROR PAGES
# ======================

@app.errorhandler(404)
def page_not_found(error):

    return render_template(
        "404.html"
    ), 404


@app.errorhandler(500)
def internal_error(error):

    return render_template(
        "500.html"
    ), 500


# ======================
# RUN APPLICATION
# ======================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )