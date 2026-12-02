import os
import subprocess
import tempfile

def _execute(command, cwd, timeout=5):
    try:
        p = subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return {"status": "SUCCESS" if p.returncode == 0 else "FAILED",
                "return_code": p.returncode, "stdout": p.stdout[:4000],
                "stderr": p.stderr[:3000]}
    except subprocess.TimeoutExpired:
        return {"status": "TIMEOUT", "return_code": None, "stdout": "",
                "stderr": "Execution exceeded the 5-second time limit."}

def validate_code(code, language):
    """Module 3: compile and run in a temporary working directory."""
    with tempfile.TemporaryDirectory(prefix="validate_") as tmp:
        if language == "python":
            path = os.path.join(tmp, "program.py")
            with open(path, "w", encoding="utf-8") as f: f.write(code)
            result = _execute(["python", "program.py"], tmp)
        elif language == "java":
            path = os.path.join(tmp, "Main.java")
            with open(path, "w", encoding="utf-8") as f: f.write(code)
            comp = _execute(["javac", "Main.java"], tmp)
            if comp["status"] != "SUCCESS":
                return {"compilation": comp, "execution": {"status": "NOT RUN", "stdout": "", "stderr": ""}}
            result = _execute(["java", "Main"], tmp)
            return {"compilation": comp, "execution": result}
        else:
            path = os.path.join(tmp, "program.c")
            with open(path, "w", encoding="utf-8") as f: f.write(code)
            comp = _execute(["gcc", "program.c", "-o", "program"], tmp)
            if comp["status"] != "SUCCESS":
                return {"compilation": comp, "execution": {"status": "NOT RUN", "stdout": "", "stderr": ""}}
            result = _execute([os.path.join(tmp, "program")], tmp)
            return {"compilation": comp, "execution": result}
        return {"compilation": {"status": "NOT APPLICABLE" if language == "python" else "SUCCESS"},
                "execution": result}
