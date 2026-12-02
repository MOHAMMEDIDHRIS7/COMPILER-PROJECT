import ast
import re

def detect_errors(code, language):
    """Module 1: syntax/compile diagnostics and optional runtime diagnostics."""
    if language == "python":
        try:
            ast.parse(code)
            return {"has_errors": False, "errors": [], "summary": "Python syntax check passed."}
        except SyntaxError as exc:
            item = {"type": "Syntax Error", "line": exc.lineno or 1,
                    "message": exc.msg, "detail": exc.text.strip() if exc.text else ""}
            return {"has_errors": True, "errors": [item], "summary": "Python syntax error detected."}

    # Public-demo static checks only: no compiler or subprocess is invoked.
    errors = []
    for number, line in enumerate(code.splitlines(), start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith(("//", "/*", "*", "#")):
            continue
        if language == "c" and re.match(r"^(int|float|double|char|return)\b", stripped) and not stripped.endswith((";", "{", "}")):
            errors.append({"type": "Possible Missing Semicolon", "line": number,
                           "message": "This statement may need a semicolon."})
        if language == "java" and re.match(r"^(int|float|double|char|String|boolean|return)\b", stripped) and not stripped.endswith((";", "{", "}")):
            errors.append({"type": "Possible Missing Semicolon", "line": number,
                           "message": "This statement may need a semicolon."})
    return {"has_errors": bool(errors), "errors": errors,
            "summary": "Static check completed. This public demo uses heuristic checks, not a compiler."}
