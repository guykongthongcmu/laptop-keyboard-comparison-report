# Laptop Keyboard Comparison Data Analysis
Virawit Kongthong 672115045
Nattaphat Chakuruang 672115016
Thinappop Srisomboon 672115019

---

## Purpose
Analyzing WPM and accuracy across different devices and processors for **953327 Sec.701 Software Metrics**.

---

## Setup
**1. Create and activate a virtual environment (recommended, see Troubleshooting #2 for why)**
``` bash
python3 -m venv venv
source venv/bin/activate
```
**2. Download dependencies**
``` bash
pip install -r requirements.txt
 ```
**3. Place your `data.csv` in data/ folder**
**4. `Run python analysis_script.py`**

## Troubleshooting
**1. failed to build 'pandas' when getting requirements to build wheel**
This happens when there is a mismatch with the build issue of the setuptools
- quick fix: ``` pip install --upgrade pip setuptools wheel ```
- then try ``` pip install -r requirements.txt ``` again
- if that doesn't work then try ``` pip install --only-binary :all: pandas matplotlib seaborn scipy ```

**2. `pip install` says "Requirement already satisfied" but `python3 script.py` still raises `ModuleNotFoundError: No module named 'pandas'`**
This means `pip` and `python3` are pointing at two different Python installations on your machine (e.g. Homebrew's Python vs. python.org's Python framework build). Packages get installed into one interpreter's site-packages, but the script runs with the other interpreter, which never sees them.
- Check for a mismatch:
  ``` bash
  which python3
  which pip
  python3 -c "import sys; print(sys.executable)"
  pip -V
  ```
  If `python3`'s executable path and the interpreter path shown by `pip -V` don't match, that's the problem.
- Fix: use a virtual environment scoped to this project so `python` and `pip` always agree:
  ``` bash
  python3 -m venv venv
  source venv/bin/activate
  pip install --upgrade pip
  pip install -r requirements.txt
  python comparison_and_visualization.py
  ```
- Alternative fix (no venv): always invoke pip through the same interpreter you use to run the script, e.g. `python3 -m pip install -r requirements.txt` instead of bare `pip install ...`.
- Note: if you're on a Homebrew-managed Python, a bare `pip install <pkg>` may also fail with an "externally-managed-environment" error (PEP 668). Using a venv (above) avoids this entirely — don't use `--break-system-packages` unless you know what you're doing.

## AI Usage
1. Model: Claude Sonnet 5 Medium Effort
Prompt: 'my program is having trouble with the pandas installation could you have a look and help me troubleshoot this problem?'
Response: 'Root cause: pip and python3 were pointing at two different Python installs (Homebrew's 3.14 vs. python.org framework's 3.12). Pandas installed fine into the 3.12 site-packages, but your script ran under 3.14, which had nothing installed.

Fix applied:
1. Created a project-local virtual environment (venv/) using the framework Python 3.12
2. Installed pandas, numpy, matplotlib, seaborn, scipy into it
3. Found and fixed an unrelated bug in comparison_and_visualization.py — it referenced a Speed column that doesn't exist in your CSV; the actual column is WPM
4. Script now runs cleanly, printing average WPM per device

To run it going forward:
cd "laptop-keyboard-comparison-report"
source venv/bin/activate
python comparison_and_visualization.py

README updated with a new troubleshooting entry (#2) explaining the multiple-Python-installs issue, how to detect it, and the venv fix — plus updated the Setup section to create/activate the venv as step 1, so future group members (or future you) don't hit this.'


