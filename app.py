
from flask import Flask, render_template, request, redirect, url_for, session
import pickle
import pandas as pd
from pathlib import Path
from recommendations import get_recommendations

app = Flask(__name__)
app.secret_key = "aurelia_health_screening_key"

# Load trained model
model_path = Path(__file__).parent / "final_model (1).pkl"

with open(model_path, "rb") as file:
    model = pickle.load(file)


# Original dataset feature order
FEATURES = [
    "HighBP", "HighChol", "CholCheck", "BMI", "Smoker",
    "Stroke", "HeartDiseaseorAttack", "PhysActivity",
    "Fruits", "Veggies", "HvyAlcoholConsump",
    "AnyHealthcare", "NoDocbcCost", "GenHlth",
    "MentHlth", "PhysHlth", "DiffWalk", "Sex",
    "Age", "Education", "Income"
]


def save_answers():
    if "screening" not in session:
        session["screening"] = {}

    answers = session["screening"]

    for key, value in request.form.items():
        answers[key] = value

    session["screening"] = answers
    session.modified = True


def get_answers():
    return session.get("screening", {})


# HOME
@app.route("/")
def home():
    return render_template("index.html")


# START SCREENING
@app.route("/prediction")
def prediction():
    session.pop("screening", None)
    return render_template("prediction.html")


# STEP 1: HEALTH HISTORY
@app.route("/health-history", methods=["GET", "POST"])
def health_history():

    if request.method == "POST":
        save_answers()
        return redirect(url_for("daily_habits"))

    return render_template(
        "health_history.html",
        data=get_answers()
    )


# STEP 2: DAILY HABITS
@app.route("/daily-habits", methods=["GET", "POST"])
def daily_habits():

    if request.method == "POST":
        save_answers()
        return redirect(url_for("health_access"))

    return render_template(
        "daily_habits.html",
        data=get_answers()
    )


# STEP 3: HEALTH ACCESS
@app.route("/health-access", methods=["GET", "POST"])
def health_access():

    if request.method == "POST":
        save_answers()
        return redirect(url_for("general_health"))

    return render_template(
        "health_access.html",
        data=get_answers()
    )


# STEP 4: GENERAL HEALTH
@app.route("/general-health")
def general_health():

    return render_template(
        "general_health.html",
        data=get_answers()
    )


# FINAL PREDICTION
@app.route("/predict", methods=["POST"])
def predict():

    try:
        save_answers()

        answers = get_answers()

        # Check that all 21 features are available
        missing = [
            feature for feature in FEATURES
            if feature not in answers
        ]

        if missing:
            return (
                "Some answers are missing. "
                "Please complete all four steps.",
                400
            )

        # Convert answers to numeric values
        values = {
            feature: float(answers[feature])
            for feature in FEATURES
        }

        # Create input DataFrame
        input_data = pd.DataFrame(
            [[values[feature] for feature in FEATURES]],
            columns=FEATURES
        )

        # ML prediction
        result = int(model.predict(input_data)[0])

        # Rule-based recommendations
        advice = get_recommendations(result, values)

        return render_template(
            "result.html",
            prediction=result,
            advice=advice
        )

    except (ValueError, KeyError):
        return "Invalid or missing input. Please check your answers.", 400

    except Exception:
        app.logger.exception("Prediction error")
        return "Unable to generate prediction. Please check your model.", 500


# OTHER PAGES
@app.route("/lifestyle")
def lifestyle():
    return render_template("lifestyle.html")


@app.route("/doctors")
def doctors():
    return render_template("doctors.html")


if __name__ == "__main__":
    app.run(debug=True)
