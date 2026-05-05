from flask import Blueprint, render_template, request, redirect, url_for, session
from .scenario_generator import get_training_scenarios


main = Blueprint("main", __name__)


@main.route("/")
def index():
    return render_template("index.html")


@main.route("/start")
def start_quiz():
    scenarios = get_training_scenarios(count=6)
    session["scenarios"] = scenarios
    session["current_index"] = 0
    session["score"] = 0
    session["answers"] = []
    return redirect(url_for("main.quiz"))


@main.route("/quiz", methods=["GET", "POST"])
def quiz():
    scenarios = session.get("scenarios", [])
    current_index = session.get("current_index", 0)

    if not scenarios:
        return redirect(url_for("main.index"))

    if request.method == "POST":
        selected_answer = request.form.get("answer")
        current_scenario = scenarios[current_index]
        correct_answer = current_scenario["label"]

        is_correct = selected_answer == correct_answer

        if is_correct:
            session["score"] = session.get("score", 0) + 1

        answers = session.get("answers", [])
        answers.append({
            "subject": current_scenario["subject"],
            "sender": current_scenario["sender"],
            "selected_answer": selected_answer,
            "correct_answer": correct_answer,
            "is_correct": is_correct,
            "explanation": current_scenario["explanation"],
            "indicators": current_scenario["indicators"],
        })
        session["answers"] = answers

        current_index += 1
        session["current_index"] = current_index

        if current_index >= len(scenarios):
            return redirect(url_for("main.result"))

    current_scenario = scenarios[current_index]
    progress = int(((current_index + 1) / len(scenarios)) * 100)

    return render_template(
        "quiz.html",
        scenario=current_scenario,
        question_number=current_index + 1,
        total_questions=len(scenarios),
        progress=progress,
    )


@main.route("/result")
def result():
    score = session.get("score", 0)
    answers = session.get("answers", [])
    total = len(answers)

    accuracy = round((score / total) * 100, 1) if total > 0 else 0

    return render_template(
        "result.html",
        score=score,
        total=total,
        accuracy=accuracy,
        answers=answers,
    )


@main.route("/dashboard")
def dashboard():
    answers = session.get("answers", [])
    total = len(answers)
    correct = sum(1 for answer in answers if answer["is_correct"])
    incorrect = total - correct
    phishing_seen = sum(1 for answer in answers if answer["correct_answer"] == "phishing")
    safe_seen = sum(1 for answer in answers if answer["correct_answer"] == "safe")

    accuracy = round((correct / total) * 100, 1) if total > 0 else 0

    return render_template(
        "dashboard.html",
        total=total,
        correct=correct,
        incorrect=incorrect,
        phishing_seen=phishing_seen,
        safe_seen=safe_seen,
        accuracy=accuracy,
    )
