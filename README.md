<!-- Animated project header -->
<div align="center">

<a href="https://github.com/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA">
  <img src="https://readme-typing-svg.demolab.com?font=Space+Grotesk&weight=700&size=30&duration=2800&pause=900&color=38BDF8&center=true&vCenter=true&width=850&lines=EXPENSE+TRACKER+%7C+SMARTER+MONEY+MANAGEMENT;Track+expenses.+Understand+patterns.;Plan+budgets.+Build+better+habits." alt="Animated Expense Tracker heading" />
</a>

<p><strong>A Django-based personal finance tracker with expense and income management, forecasting, savings goals, reports, and a REST API.</strong></p>

<p>
  <img src="https://img.shields.io/badge/Python-3.11%20%7C%203.13-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python versions" />
  <img src="https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django" />
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/API-Django%20REST-ff1709?style=for-the-badge&logo=django&logoColor=white" alt="Django REST Framework" />
</p>

<p>
  <a href="https://github.com/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA/stargazers"><img src="https://img.shields.io/github/stars/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA?style=social" alt="GitHub stars" /></a>
  <a href="https://github.com/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA/network/members"><img src="https://img.shields.io/github/forks/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA?style=social" alt="GitHub forks" /></a>
  <a href="https://github.com/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA/issues"><img src="https://img.shields.io/github/issues/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA?style=flat-square" alt="GitHub issues" /></a>
  <img src="https://img.shields.io/badge/Status-Active%20Development-16A34A?style=flat-square" alt="Project status" />
  <img src="https://img.shields.io/badge/Security-Hardened-0F766E?style=flat-square&logo=shieldsdotio&logoColor=white" alt="Security hardened" />
</p>

</div>

---

## ✨ About the project

**EXPENSE_TRACKER_V2_BY_SHA** is a web application designed to make everyday personal finance easier to understand. It brings expense records, income sources, spending limits, savings goals, and financial insights into one place.

The project combines a Django application with data-analysis and machine-learning libraries to explore spending patterns and generate useful financial forecasts.

## 🖼️ Screenshots

> Captured from a local instance running with sample demo data only — no real user information is shown.

<table>
  <tr>
    <td width="50%"><img src="docs/screenshots/login.png" alt="Login screen" /></td>
    <td width="50%"><img src="docs/screenshots/expenses.png" alt="Expense list with search, sorting and pagination" /></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Secure sign-in</b> — session and CSRF cookies hardened</sub></td>
    <td align="center"><sub><b>Expense tracking</b> — search, sort and paginate your records</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/add-expense.png" alt="Add expense with automatic category prediction" /></td>
    <td><img src="docs/screenshots/income.png" alt="Income list" /></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Smart category prediction</b> — TF-IDF + cosine similarity</sub></td>
    <td align="center"><sub><b>Income management</b> — user-scoped sources and entries</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/income-summary.png" alt="Income summary dashboard with monthly chart" /></td>
    <td><img src="docs/screenshots/report.png" alt="Income and expense report with PDF, CSV and XLSX export" /></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Income dashboard</b> — daily, weekly, monthly and yearly totals</sub></td>
    <td align="center"><sub><b>Reports</b> — date-range summaries with PDF / CSV / XLSX export</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/stats.png" alt="Expense summary doughnut chart" /></td>
    <td><img src="docs/screenshots/goals.png" alt="Savings goals with progress bars" /></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Spending insights</b> — category breakdown for the last 6 months</sub></td>
    <td align="center"><sub><b>Savings goals</b> — progress tracking and daily savings targets</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/forecast.png" alt="30-day expense forecast table" /></td>
    <td><img src="docs/screenshots/preferences.png" alt="Currency and daily expense limit preferences" /></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Forecasting</b> — 30-day ARIMA projection rendered privately per user</sub></td>
    <td align="center"><sub><b>Preferences</b> — currency and daily spending limit</sub></td>
  </tr>
</table>

## 🚀 Features

| Area | What it does |
|---|---|
| 🔐 Accounts | Registration with email activation, login throttling, and account management |
| 💸 Expense tracking | Record, edit, search, sort, categorize, and delete personal expenses |
| 💰 Income tracking | Manage income entries and user-specific income sources |
| 📊 Financial insights | Category breakdown charts and monthly income dashboards |
| 🔮 Expense forecasting | 30-day ARIMA forecast with a per-user chart and category totals |
| 🎯 Savings goals | Set savings targets, add contributions, and track progress |
| 📄 Reports | Date-range income/expense reports exported as PDF, CSV, or XLSX |
| 🔌 REST API | Authenticated category prediction and admin-only dataset maintenance |
| 🛡️ Security | Login-protected operations, owner-scoped data access, CSRF protection, input validation, and environment-based secrets |

> **Privacy by design:** expense, income, goal, report, forecast, and profile operations are scoped to the authenticated account. Do not use this project with real financial information until you have independently reviewed and configured the production deployment.

## 🧭 Application structure

```mermaid
flowchart TD
    A[User] --> B[Django Web Application]
    B --> C[Authentication]
    B --> D[Expense Management]
    B --> E[Income Management]
    B --> F[Savings Goals]
    B --> G[Reports]
    B --> H[Forecasting]
    B --> I[REST API]
    C --> J[(SQLite Database)]
    D --> J
    E --> J
    F --> J
    G --> K[PDF / CSV / XLSX Reports]
    H --> L[ARIMA + Matplotlib in memory]
    I --> M[TF-IDF Category Prediction]
    I --> J
```

## 🧰 Technology stack

- **Backend:** Python, Django
- **API:** Django REST Framework
- **Database:** SQLite (configurable through Django settings)
- **Data analysis:** Pandas, NumPy, Matplotlib
- **Machine learning:** scikit-learn (TF-IDF + cosine similarity), statsmodels (ARIMA)
- **Reports and documents:** ReportLab, xhtml2pdf, openpyxl
- **Frontend assets:** HTML templates, CSS/JavaScript, Bootstrap, Chart.js
- **Quality & security:** GitHub Actions, pip-audit, pip check, Django test suite

## 🔐 Security & hardening

The following issues were found in a follow-up audit and fixed:

| Area | Issue fixed |
|---|---|
| Leaked data in git | Removed the tracked `mydatabase` SQLite file (it contained real user emails and password hashes), `.DS_Store` files, and generated forecast images from the index; added them to `.gitignore` |
| Stored XSS | Expense/income search results are now HTML-escaped before rendering and the endpoints send only the four fields the UI needs |
| CSRF | Removed `csrf_exempt` from search and username/email validation endpoints; the frontend now sends `X-CSRFToken` |
| Input validation | Positive finite amount checks, date validation, category/description/source length limits, owner-scoped income sources, goal date/amount validation, validated currency and daily-limit values |
| Report exports | Strict `YYYY-MM-DD` date-range parsing on report, PDF, CSV, and XLSX endpoints (invalid ranges return HTTP 400 instead of 500); export filenames use validated dates only |
| Broken JSON / KeyError 500s | Validation and search endpoints now return clean 400 responses |
| Auth | Failed-login throttling (5 attempts / 15 minutes per IP + username), case-insensitive duplicate username/email checks, improved registration error handling without leaking internals |
| Privacy leak | Forecast charts are rendered in memory as base64 instead of overwriting a shared `static/img/forecast_plot.png` that any visitor could download |
| Startup fragility | Category prediction is lazy-loaded with an NLTK fallback; importing views no longer trains a model, reads `dataset.csv`, or requires NLTK downloads |
| Local/production config | `DEBUG`, secure-cookie flags, SSL redirect, HSTS, and trusted origins are environment-driven; `STATIC_ROOT` and an absolute database path were added |
| Broken frontend | Fixed missing static files (`/docs/...`, wrong `sb-admin-2.min.css` tag), duplicate/overwritten jQuery, login-page JS errors, uninitialised stats chart, and a broken "predicted category" element |
| Logic bugs | Fixed summary date filtering (month no longer includes previous years), monthly income overwriting instead of summing, `Meta.ordering` typos, goal progress division by zero / >100% widths, and Celery task import-time side effects |

> **Action still required by the maintainer:** because `mydatabase` was committed previously, its contents remain in git history. Purge it from all branches/tags (for example with `git filter-repo --path mydatabase --invert-paths`) and force-push, then rotate any credentials that were ever committed. The GitHub token shared in chat should also be revoked and replaced.

## ⚙️ Run locally

### 1. Clone the repository

```bash
git clone https://github.com/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA.git
cd EXPENSE_TRACKER_V2_BY_SHA
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

> Python **3.11 or 3.13** is required (Pillow 13 needs Python 3.11+). Python 3.15 is not supported by the pinned scientific packages yet.

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Optional — install the NLTK corpora for higher-quality tokenisation. Without them the app falls back to a built-in tokenizer/stop-word list and still works:

```bash
python nltk_downloader.py
```

### 4. Configure environment variables

The settings read environment variables directly; a `.env` file is **not** loaded automatically.

**PowerShell (local development over HTTP):**

```powershell
$env:DJANGO_SECRET_KEY = "replace-with-a-new-long-random-secret"
$env:DJANGO_DEBUG = "True"
$env:DJANGO_ALLOWED_HOSTS = "localhost,127.0.0.1"
$env:EMAIL_HOST_USER = "your-email@example.com"
$env:EMAIL_HOST_PASSWORD = "your-new-app-password"
```

**macOS / Linux:**

```bash
export DJANGO_SECRET_KEY="replace-with-a-new-long-random-secret"
export DJANGO_DEBUG=True
export DJANGO_ALLOWED_HOSTS="localhost,127.0.0.1"
export EMAIL_HOST_USER="your-email@example.com"
export EMAIL_HOST_PASSWORD="your-new-app-password"
```

Generate a fresh Django secret locally:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

- `DJANGO_DEBUG=True` is required for plain-HTTP local development so the browser accepts the session/CSRF cookies. With `DJANGO_DEBUG=False` (the default) cookies are HTTPS-only.
- Registration sends an activation email through Gmail SMTP. For local testing without email, either configure an app password or temporarily use the console email backend.
- Never commit real credentials, app passwords, tokens, or production secrets.

### 5. Prepare the database

The SQLite database file (`mydatabase`) is **not** tracked anymore; it is created on first migration.

```bash
python manage.py migrate
```

### 6. Create an administrator (optional)

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

## 🔐 Production configuration

Before deploying, configure at least:

- `DJANGO_SECRET_KEY` — a newly generated, private Django secret (the app refuses to start without it).
- `DJANGO_ALLOWED_HOSTS` — comma-separated production hostnames.
- `DJANGO_DEBUG` — leave unset/`False`.
- `SESSION_COOKIE_SECURE` / `CSRF_COOKIE_SECURE` — default to `True` when `DEBUG` is off; keep them on and serve over HTTPS.
- `SECURE_SSL_REDIRECT` — set `True` behind HTTPS (the proxy should send `X-Forwarded-Proto`).
- `CSRF_TRUSTED_ORIGINS` — comma-separated origins such as `https://your-domain.example`.
- `SECURE_HSTS_SECONDS`, `SECURE_HSTS_INCLUDE_SUBDOMAINS`, and `SECURE_HSTS_PRELOAD` — only after HTTPS is correctly configured and verified.
- `EMAIL_HOST_USER` and `EMAIL_HOST_PASSWORD` — only if email delivery is enabled.

Also run `python manage.py collectstatic` and serve `staticfiles/` from your web server or a static host, configure a production-grade database, HTTPS, backups, logging, and platform-specific environment variables. Review Django's deployment checklist before exposing the application publicly.

## 🧪 Quality checks

The repository's dependency/security workflow checks Python 3.11 and 3.13, runs dependency validation and vulnerability auditing, and performs Django checks and automated tests.

```bash
python manage.py check
python manage.py test
pip check
pip-audit -r requirements.txt
```

The test suite covers owner-scoped access, POST-only deletes, CSRF enforcement, registration/login throttling, input validation, export date-range handling, summary calculations, goal validation, and API permissions.

## 🗺️ Project modules

```text
EXPENSE_TRACKER_V2_BY_SHA/
├── api/                 # REST API, category prediction, shared lazy ML helpers (api/ml.py)
├── authentication/      # Registration, login throttling and activation
├── docs/screenshots/    # README screenshots (demo data)
├── expenses/            # Expense records and limits
├── expense_forecast/    # ARIMA expense forecasting
├── goals/               # Savings goals
├── report_generation/   # Scheduled report email tasks (optional Celery)
├── userincome/          # Income and income sources
├── userpreferences/     # User preferences
├── userprofile/         # Profile and source management
├── expensetracker/      # Django project configuration
├── templates/           # HTML templates
├── static/              # Static assets
├── requirements.txt
└── manage.py
```

## 🛣️ Roadmap

- [x] Core expense and income management
- [x] Savings goals and reporting modules
- [x] REST API and forecasting components
- [x] Application authorization and security hardening
- [x] Dependency/security workflow
- [x] Animated README with embedded application screenshots
- [x] Expanded automated test coverage
- [ ] Complete Git-history purge of the old tracked database and verify all affected refs
- [ ] Production database (PostgreSQL), static-file hosting, and deployment hardening
- [ ] Add a live demo link

## 🤝 Contributing

Suggestions, bug reports, and improvements are welcome. Please open an issue before making major changes, and avoid including personal financial data or secrets in issues, screenshots, commits, or pull requests.

## 👨‍💻 Maintainer

**Sharat S Unnithan**

- GitHub: [@SHARAT-S-UNNITHAN](https://github.com/SHARAT-S-UNNITHAN)
- Portfolio: [sharat-s-unnithan.github.io/sharat-portfolio](https://sharat-s-unnithan.github.io/sharat-portfolio)

---

<div align="center">

<sub>Built with Python and Django · Focused on clearer, more thoughtful money management.</sub>

<br />

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F172A,50:0369A1,100:38BDF8&height=110&section=footer" width="100%" alt="Decorative animated-style footer" />

</div>
