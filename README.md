<!-- Animated project header -->
<div align="center">

<a href="https://github.com/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA">
  <img src="https://readme-typing-svg.demolab.com?font=Space+Grotesk&weight=700&size=30&duration=2800&pause=900&color=38BDF8&center=true&vCenter=true&width=850&lines=EXPENSE+TRACKER+%7C+SMARTER+MONEY+MANAGEMENT;Track+expenses.+Understand+patterns.;Plan+budgets.+Build+better+habits." alt="Animated Expense Tracker heading" />
</a>

<p><strong>A Django personal-finance tracker with expense and income management, 30-day expense forecasting, savings goals, PDF/CSV/XLSX reports, and an ML-powered REST API.</strong></p>

<p>
  <img src="https://img.shields.io/badge/Python-3.11%20%7C%203.13-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python versions" />
  <img src="https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django" />
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/API-Django%20REST-ff1709?style=for-the-badge&logo=django&logoColor=white" alt="Django REST Framework" />
  <img src="https://img.shields.io/badge/Forecasting-ARIMA-8B5CF6?style=for-the-badge&logo=python&logoColor=white" alt="ARIMA forecasting" />
</p>

<p>
  <a href="https://github.com/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA/stargazers"><img src="https://img.shields.io/github/stars/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA?style=social" alt="GitHub stars" /></a>
  <a href="https://github.com/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA/network/members"><img src="https://img.shields.io/github/forks/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA?style=social" alt="GitHub forks" /></a>
  <a href="https://github.com/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA/issues"><img src="https://img.shields.io/github/issues/SHARAT-S-UNNITHAN/EXPENSE_TRACKER_V2_BY_SHA?style=flat-square" alt="GitHub issues" /></a>
  <img src="https://img.shields.io/badge/Status-Active%20Development-16A34A?style=flat-square" alt="Project status" />
  <img src="https://img.shields.io/badge/Security-Hardened-0F766E?style=flat-square&logo=shield&logoColor=white" alt="Security hardened" />
  <img src="https://img.shields.io/badge/Tests-51%20passing-22C55E?style=flat-square&logo=githubactions&logoColor=white" alt="Automated tests" />
</p>

</div>

---

## 📖 Table of contents

- [About the project](#-about-the-project)
- [Screenshots](#️-screenshots)
- [Features](#-features)
- [Route map](#-route-map)
- [Technology stack](#-technology-stack)
- [Application architecture](#-application-architecture)
- [Security & hardening](#-security--hardening)
- [Run locally](#️-run-locally)
- [Environment variables](#-environment-variables)
- [Production checklist](#-production-checklist)
- [Quality checks & tests](#-quality-checks--tests)
- [Project structure](#-project-structure)
- [Credits](#-credits)

## ✨ About the project

**EXPENSE_TRACKER_V2_BY_SHA** is a full-stack personal-finance web application built with Django. It brings expense records, income sources, spending limits, savings goals, reports, and financial insights into one place.

The project combines a server-rendered Django application (Bootstrap, jQuery, Chart.js, and the SB Admin 2 layout) with data-analysis and machine-learning libraries to explore spending patterns, predict expense categories, and generate a 30-day spending forecast.

Every expense, income entry, goal, report, forecast, profile, and preference is scoped to the signed-in account. The repository also includes a REST API, optional Celery/Redis report-email tasks, a two-version Python CI matrix, and dependency-security auditing.

## 🖼️ Screenshots

> Captured from a local instance running with generated demo data only — no real user information is shown.

<table>
  <tr>
    <td width="50%"><img src="docs/screenshots/login.png" alt="Login screen" /></td>
    <td width="50%"><img src="docs/screenshots/register.png" alt="Registration screen with live validation" /></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Secure sign-in</b> — session and CSRF cookies hardened</sub></td>
    <td align="center"><sub><b>Registration</b> — live username/email checks and password validation</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/expenses.png" alt="Expense list with search, sorting and pagination" /></td>
    <td><img src="docs/screenshots/add-expense.png" alt="Add expense with automatic category prediction" /></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Expense tracking</b> — search, sort and paginate your records</sub></td>
    <td align="center"><sub><b>Smart category prediction</b> — TF-IDF + cosine similarity while you type</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/income.png" alt="Income list" /></td>
    <td><img src="docs/screenshots/income-summary.png" alt="Income summary dashboard with monthly chart" /></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Income management</b> — user-scoped sources and entries</sub></td>
    <td align="center"><sub><b>Income dashboard</b> — daily, weekly, monthly and yearly totals</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/report.png" alt="Income and expense report with PDF, CSV and XLSX export" /></td>
    <td><img src="docs/screenshots/stats.png" alt="Expense summary doughnut chart" /></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Reports</b> — date-range summaries with PDF / CSV / XLSX export</sub></td>
    <td align="center"><sub><b>Spending insights</b> — category breakdown for the last 6 months</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/goals.png" alt="Savings goals with progress bars" /></td>
    <td><img src="docs/screenshots/forecast.png" alt="30-day expense forecast table" /></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Savings goals</b> — progress tracking and daily savings targets</sub></td>
    <td align="center"><sub><b>Forecasting</b> — 30-day ARIMA projection rendered privately per user</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/preferences.png" alt="Currency and daily expense limit preferences" /></td>
    <td align="center" valign="middle"><sub><b>Preferences</b> — currency selection and daily spending limit, saved per account</sub></td>
  </tr>
</table>

## 🚀 Features

### 🔐 Accounts, authentication & profiles

- User registration with server-side validation for username, email, and password strength.
- Live username and email availability checks through CSRF-protected JSON endpoints.
- Email activation links generated with Django's token generator; activation is single-use because the token hash includes the account's active state.
- Login throttling: 5 failed attempts per IP + username triggers a 15-minute lockout.
- Registration email throttling: 10 activation emails per IP per hour to prevent inbox flooding and mail-quota abuse.
- POST-only logout and POST-only destructive actions.
- Profile page for updating account details and managing user-specific income sources (add/delete).

### 💸 Expense management

- Add, edit, and delete expenses with positive finite amount validation, date validation (no future dates), description length limits, and category validation.
- Automatic category suggestion while typing a description using the ML prediction endpoint.
- Search expenses by amount, date, description, or category (authenticated, owner-scoped JSON endpoint).
- Sort by date or amount (ascending/descending) and paginate the list (5 records per page).
- Optional daily expense limit: exceeding it shows a warning and sends a notification email without blocking the save if mail delivery fails.
- Six-month category summary endpoint plus an interactive doughnut chart on the Expense Summary page.

### 💰 Income management

- Manage multiple income sources per account (for example Salary, Freelance, Investments).
- Add, edit, and delete income records; only the owner's sources can be selected.
- Search income by amount, date, description, or source; sort and paginate the list.
- Income dashboard with daily, weekly, monthly, and yearly totals and a Chart.js monthly earnings overview.
- Date-range Income–Expense report showing incomes, expenses, totals, and net savings.
- Download the report as **PDF** (xhtml2pdf), **CSV**, or **Excel (XLSX)** (openpyxl), with strict `YYYY-MM-DD` date-range validation.
- Spreadsheet exports neutralise formula-like cells to prevent CSV/Excel formula injection.

### 🎯 Savings goals

- Create savings goals with a name, start date, end date, and positive target amount.
- Server-side validation ensures the end date is after the start date.
- Track current savings, progress percentage (safe 0–100% width), remaining amount, and required daily savings.
- Add contributions with `select_for_update`-safe logic; reaching the target sends a congratulatory email and removes the completed goal.
- Delete goals with POST-only requests.

### 🔮 Expense forecasting

- 30-day expense projection using **ARIMA(5, 1, 0)** from statsmodels.
- Multiple expenses on the same day are aggregated; days without spending up to today are filled with zeros so the model receives an evenly spaced daily series.
- Uses up to the 60 most recent days with expenses and requires at least 10 distinct spending days to avoid unreliable forecasts.
- Forecast table, total predicted spend, per-category historical totals, and a Matplotlib chart.
- The chart is rendered in memory and embedded as base64 per request — no shared forecast image is written to `static/`.

### 🤖 Machine learning & REST API

- Category prediction from free-text descriptions using **TF-IDF + cosine similarity** trained on `dataset.csv`.
- Lazy model loading and mtime-based caching; importing the project never trains a model or downloads data.
- Optional NLTK tokenisation/stop-words with a built-in tokenizer and stop-word fallback when corpora are missing.
- Admin-only dataset append endpoint with atomic CSV replacement.
- Token/session authentication through Django REST Framework; prediction requires an authenticated user.

### ⚙️ Preferences & administration

- Per-user preferred currency loaded from `currencies.json` and validated against the supported list.
- Per-user daily expense limit setting.
- Django admin at `/admin/` for users, expenses, income, goals, and dataset maintenance.
- Optional Celery task (`report_generation.tasks.generate_report_and_send_email`) that emails weekly reports on Sundays and monthly reports on the 1st of the month, with temporary XLSX files cleaned up afterwards.

## 🗺️ Route map

| Area | Method & path | Purpose |
|---|---|---|
| Expenses | `GET /` | Expense list with search, sort, and pagination |
| Expenses | `GET/POST /add-expense` | Add an expense with category suggestion |
| Expenses | `GET/POST /edit-expense/<id>` | Edit an owned expense |
| Expenses | `POST /expense-delete/<id>` | Delete an owned expense |
| Expenses | `POST /search-expenses` | Owner-scoped JSON search |
| Expenses | `GET /expense_category_summary` | Six-month category totals |
| Expenses | `GET /stats` | Expense summary chart page |
| Preferences | `POST /set-daily-expense-limit/` | Update daily expense limit |
| Income | `GET /income/` | Income list with search, sort, and pagination |
| Income | `GET/POST /income/add-income` | Add income |
| Income | `GET/POST /income/edit-income/<id>` | Edit owned income |
| Income | `POST /income/income-delete/<id>` | Delete owned income |
| Income | `POST /income/search-income` | Owner-scoped JSON search |
| Income | `GET /income/income-summary/` | Income dashboard |
| Income | `GET /income/get_monthly_data/` | Chart data for monthly income |
| Income | `GET/POST /income/report/` and `/income/generate-report/` | Income–expense report form and result |
| Income | `GET /income/export_pdf/`, `export_csv/`, `export_xlsx/` | Report exports (`start_date`, `end_date`) |
| Forecast | `GET /forecast/` | 30-day ARIMA expense forecast |
| Goals | `GET /goals/list_goals/` | List goals and progress |
| Goals | `GET/POST /goals/add_goal/` | Create a goal |
| Goals | `POST /goals/add_amount/<goal_id>/` | Add savings to a goal |
| Goals | `POST /goals/delete_goal/<goal_id>/` | Delete a goal |
| Preferences | `GET/POST /preferences/` | Currency selection and daily limit display |
| Account | `GET/POST /account/` | Profile and income sources |
| Account | `POST /account/addSource/`, `/account/deleteSource/<id>` | Add/delete an income source |
| Auth | `/authentication/register/`, `/login/`, `/logout/`, `/activate/<uidb64>/<token>` | Registration, login, logout, activation |
| Auth | `POST /authentication/validate-username`, `/validate-email` | Live availability checks |
| API | `POST /api/predict-category/` | Authenticated category prediction |
| API | `POST /api/update-dataset/` | Admin-only dataset row append |

## 🧰 Technology stack

| Layer | Technologies |
|---|---|
| **Language & runtime** | Python 3.11 / 3.13 |
| **Web framework** | Django 5.2 (templates, ORM, sessions, auth, admin, messages) |
| **REST API** | Django REST Framework 3.18 |
| **Database** | SQLite by default (file created on first migration); Django ORM allows switching to PostgreSQL/MySQL |
| **Data analysis** | pandas, NumPy, Matplotlib (Agg backend), openpyxl |
| **Machine learning** | scikit-learn (TF-IDF vectorizer + cosine similarity), NLTK (optional tokenisation and stop-words) |
| **Forecasting** | statsmodels ARIMA |
| **Reports & PDF** | xhtml2pdf, ReportLab, svglib, pypdf, openpyxl |
| **Email & async** | Django email (SMTP over TLS by default), optional Celery + Redis report tasks |
| **Frontend** | Django templates, Bootstrap, jQuery (local copy), Popper, Chart.js (local copy), Font Awesome, SB Admin 2 layout, custom CSS/JS |
| **Deployment** | Gunicorn (`Procfile`), environment-driven Django settings, `collectstatic` support |
| **Quality & security** | Django test suite (51 tests), `manage.py check`, `pip check`, `pip-audit`, GitHub Actions on Python 3.11 and 3.13 |

> Exact dependency versions are pinned in [`requirements.txt`](requirements.txt).

## 🧭 Application architecture

```mermaid
flowchart TD
    U[User's browser] --> W[Django views & templates]
    U -->|JSON fetch with CSRF token| A[REST API /api/]
    W --> AU[Authentication & throttling]
    W --> EX[Expenses & limits]
    W --> IN[Income & sources]
    W --> GD[Savings goals]
    W --> RP[Reports & exports]
    W --> FC[ARIMA forecast]
    W --> PR[Preferences & profile]
    A --> ML[TF-IDF category predictor]
    AU --> DB[(SQLite database)]
    EX --> DB
    IN --> DB
    GD --> DB
    PR --> DB
    RP --> DB
    FC --> DB
    ML --> DS[dataset.csv]
    RP --> FILES[PDF / CSV / XLSX downloads]
    FC --> IMG[In-memory base64 chart]
    GD --> MAIL[Activation / limit / goal emails]
    AU --> MAIL
    EX --> MAIL
    CT[Optional Celery + Redis task] --> MAIL
```

**Request lifecycle:** a request passes through Django's security and session middleware, CSRF protection, authentication, and messages middleware before reaching an owner-scoped view. Expensive work such as loading the ML model, training on `dataset.csv`, or fitting ARIMA runs lazily inside the request (or offline via Celery), never at import time.

## 🔐 Security & hardening

A follow-up audit found and fixed the issues below. All fixes are in the current codebase.

| Area | Issue fixed |
|---|---|
| Leaked data in git | Removed the tracked `mydatabase` SQLite file (it contained real user emails and password hashes), `.DS_Store` files, generated forecast images, committed `venv/`, `node_modules/`, and `__pycache__` artifacts; added them to `.gitignore` |
| Git history purge | Rewrote all five remote branches with `git filter-repo` to remove `mydatabase`, `venv/`, `node_modules/`, bytecode caches, `.DS_Store`, and `static/img/forecast_plot.png` from history; force-pushed the rewritten branches and confirmed the old raw file URL returns 404 |
| Stored XSS | Expense/income search results are HTML-escaped before rendering; endpoints return only the four fields the UI needs |
| CSRF | Removed `csrf_exempt` from search and validation endpoints; frontend requests send `X-CSRFToken` |
| Input validation | Positive finite amount checks, date validation, category/description/source length limits, owner-scoped income sources, goal date/amount validation, validated currency and daily-limit values |
| Report exports | Strict `YYYY-MM-DD` date-range parsing on report/PDF/CSV/XLSX endpoints (invalid ranges return HTTP 400); formula-like spreadsheet cells are neutralised; filenames use validated dates only |
| JSON / KeyError 500s | Validation and search endpoints return clean 400 responses |
| Auth | Failed-login throttling, registration email throttling, case-insensitive duplicate username/email checks, safer registration error handling without leaking internals |
| Privacy leak | Forecast charts render in memory as base64 instead of overwriting a shared static image downloadable by any visitor |
| Startup fragility | Category prediction is lazy-loaded with an NLTK fallback; importing views no longer trains a model, reads `dataset.csv`, or requires NLTK downloads |
| Configuration | `DEBUG`, secrets, email, cache, Celery, secure cookies, SSL redirect, HSTS, and trusted origins are environment-driven; `STATIC_ROOT` and an absolute database path were added |
| Broken frontend | Fixed missing static files, duplicate/overwritten jQuery, login-page JS errors, uninitialised stats chart, pagination empty states, and the broken predicted-category element |
| Logic bugs | Fixed summary date filtering, monthly income accumulation, `Meta.ordering` typos, goal progress division-by-zero/overflow, forecast daily aggregation, and Celery task import-time side effects |

> **Important note about git history:** the rewrite removed the database from every branch, but commits, forks, clones, and GitHub caches created before the purge may still contain old objects until GitHub garbage-collects them. Anyone who cloned or forked this repository before the purge should discard that copy and re-clone. The old user emails and password hashes should still be treated as exposed — affected users should change their passwords, and any previously shared GitHub token or Gmail app password should be revoked and rotated. Repository maintainers can contact GitHub Support to request cached-view cleanup for the old commit SHAs.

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

Optional — install NLTK corpora for higher-quality tokenisation. Without them the app falls back to a built-in tokenizer and stop-word list:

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
$env:EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
```

**macOS / Linux:**

```bash
export DJANGO_SECRET_KEY="replace-with-a-new-long-random-secret"
export DJANGO_DEBUG=True
export DJANGO_ALLOWED_HOSTS="localhost,127.0.0.1"
export EMAIL_BACKEND="django.core.mail.backends.console.EmailBackend"
```

Generate a fresh Django secret locally:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

- `EMAIL_BACKEND=ConsoleBackend` prints activation and notification emails to the terminal, so no Gmail credentials are needed for local testing.
- For real SMTP delivery set `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` (a Gmail app password if using Gmail), and optionally `DEFAULT_FROM_EMAIL`.
- `DJANGO_DEBUG=True` is required for plain-HTTP local development so the browser accepts the session/CSRF cookies. With `DJANGO_DEBUG=False` (the default) cookies are HTTPS-only.
- Never commit real credentials, app passwords, tokens, or production secrets.

### 5. Prepare the database

The SQLite database file (`mydatabase`) is not tracked; it is created on first migration.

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

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser. Sign up with a real inbox, or use the console email backend and open the activation link printed in the terminal. You can also create a pre-activated superuser and add sample records through `/admin/` or the app.

## 🌐 Environment variables

| Variable | Default | Purpose |
|---|---|---|
| `DJANGO_SECRET_KEY` | **required** | Django cryptographic signing key; startup fails with a helpful error if missing |
| `DJANGO_DEBUG` | `False` | Enables debug mode for local development; never enable in production |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma-separated hostnames accepted by Django |
| `DJANGO_CACHE_BACKEND` | `django.core.cache.backends.locmem.LocMemCache` | Cache backend for login/registration throttling; use a shared cache with multiple workers |
| `DJANGO_CACHE_LOCATION` | `expense-tracker` | Cache location/name passed to the selected backend |
| `EMAIL_BACKEND` | `django.core.mail.backends.smtp.EmailBackend` | Email backend; use the console backend locally |
| `EMAIL_HOST` | `smtp.gmail.com` | SMTP server |
| `EMAIL_PORT` | `587` | SMTP port |
| `EMAIL_USE_TLS` | `True` | Enable SMTP STARTTLS |
| `EMAIL_TIMEOUT` | `10` | SMTP socket timeout in seconds |
| `EMAIL_HOST_USER` | unset | SMTP username and fallback sender address |
| `EMAIL_HOST_PASSWORD` | unset | SMTP password or app password |
| `DEFAULT_FROM_EMAIL` | `EMAIL_HOST_USER` or `webmaster@localhost` | From address for application email |
| `CELERY_BROKER_URL` | `redis://localhost:6379/0` | Optional Celery broker URL |
| `CELERY_RESULT_BACKEND` | same as broker URL | Optional Celery result backend |
| `SESSION_COOKIE_SECURE` | `True` when `DEBUG=False` | Restrict session cookie to HTTPS |
| `CSRF_COOKIE_SECURE` | `True` when `DEBUG=False` | Restrict CSRF cookie to HTTPS |
| `SECURE_SSL_REDIRECT` | `False` | Redirect all HTTP traffic to HTTPS |
| `CSRF_TRUSTED_ORIGINS` | empty | Comma-separated trusted origins, for example `https://your-domain.example` |
| `SECURE_HSTS_SECONDS` | `0` | HSTS max-age; enable only after HTTPS is verified |
| `SECURE_HSTS_INCLUDE_SUBDOMAINS` | `False` | Include subdomains in HSTS |
| `SECURE_HSTS_PRELOAD` | `False` | Request HSTS preload eligibility |

## 🚀 Production checklist

Before exposing the application publicly:

1. Set a newly generated `DJANGO_SECRET_KEY` and keep it private.
2. Set `DJANGO_ALLOWED_HOSTS` to production hostname(s), leave `DJANGO_DEBUG` unset/`False`, and serve only over HTTPS.
3. Keep `SESSION_COOKIE_SECURE` and `CSRF_COOKIE_SECURE` enabled; set `SECURE_SSL_REDIRECT=True` behind a proxy that sends `X-Forwarded-Proto`, and set `CSRF_TRUSTED_ORIGINS` to `https://your-domain.example`.
4. Enable HSTS only after HTTPS works cleanly.
5. Configure SMTP credentials or disable email-dependent flows; set `DEFAULT_FROM_EMAIL` to a domain address you control.
6. Point `DJANGO_CACHE_BACKEND` at a shared cache for multi-worker deployments (for example `django.core.cache.backends.db.DatabaseCache` after running `python manage.py createcachetable`, or a Redis-backed cache).
7. Run `python manage.py collectstatic` and serve `staticfiles/` through a web server or static host.
8. Consider PostgreSQL, automated backups, logging/monitoring, a Celery worker if scheduled report emails are needed, and platform-specific environment variables.
9. Run `python manage.py check --deploy` with production environment variables and review every warning before launch.

## 🧪 Quality checks & tests

The GitHub Actions workflow runs on Python 3.11 and 3.13 for pushes to `main`, pull requests, a weekly schedule, and manual dispatch. It installs dependencies, runs `pip check`, audits dependencies with `pip-audit`, downloads NLTK data, runs `manage.py check`, and runs the full test suite.

```bash
python manage.py check
python manage.py test
pip check
pip-audit -r requirements.txt
```

The test suite has **51 tests** covering owner-scoped access, POST-only deletes, CSRF enforcement, JSON error handling, registration/login throttling, input validation, report date-range handling, spreadsheet formula neutralisation, summary calculations, goal validation and contributions, forecast aggregation, preferences, and API prediction permissions/fallbacks.

## 📁 Project structure

```text
EXPENSE_TRACKER_V2_BY_SHA/
├── api/                    # REST API, lazy TF-IDF category prediction (api/ml.py), tests
├── authentication/         # Registration, login throttling, activation, logout, token utils
├── docs/screenshots/       # README screenshots captured with demo data
├── expense_forecast/       # Daily-aggregated ARIMA(5,1,0) 30-day forecast + tests
├── expenses/               # Expense CRUD, search, limits, category summary, stats
├── goals/                  # Savings goals, contributions, progress calculation, emails
├── report_generation/      # Optional Celery weekly/monthly XLSX report email tasks
├── userincome/             # Income CRUD, sources, dashboard, reports, PDF/CSV/XLSX exports
├── userpreferences/        # Currency and daily expense limit preferences
├── userprofile/            # Profile editing and income-source management
├── expensetracker/         # Django settings, URLs, WSGI/ASGI, Celery app
├── templates/              # Django HTML templates
├── static/                 # Local CSS, JavaScript, fonts, and images
├── dataset.csv             # Labelled descriptions used to train the category predictor
├── currencies.json         # Supported currency list
├── nltk_downloader.py      # Optional NLTK corpus downloader
├── requirements.txt        # Pinned Python dependencies
├── manage.py
└── Procfile                # Gunicorn process definition
```

## 🤝 Contributing

Suggestions, bug reports, and improvements are welcome. Please open an issue before making major changes, keep pull requests focused, run the test suite, and never include personal financial data, secrets, real account details, or `.env` values in issues, screenshots, commits, or pull requests.

## 💳 Credits

**Author & maintainer**

- **Sharat S Unnithan** — design, development, and maintenance
  - GitHub: [@SHARAT-S-UNNITHAN](https://github.com/SHARAT-S-UNNITHAN)
  - Portfolio: [sharat-s-unnithan.github.io/sharat-portfolio](https://sharat-s-unnithan.github.io/sharat-portfolio)

**Security & documentation pass (2026)**

- Follow-up security audit, bug fixes, regression tests, git-history purge, and README overhaul completed with AI pair-programming assistance (OpenAI ChatGPT and OpenCode). Earlier hardening commits were also produced with AI assistance.

**Open-source projects & assets**

- [Django](https://www.djangoproject.com/) and [Django REST Framework](https://www.django-rest-framework.org/)
- [pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/), [Matplotlib](https://matplotlib.org/), [scikit-learn](https://scikit-learn.org/), [statsmodels](https://www.statsmodels.org/), [NLTK](https://www.nltk.org/)
- [xhtml2pdf](https://github.com/xhtml2pdf/xhtml2pdf), [ReportLab](https://www.reportlab.com/), [openpyxl](https://openpyxl.readthedocs.io/), [Pillow](https://python-pillow.org/)
- [Bootstrap](https://getbootstrap.com/), [jQuery](https://jquery.com/), [Popper](https://popper.js.org/), [Chart.js](https://www.chartjs.org/), [Font Awesome](https://fontawesome.com/), and the [SB Admin 2](https://startbootstrap.com/theme/sb-admin-2) layout
- README widgets: [readme-typing-svg](https://github.com/denvercoder1/readme-typing-svg), [Shields.io](https://shields.io/), [Capsule Render](https://github.com/kyechan99/capsule-render), and [Mermaid](https://mermaid.js.org/)

---

<div align="center">

<sub>Built with Python and Django · Focused on clearer, more thoughtful money management.</sub>

<br />

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F172A,50:0369A1,100:38BDF8&height=110&section=footer" width="100%" alt="Decorative animated-style footer" />

</div>
