"""Flask application for mimo-paper-researcher."""
import os
import asyncio
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv
from src.core.engine import PaperResearcherEngine

load_dotenv()

app = Flask(__name__, template_folder="templates")
engine = PaperResearcherEngine()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/research", methods=["POST"])
def research():
    data = request.json
    topic = data.get("topic", "")
    task = data.get("task", "literature_review")
    if not topic:
        return jsonify({"error": "No topic provided"}), 400
    loop = asyncio.new_event_loop()
    result = loop.run_until_complete(engine.process(topic, task))
    loop.close()
    return jsonify(result)


@app.route("/api/cite", methods=["POST"])
def cite():
    data = request.json
    paper = data.get("paper", "")
    style = data.get("style", "APA")
    if not paper:
        return jsonify({"error": "No paper info"}), 400
    loop = asyncio.new_event_loop()
    result = loop.run_until_complete(engine.format_citation(paper, style))
    loop.close()
    return jsonify(result)


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5001))
    app.run(host="0.0.0.0", port=port, debug=True)
