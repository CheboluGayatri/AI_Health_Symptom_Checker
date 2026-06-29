import os
import joblib
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

MODEL_PATH = "models/disease_model.pkl"


def train_model():

    train = pd.read_csv("Training.csv")
    test = pd.read_csv("Testing.csv")

    # Remove unwanted columns
    train = train.loc[:, ~train.columns.str.contains("^Unnamed")]
    test = test.loc[:, ~test.columns.str.contains("^Unnamed")]

    X_train = train.drop("prognosis", axis=1)
    y_train = train["prognosis"]

    X_test = test.drop("prognosis", axis=1)
    y_test = test["prognosis"]

    # Make sure both datasets have identical columns
    X_test = X_test.reindex(
        columns=X_train.columns,
        fill_value=0
    )

    dt_model = DecisionTreeClassifier(
        random_state=42
    )

    rf_model = RandomForestClassifier(
        n_estimators=200,
        random_state=42
    )

    dt_model.fit(X_train, y_train)
    rf_model.fit(X_train, y_train)

    dt_acc = accuracy_score(
        y_test,
        dt_model.predict(X_test)
    )

    rf_acc = accuracy_score(
        y_test,
        rf_model.predict(X_test)
    )

    print(f"Decision Tree Accuracy: {dt_acc:.4f}")
    print(f"Random Forest Accuracy: {rf_acc:.4f}")

    if rf_acc >= dt_acc:
        best_model = rf_model
        print("Best Model: Random Forest")
    else:
        best_model = dt_model
        print("Best Model: Decision Tree")

    os.makedirs("models", exist_ok=True)

    joblib.dump(best_model, MODEL_PATH)

    print("Model saved successfully.")


if __name__ == "__main__":
    train_model()