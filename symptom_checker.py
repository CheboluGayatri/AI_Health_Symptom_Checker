import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

MODEL_PATH = "models/disease_model.pkl"


def train_model():

    train = pd.read_csv("Training.csv")
    test = pd.read_csv("Testing.csv")

    X_train = train.drop("prognosis", axis=1)
    y_train = train["prognosis"]

    X_test = test.drop("prognosis", axis=1)
    y_test = test["prognosis"]

    dt = DecisionTreeClassifier()
    rf = RandomForestClassifier(n_estimators=200)

    dt.fit(X_train, y_train)
    rf.fit(X_train, y_train)

    dt_acc = accuracy_score(y_test, dt.predict(X_test))
    rf_acc = accuracy_score(y_test, rf.predict(X_test))

    best_model = rf if rf_acc > dt_acc else dt

    joblib.dump(best_model, MODEL_PATH)

    return dt_acc, rf_acc


def load_model():
    return joblib.load(MODEL_PATH)


def predict(symptom_vector):
    model = load_model()
    return model.predict([symptom_vector])[0]