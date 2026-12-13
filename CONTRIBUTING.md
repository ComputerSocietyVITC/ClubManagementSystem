# Contributing

Thanks for taking the time to contribute to the Club Management System.

## Prerequisites

- **Python** 3.13+
- **PostgreSQL** 14+ (or Docker)
- **Git**

## Fork workflow

Members must contribute through a **fork**; do not push directly to the upstream
repository.

1. Fork `ComputerSocietyVITC/ClubManagementSystem` on GitHub.
2. Clone your fork and add the upstream remote:

   ```bash
   git clone git@github.com:<your-username>/ClubManagementSystem.git
   cd ClubManagementSystem
   git remote add upstream git@github.com:ComputerSocietyVITC/ClubManagementSystem.git
   ```

3. Sync your `master` before starting work:

   ```bash
   git fetch upstream
   git checkout master
   git rebase upstream/master
   git push origin master
   ```

4. Create a feature branch, commit your changes, and push it to your fork:

   ```bash
   git checkout -b feature/<short-description>
   git push -u origin feature/<short-description>
   ```

5. Open a pull request from your fork into
   `ComputerSocietyVITC/ClubManagementSystem:master`.

## Development setup

From your cloned fork, install dependencies and run the app:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements-dev.txt
cp .env.example .env
docker compose up -d
alembic upgrade head
uvicorn app.main:app --reload
```

The API is served at `http://localhost:8080`, with interactive docs at `/docs`.

## Python style

- Target **Python 3.13**.
- Use `from __future__ import annotations` and forward references freely.
- Prefer modern built-in generics (`list[str]`, `dict[str, int]`) and PEP 604 unions
  (`str | None`) over `typing.List` / `typing.Optional`.
- Use `enum.StrEnum` for string-valued enums.
- Line length is **119** characters (enforced by Black and Ruff).
- Never commit `.env` files, credentials, tokens or other secrets.

## Code quality

CI runs the following on every push and pull request:

| Tool  | Command                                        |
| ----- | ---------------------------------------------- |
| Ruff  | `ruff check --config .github/ruff.toml .`      |
| Black | `black --check --diff .`                       |
| Mypy  | `mypy app`                                     |

An additional workflow applies Ruff safe fixes and Black on push and commits the
result automatically. Run the same tools locally before committing:

```bash
ruff check --config .github/ruff.toml --fix .
black .
mypy app
```

## Testing

Every feature and bug fix must include tests in the **same pull request**. Each
contributor is responsible for the tests covering their change — do not defer them to a
separate testing task.

- Put API tests under `tests/api/` and unit tests alongside the domain logic under
  `tests/`.
- Add or update the fixtures your tests need (for example in `tests/conftest.py`),
  including any CI wiring required to run them.

## Branches

Use a descriptive branch name:

- `feature/<short-description>`
- `fix/<short-description>`
- `chore/<short-description>`
- `docs/<short-description>`

## Commit messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add event registration endpoint
fix: correct waitlist promotion order
docs: document attendance model
chore: bump dependencies
```

## Pull requests

1. Keep changes focused; prefer several small PRs over one large one.
2. Update the README and migrations when behaviour or schema changes.
3. Ensure linting, formatting and type checking pass.
4. Fill in the pull request template and link any related issues.
5. Request a review once CI is green.

## Reporting issues

Use the issue templates for bug reports and feature requests. For security issues,
see [SECURITY.md](SECURITY.md) instead of opening a public issue.

## Code of Conduct

By participating you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
