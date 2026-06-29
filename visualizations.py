import matplotlib.pyplot as plt
import sqlite3

DATABASE = "database/users.db"

def disease_bar_chart():

    conn = sqlite3.connect(DATABASE)

    cur = conn.cursor()

    cur.execute("""
        SELECT disease,
        COUNT(*)
        FROM predictions
        GROUP BY disease
    """)

    data = cur.fetchall()

    conn.close()

    diseases = [x[0] for x in data]
    counts = [x[1] for x in data]

    plt.figure(figsize=(5,3))

    plt.bar(
        diseases,
        counts
    )

    plt.title("Disease Distribution")

    plt.xlabel("Disease")

    plt.ylabel("Patients")

    plt.xticks(rotation=20)

    plt.tight_layout()

    plt.savefig(
        "static/charts/bar_chart.png"
    )

    plt.close() 
def disease_pie_chart():

    conn = sqlite3.connect(DATABASE)

    cur = conn.cursor()

    cur.execute("""
        SELECT disease,
        COUNT(*)
        FROM predictions
        GROUP BY disease
    """)

    data = cur.fetchall()

    conn.close()

    diseases = [x[0] for x in data]
    counts = [x[1] for x in data]

    plt.figure(figsize=(4,4))

    plt.pie(
        counts,
        labels=diseases,
        autopct="%1.1f%%"
    )

    plt.tight_layout()

    plt.savefig(
        "static/charts/pie_chart.png"
    )

    plt.close()