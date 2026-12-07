# Loan-File Pre-Flight Checker — Confer Solutions

Built for Amit Sahu's application — IIT Madras, Computer Science, Bengaluru, India. Available full-time now, remote from India.

## The problem
Confer LOS is an AI-native loan origination system: nine specialized AI agents across five stages, application to funded. A typical loan file has 30-50 documents; the Fannie Mae 1084 income worksheets take 20-45 minutes by hand vs under 5 seconds deterministic. Confer's rule: 'No LLM in the math path.' The failure this closes: the Underwriting Agent runs on a file with missing, illegible or inconsistent documents, so the deterministic calculators receive bad inputs and compliance evidence fails under examiner scrutiny.

## What this does
See `main.py` — runnable with the Python standard library only, no API keys needed.
A deterministic mock stands in where a real LLM API would plug in (marked `LLM_SEAM` in the code); swap that function for an OpenAI/Gemini/Claude call and nothing else changes.

## Run it
```bash
python3 main.py        # demo on the sample data in data/
python3 eval.py        # runs the checks and prints a pass/fail report
```

## Push it to GitHub
```bash
cd confer-loan-preflight-checker
git init
git add .
git commit -m "Initial commit: Loan-File Pre-Flight Checker — Confer Solutions"
git branch -M main
git remote add origin https://github.com/zach-1o/confer-loan-preflight-checker.git
git push -u origin main
```
Repo name: `confer-loan-preflight-checker` — create it on github.com/zach-1o first (empty repo, no README).
