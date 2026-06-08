import math
import re

from flask import Flask, render_template, request


app = Flask(__name__)


def summarize_text(text, summary_ratio=0.2):
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    if not text.strip():
        return ""

    if len(lines) >= 20:
        line_count = max(5, math.ceil(len(lines) * summary_ratio))
        return "\n".join(lines[:line_count])

    sentences = [
        sentence.strip()
        for sentence in re.split(r"(?<=[.!?])\s+", text)
        if sentence.strip()
    ]

    sentence_count = max(3, math.ceil(len(sentences) * summary_ratio))
    return " ".join(sentences[:sentence_count])


@app.route("/", methods=["GET", "POST"])
def index():
    summary = ""
    original_text = ""

    if request.method == "POST":
        original_text = request.form.get("text", "").strip()
        summary = summarize_text(original_text)

    return render_template(
        "index.html",
        summary=summary,
        original_text=original_text,
    )


if __name__ == "__main__":
    print("Starting UI Summarizer at http://127.0.0.1:5000")
    app.run(debug=True)
