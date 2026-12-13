# Club Management System

Backend service for the Club Management System, built with **FastAPI**, **SQLAlchemy** and **PostgreSQL**.
This is the initial scaffold: configuration, database setup and the data model. Feature work
(auth, events, attendance, reporting, etc.) is tracked as separate issues.

## Prerequisites

- **Python** 3.13+
- **PostgreSQL** 14+ (or Docker)
- **Docker** (optional, for running PostgreSQL locally)

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd ClubManagementSystem
```

### 2. Environment configuration

```bash
cp .env.example .env
```

Update the database credentials and `JWT_SECRET` in `.env` as needed.

### 3. Start PostgreSQL

Using Docker Compose (recommended for local development):

```bash
docker compose up -d
```

This starts PostgreSQL with the defaults from `.env.example`
(`compsoc` / `secretpassword` / `club_management` on port `5432`).

### 4. Create a virtual environment and install dependencies

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements-dev.txt
```

`requirements-dev.txt` includes the runtime dependencies plus the linting, formatting and
type-checking tools used by CI. Use `requirements.txt` alone for production installs.

### 5. Apply database migrations

```bash
alembic upgrade head
```

> For quick local iteration you can also set `AUTO_CREATE_TABLES=true` (the default in
> `.env.example`) to create tables and seed roles on startup. For production, disable it
> and rely on `alembic upgrade head`.

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8080`. Interactive docs are at
`http://localhost:8080/docs`.

## Project Structure

```
├── app/
│   ├── main.py             # Application entry point (FastAPI app)
│   ├── core/
│   │   ├── config.py       # Environment / settings
│   │   └── logging.py      # Logging setup
│   ├── db/
│   │   ├── base.py         # Declarative base + mixins
│   │   ├── session.py      # Engine and session factory
│   │   └── init_db.py      # Table creation + role seeding
│   └── models/             # SQLAlchemy models
├── alembic/                # Database migrations
├── alembic.ini
├── docker-compose.yml      # PostgreSQL for local development
├── requirements.txt
├── requirements-dev.txt    # Runtime + dev tooling (ruff, black, mypy)
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
└── .env.example
```

## Data Model

| Model               | Purpose                                            |
| ------------------- | -------------------------------------------------- |
| `User`              | Member accounts and profile details                |
| `Role` / `user_roles` | RBAC roles: `board`, `lead`, `member`            |
| `Invite`            | Role-scoped invitations                            |
| `RefreshToken`      | Persisted refresh tokens for rotation / logout     |
| `Event`             | Club events, scheduling, capacity, deadlines       |
| `EventRegistration` | Event sign-ups, cancellation and waitlist          |
| `Attendance`        | Attendance and participation records               |
| `Announcement`      | Club announcements                                 |
| `Notification`      | Per-user notifications                             |
| `ActivityLog`       | Audit trail of important actions                   |

Role hierarchy (a higher role grants the lower ones):

```
board > lead > member
```

## Code Quality

The project targets Python 3.13 and uses **Ruff** (linting), **Black** (formatting) and
**Mypy** (type checking).

```bash
ruff check --config .github/ruff.toml --fix .
black .
mypy app
```

GitHub Actions runs these checks on every push and pull request (`.github/workflows/ci.yml`).
A separate workflow (`.github/workflows/autofix.yml`) applies Ruff safe fixes and Black on
push and commits the result automatically.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup, coding standards and the
pull request process. All participants are expected to follow the
[Code of Conduct](CODE_OF_CONDUCT.md).
