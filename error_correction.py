import re

def suggest_correction(code, language, errors=None):
    """Module 2: conservative rule-based fixes; always review before using."""
    if language not in {"java", "c"}:
        return code, "Automatic rule-based correction is currently available for common Java/C semicolon mistakes. Review Python errors manually."
    lines = code.splitlines()
    changed = []
    skip_prefixes = ("//", "/*", "*", "#include", "#define", "package ", "import ")
    for i, original in enumerate(lines):
        s = original.rstrip()
        t = s.strip()
        if not t or t.startswith(skip_prefixes):
            changed.append(original)
            continue
        if t.endswith((";", "{", "}", ":", ",")) or t.startswith(("//", "/*", "*")):
            changed.append(original)
            continue
        if re.match(r"^(if|else|for|while|switch|catch|try|do|class|public\s+class|private\s+class)\b", t):
            changed.append(original)
            continue
        if " for (" in " " + t or t.startswith("for("):
            changed.append(original)
            continue
        # Likely declarations, assignments, returns, increments, and print calls.
        likely_statement = (
            "=" in t or t.startswith(("return ", "throw ", "break", "continue")) or
            "System.out." in t or "printf(" in t or "scanf(" in t or
            re.match(r"^(int|float|double|char|long|short|String|boolean|bool|void)\s+", t)
        )
        if likely_statement:
            lines[i] = s + ";"
            changed.append(lines[i])
        else:
            changed.append(original)
    corrected = "\n".join(lines)
    if corrected != code:
        return corrected, "Added semicolons to lines that look like incomplete Java/C statements. Recompile and review the highlighted changes."
    return code, "No safe automatic correction rule matched. The error may require a manual or AI-assisted fix."

