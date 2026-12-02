# Intelligent Source Code Debugger — Public Demo

This hosted demo supports Python syntax parsing and conservative heuristic checks for Java/C. It offers limited rule-based correction. Program execution and external compiler invocation are disabled in this public version for safety.

For full compile/run validation, use the original local project only with code you trust. Never expose arbitrary code execution to public visitors without a properly isolated sandbox (container/VM, non-root user, no network, strict filesystem and resource limits).

Deploy on Render with `pip install -r requirements.txt` and `gunicorn app:app`.
