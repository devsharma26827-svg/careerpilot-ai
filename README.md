# CareerPilot AI (HackForge Backend) ✈️

> **Your Smart AI Career Navigator & Project Builder** — A production-ready Django-based AI career coach backend designed to support student learning roadmaps, resume ATS analysis, and project evaluations using the Google Gemini API.

---

## 📖 Project Overview

**CareerPilot AI** (internally structured under the Django project **HackForge**) bridges the gap between learning and employment by acting as an AI-powered coach. The backend leverages the new `google-genai` SDK and local SQLite database storage to manage users, track learning roadmaps, save chat histories, calculate project feasibility scores, and aggregate multi-agent feedback.

---

## 🌟 Key Features

### 1. 📊 Career Dashboard Analytics
- Tracks student career paths, user profiles, and active projects.
- Computes multi-dimensional scorecards for projects (feasibility, innovation, scalability, market potential).

### 2. 📝 ATS Resume Parser & Analyzer
- Built-in framework support for parsing uploaded PDF resumes.
- Analyzes ATS compatibility scores, missing keywords, and outlines strengths/weaknesses.

### 3. 🎯 Skill Gap Analysis
- Evaluates developer skills against targeted roles.
- Highlights missing competencies and creates learning pathways.

### 4. 🗺️ Persisted Roadmap Generator
- Creates weekly study roadmaps divided into 30, 60, and 90-day learning checkpoints.
- Supports PDF roadmap exports and tracks completion progress.

### 5. 💬 Multi-Agent Coach Chat
- Stores conversational history between the user and the AI mentor.
- Dynamically logs and tracks outputs from six specialized AI roles:
  - **Idea Validation Agent**: Analyzes initial project concepts.
  - **Research Agent**: Conducts market and technical research.
  - **Architecture Agent**: Recommends system layouts and diagrams.
  - **Development Agent**: Outlines codebase setups and implementations.
  - **Pitch Agent**: Forms marketing/pitch decks.
  - **Submission Agent**: Prepares project submissions.

---

## 🛠️ Tech Stack

- **Framework**: Django 5.2.15 (with Django REST Framework 3.17.1)
- **Database**: SQLite3 (`db.sqlite3` with ready migrations)
- **AI Integration**: Google Gemini API via `google-genai` SDK (version 2.8.0) and `google-generativeai` (version 0.8.6)
- **Libraries**:
  - `PyPDF2` (for PDF text extracting)
  - `fpdf2` (for custom PDF exports)
  - `python-dotenv` (for environment variables management)
  - `pandas` (for analytical tables)
  - `plotly` (for analytics plotting)

---

## 📁 Repository Structure

```
careerpilot-ai/
├── manage.py                  # Django administrative entrypoint
├── requirements.txt           # Python dependency specifications
├── .env.example               # Secure environment variables template
├── .gitignore                 # Excluded directories for Git
├── LICENSE                    # MIT License
├── README.md                  # Comprehensive project documentation
├── SECURITY.md                # Responsible security disclosure guidelines
├── CONTRIBUTING.md            # Guidelines for open-source contributions
├── CODE_OF_CONDUCT.md         # Behavioral standard rules
├── CHANGELOG.md               # Keep a Changelog releases history
├── Dockerfile                 # Optimized Docker container setup
├── docker-compose.yml         # Containerized dev-environment setup
├── db.sqlite3                 # Local SQLite database file
├── core/                      # Main application module
│   ├── admin.py               # Django Admin registration mappings
│   ├── apps.py                # Core application config
│   ├── models.py              # Models for user, projects, scores, chat, and agents
│   ├── tests.py               # Basic unit tests module
│   ├── views.py               # View controllers mapping URLs to layouts
│   ├── migrations/            # Database schema migration history
│   │   └── 0001_initial.py    # Initial table schemas migrations
│   └── services/              # AI and PDF exports engine services (compiled modules)
├── hackforge/                 # Core Django project configuration
│   ├── settings.py            # Global project configurations and middleware
│   ├── urls.py                # System-level routing configuration
│   ├── wsgi.py                # WSGI server gateway hook
│   └── asgi.py                # ASGI server gateway hook
├── templates/                 # Custom HTML templates placeholder
├── static/                    # Custom CSS/JS static files placeholder
├── tests/                     # Repository integration test suite
│   ├── README.md              # Documentation on running tests
│   └── test_placeholder.py    # Baseline system tests
└── .github/                   # GitHub Community and Actions configurations
    ├── PULL_REQUEST_TEMPLATE.md
    ├── ISSUE_TEMPLATE/
    │   ├── bug_report.md
    │   └── feature_request.md
    └── workflows/
        └── validation.yml     # Actions workflow for syntax compiling and linting
```

---

## 🚀 Installation & Local Development Setup

### Prerequisites
- Python 3.9 or higher.
- A Google Gemini API Key (Obtain from [Google AI Studio](https://aistudio.google.com/)).

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-username/careerpilot-ai.git
cd careerpilot-ai
```

### Step 2: Set Up Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
Copy `.env.example` to `.env` and fill in your details:
```bash
cp .env.example .env
```
Fill in your Gemini credentials (you can configure up to 3 keys for failover):
```env
GEMINI_API_KEY=your_primary_key
GEMINI_API_KEY_2=your_secondary_key
GEMINI_API_KEY_3=your_tertiary_key
DJANGO_SECRET_KEY=your_development_django_secret_key
DJANGO_DEBUG=True
```

### Step 5: Run Database Migrations
Apply database migrations to set up SQLite tables:
```bash
python manage.py migrate
```

### Step 6: Start Local Development Server
Launch the Django server:
```bash
python manage.py runserver
```
The server will be available at `http://127.0.0.1:8000/`.

---

## 🐋 Docker Deployment Setup

You can run the application containerized using Docker and Docker Compose.

### Build and Run with Docker Compose
Ensure Docker is installed, then execute:
```bash
docker-compose up --build
```
This builds the application image and starts it on port `8000`.

---

## 🧪 Testing

To run the unit tests, run the following command:
```bash
python manage.py test
```
See [tests/README.md](file:///c:/Users/devsh/OneDrive/Desktop/projects/AI%20Career%20Mentor/tests/README.md) for more details.

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](file:///c:/Users/devsh/OneDrive/Desktop/projects/AI%20Career%20Mentor/CONTRIBUTING.md) for detailed guidelines, branching models, and code styles.

---

## 📄 License

Distributed under the MIT License. See [LICENSE](file:///c:/Users/devsh/OneDrive/Desktop/projects/AI%20Career%20Mentor/LICENSE) for more information.
