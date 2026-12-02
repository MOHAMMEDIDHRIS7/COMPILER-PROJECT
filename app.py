from flask import Flask, render_template, request, jsonify
from modules.error_detection import detect_errors
from modules.error_correction import suggest_correction

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024  # 1 MB input limit
ALLOWED = {"python", "java", "c"}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    code = data.get("code", "")
    language = (data.get("language") or "").lower()
    if not code.strip():
        return jsonify({"ok": False, "message": "Please enter source code."}), 400
    if language not in ALLOWED:
        return jsonify({"ok": False, "message": "Choose Python, Java or C."}), 400
    result = detect_errors(code, language)
    return jsonify({"ok": True, **result})

@app.route("/correct", methods=["POST"])
def correct():
    data = request.get_json(silent=True) or {}
    code = data.get("code", "")
    language = (data.get("language") or "").lower()
    errors = data.get("errors", [])
    if not code.strip() or language not in ALLOWED:
        return jsonify({"ok": False, "message": "Provide code and select a supported language."}), 400
    corrected, explanation = suggest_correction(code, language, errors)
    return jsonify({"ok": True, "corrected_code": corrected, "explanation": explanation})

@app.route("/validate", methods=["POST"])
def validate():
    data = request.get_json(silent=True) or {}
    code = data.get("code", "")
    language = (data.get("language") or "").lower()
    if not code.strip() or language not in ALLOWED:
        return jsonify({"ok": False, "message": "Provide code and select a supported language."}), 400
    return jsonify({"ok": True, "compilation": {"status": "DISABLED ON PUBLIC DEMO"}, "execution": {"status": "NOT RUN", "stdout": "Public demo safety mode: code execution is disabled. Download and run the local version to compile and execute programs.", "stderr": ""}})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
