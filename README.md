# Selenium PyTest Framework

Automated testing framework using **Python + Selenium + PyTest** with HTML and Allure reporting, and **GitLab CI** integration to run tests headless and publish reports as artifacts (optionally publish to GitLab Pages).

---

## Table of contents

1. Overview
2. Features
3. Prerequisites
4. Project structure
5. Local setup & execution
6. Generating reports locally (pytest-html & Allure)
7. GitLab CI Integration (what it does)
8. `.gitlab-ci.yml` (full example)
9. GitLab CI — Configure project variables
10. Viewing CI artifacts & Allure report
---

## 1. Overview

This repo demonstrates a small, production-oriented automation framework for UI testing (login flow example). It includes:

* Page Object Model (POM) design (`pages/`)
* Tests using `pytest` (positive/negative cases)
* HTML reports via `pytest-html`
* Allure results via `allure-pytest` (Allure report generation inside CI)
* GitLab CI pipeline to run tests headless on runners, generate reports, and upload artifacts

Use this project to: prove automation skills, integrate tests into CI pipelines, and generate shareable test artifacts.

---

## 2. Features

* Reusable `BasePage` + `LoginPage` POM
* PyTest fixtures for WebDriver (with `webdriver-manager`)
* Screenshot on failure (attached to Allure results)
* `pytest.ini` for generating HTML report automatically
* GitLab CI job that installs Chrome, runs tests headless, generates Allure + HTML, and publishes artifacts

---

## 3. Prerequisites (local)

* Python 3.8+
* Git
* Chrome installed (for local non-headless debugging)
* Optional: Allure CLI (only if you want to generate & view local Allure reports)

---

## 4. Project structure

```
selenium_pytest_framework/
├── pages/
│   ├── base_page.py
│   └── login_page.py
├── tests/
│   └── test_login.py
├── utils/
│   └── config.py
├── conftest.py
├── requirements.txt
├── pytest.ini
├── .env
├── .gitlab-ci.yml
└── README.md
```

---

## 5. Local setup & execution

1. Clone the repo

```bash
git clone <repo_url>
cd selenium_pytest_framework
```

2. Create & activate venv

* Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

* macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Create a `.env` file (example):

```ini
BASE_URL=http://the-internet.herokuapp.com
VALID_USERNAME=tomsmith
VALID_PASSWORD=SuperSecretPassword!
HEADLESS=true
```

5. Run tests locally

```bash
pytest -q
# or
python -m pytest -q
```

6. Open HTML report (after run)

* File: `reports/report.html` → open in browser

Notes: If `HEADLESS` is `true` tests run without browser UI. Set `HEADLESS=false` during debugging.

---

## 6. Generating reports locally

### pytest-html

If `pytest.ini` contains `--html=reports/report.html`, running `pytest` will create an HTML report at `reports/report.html`. Open it in a browser.

### Allure (optional local)

* Install Allure CLI locally (Scoop / Chocolatey / manual unzip)
* Create results with:

```bash
pytest --alluredir=reports/allure-results
```

* Generate a report locally:

```bash
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

If you don't want to install Allure locally you can still generate Allure results in CI and download the generated report as artifacts.

---

## 7. GitLab CI Integration — What it does (high-level)

When you push code to GitLab, the pipeline will:

1. Launch a job using a Python Docker image
2. Install Google Chrome and required system packages
3. Install Python package dependencies (requirements.txt + allure-pytest)
4. Run `pytest` to execute UI tests (headless mode)
5. Produce two kinds of report artifacts:

   * `reports/report.html` (pytest-html)
   * `reports/allure-report` (Allure-generated HTML)
6. Upload those artifact folders so you can download or browse them from the GitLab UI

This lets teammates and reviewers download or inspect test evidence from CI without running tests locally.

---

## 8. `.gitlab-ci.yml` (full example)

Copy this file to the project root as `.gitlab-ci.yml`.

```yaml
stages:
  - test

selenium_tests:
  stage: test
  image: python:3.11
  before_script:
    # install system packages needed to run Chrome
    - apt-get update && apt-get install -y wget unzip curl gnupg2 ca-certificates --no-install-recommends
    # add Google's signing key & repo, then install Chrome
    - wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | apt-key add -
    - echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" > /etc/apt/sources.list.d/google-chrome.list
    - apt-get update && apt-get install -y google-chrome-stable --no-install-recommends
    # Download & unpack Allure CLI (used to generate HTML report from results)
    - curl -Ls -o /tmp/allure.zip https://github.com/allure-framework/allure2/releases/download/2.25.0/allure-2.25.0.zip
    - unzip -q /tmp/allure.zip -d /opt/
    - ln -s /opt/allure-2.25.0/bin/allure /usr/bin/allure
    # install python dependencies
    - pip install --upgrade pip
    - pip install -r requirements.txt
    - pip install allure-pytest webdriver-manager
  script:
    # run tests and save allure results + pytest html report
    - pytest --alluredir=reports/allure-results --html=reports/report.html --self-contained-html
    # generate allure HTML report in CI
    - allure generate reports/allure-results -o reports/allure-report --clean
  artifacts:
    when: always
    paths:
      - reports/allure-results
      - reports/allure-report
      - reports/report.html
    expire_in: 1 week
```

**Notes:**

* `--self-contained-html` produces a single-file HTML report for `pytest-html`.
* `allure generate` uses the Allure CLI we unpacked earlier in the `before_script`.
* Artifacts are attached even if the job fails so you can inspect the evidence.

---

## 9. GitLab CI — Configure project variables

Go to **Project > Settings > CI / CD > Variables**. Add:

* `BASE_URL` (value if you want to override default test URL)
* `VALID_USERNAME` (masked variable)
* `VALID_PASSWORD` (masked variable)
* `HEADLESS` = `true` (or `false` for debugging)

**Security tips:** mark `VALID_PASSWORD` and `VALID_USERNAME` as **Masked** and **Protected** if necessary. Avoid hardcoding secrets in repo.

---

## 10. Viewing CI artifacts & Allure report

After pipeline finishes:

1. Go to **CI / Pipelines** → click the pipeline run → click the job `selenium_tests`.
2. Under the job page, open **Job artifacts** section.
3. You can either **Download** the artifacts ZIP or click **Browse** (if available) to navigate to `reports/allure-report/index.html` and open it in your browser.

If you download the artifact zip locally:

```bash
unzip artifact.zip -d tmp_artifacts
# open the Allure report
xdg-open tmp_artifacts/reports/allure-report/index.html
# on Windows: start tmp_artifacts\reports\allure-report\index.html
```

---
