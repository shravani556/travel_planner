import json
import os
import subprocess
from pathlib import Path
 
from flask import Flask, jsonify, render_template, request
 
 
PROJECT_ROOT = Path(__file__).resolve().parent
MAIN_FILE = PROJECT_ROOT / "src" / "travel_planner" / "main.py"
 
app = Flask(__name__)
 
 
def write_main_py(inputs: dict) -> None:
    """Rewrite src/travel_planner/main.py with the submitted parameters."""
    main_code = f"""from travel_planner.crew import TravelPlanner
 
 
def run():
    inputs = {json.dumps(inputs, indent=8)}
 
    TravelPlanner().crew().kickoff(inputs=inputs)
 
 
if __name__ == "__main__":
    run()
"""
    MAIN_FILE.write_text(main_code, encoding="utf-8")
 
 
@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")
 
 
@app.route("/run", methods=["POST"])
def run_crewai():
    data = request.get_json(force=True)
 
    inputs = {
        "origin": data.get("origin", "").strip(),
        "destination": data.get("destination", "").strip(),
        "dates": data.get("dates", "").strip(),
        "num_days": data.get("num_days", "").strip(),
        "travel_style": data.get("travel_style", "").strip(),
        "budget": data.get("budget", "").strip(),
    }
 
    missing = [key for key, value in inputs.items() if not value]
    if missing:
        return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400
 
    if not MAIN_FILE.exists():
        return jsonify({
            "error": f"Cannot find {MAIN_FILE}. Run this Flask app from the travel_planner project root."
        }), 500
 
    write_main_py(inputs)
 
    env = os.environ.copy()
    if not env.get("GEMINI_API_KEY"):
        return jsonify({
            "error": "GEMINI_API_KEY is not set. Run: export GEMINI_API_KEY='your-key', then restart this Flask app."
        }), 500
 
    result = subprocess.run(
        ["crewai", "run"],
        cwd=str(PROJECT_ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env=env,
        timeout=900,
    )
 
    return jsonify({
        "output": result.stdout,
        "returncode": result.returncode,
    })
 
 
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=False)
