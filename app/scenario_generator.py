"""
Educational email scenario generator.

This module creates safe training examples for phishing awareness.
The generated examples are for classification practice only and should not
be used to contact real people or impersonate real organizations.
"""

import json
import random
from pathlib import Path


SCENARIO_PATH = Path("data/scenarios.json")


def load_base_scenarios():
    with open(SCENARIO_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def generate_ai_style_scenario():
    """
    Simulates an AI-generated training email by combining templates,
    senders, subjects, and warning indicators.
    """
    scenario_types = [
        {
            "label": "phishing",
            "sender": "security-alert@payrollverify.example",
            "subject": "Immediate action required: payroll access expiring",
            "body": (
                "Hello,\n\n"
                "Your payroll access will expire today unless you verify your account immediately. "
                "Please use the secure verification portal below to avoid losing access to your direct deposit settings.\n\n"
                "Verify now: http://payroll-verify-login.example\n\n"
                "Thank you,\nPayroll Security Team"
            ),
            "indicators": [
                "Creates urgency",
                "Requests account verification",
                "Uses a suspicious link",
                "Sender domain does not match a trusted company domain"
            ],
            "explanation": "This is phishing because it pressures the user to click a suspicious link and verify sensitive information."
        },
        {
            "label": "safe",
            "sender": "training@company.example",
            "subject": "Reminder: cybersecurity training due Friday",
            "body": (
                "Hi team,\n\n"
                "This is a reminder that cybersecurity awareness training is due Friday. "
                "Please access the training through the company learning portal from the intranet homepage.\n\n"
                "Thanks,\nSecurity Awareness Team"
            ),
            "indicators": [
                "No suspicious attachment",
                "No direct credential request",
                "Directs users to the official internal portal"
            ],
            "explanation": "This is safe because it does not request credentials and points users to the official company portal."
        },
        {
            "label": "phishing",
            "sender": "it-support@micros0ft-helpdesk.example",
            "subject": "Password reset required in 30 minutes",
            "body": (
                "Dear user,\n\n"
                "We detected unusual activity on your account. To prevent suspension, download the attached reset form "
                "and submit your current password within 30 minutes.\n\n"
                "Regards,\nIT Support"
            ),
            "indicators": [
                "Spoofed sender name",
                "Threatens account suspension",
                "Requests current password",
                "Mentions an attachment"
            ],
            "explanation": "This is phishing because legitimate IT teams should not ask for a current password or pressure users with threats."
        },
        {
            "label": "safe",
            "sender": "receipts@rideshare.example",
            "subject": "Your ride receipt",
            "body": (
                "Thanks for riding with us.\n\n"
                "Your trip receipt is available in your account. Open the official app to review your ride details.\n\n"
                "RideShare Team"
            ),
            "indicators": [
                "No urgent threat",
                "No credential request",
                "Recommends using the official app"
            ],
            "explanation": "This is safe because it avoids suspicious links and directs the user to the official app."
        }
    ]

    selected = random.choice(scenario_types)
    return selected


def get_training_scenarios(count=5):
    base_scenarios = load_base_scenarios()
    generated = [generate_ai_style_scenario() for _ in range(count)]

    combined = base_scenarios + generated
    random.shuffle(combined)

    for index, scenario in enumerate(combined, start=1):
        scenario["id"] = index

    return combined[:count]
