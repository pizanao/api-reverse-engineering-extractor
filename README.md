<div align="center">

# :biohazard: API Reverse-Engineering Data Extractor

**Project for extracting structured datasets from JSON endpoints discovered via browser DevTools. It includes token
handling, sessions, pagination, retries, schema-drift detection, validation, JSON/CSV exports and a safe demo API.**

[![Selenium](https://img.shields.io/badge/Selenium-4.20-0C4B33?style=flat-square&logo=selenium)](https://djangoproject.com)
[![Playwright](https://img.shields.io/badge/E2E-Playwright-45BA4B?style=flat-square&logo=playwright)](https://playwright.dev)


</div>

---

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m app.cli serve-demo --host 127.0.0.1 --port 8000
```

Another terminal:

```bash
python -m app.cli extract --base-url http://127.0.0.1:8000 --output-dir output
```

## Video

```bash
cd playwright && npm install && npx playwright install chromium && npm run demo:video
```

---

<div align="center">

Built with Python + Selenium &nbsp;·&nbsp; by Daniel Pizani &nbsp;·&nbsp; No magic — just code

</div>

