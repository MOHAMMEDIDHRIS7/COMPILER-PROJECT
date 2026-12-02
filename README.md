# Intelligent Source Code Debugging and Error Correction System

A local academic prototype implementing the three project modules:
1. Source Code Error Detection and Analysis
2. Intelligent Error Explanation and Correction
3. Code Validation, Testing and Debugging Report

## Requirements
- Python 3.10 or newer
- Flask (`pip install -r requirements.txt`)
- For Java support: JDK installed and `java`/`javac` available on PATH
- For C support: GCC installed and available on PATH

## Run on Windows
1. Extract `Intelligent_Debugger.zip`.
2. Open the extracted `Intelligent_Debugger` folder in VS Code.
3. Open Terminal > New Terminal.
4. Run:
   ```bash
   py -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   py app.py
   ```
5. Open `http://127.0.0.1:5000` in your browser.
6. Select a language, click **Load sample**, then **Detect errors**, **Suggest correction**, and **Validate code**.

## Notes and limitations
- The correction engine is deliberately conservative and currently fixes a common class of missing-semicolon mistakes in Java/C. It is not a full AI repair engine.
- Python syntax diagnostics use Python's AST parser. Java/C diagnostics use `javac`/`gcc`.
- Runtime validation executes user code. This prototype is for local use with trusted code only. Do not deploy it publicly or run untrusted programs on a machine containing sensitive files. For a production system, use a locked-down container/VM with no network, non-root privileges, strict CPU/memory/process limits, and filesystem isolation.
- Logical errors cannot generally be proven by syntax checking. Add test cases and expected outputs for meaningful logical validation.
