# Services

**Services** is a personal hub for the web services and SaaS products I use.
It is a Django project designed to host multiple independent Django apps, with
each app representing a distinct service or workflow.

## Requirements

- Homebrew (for installing the tooling on macOS)
- [`uv`](https://docs.astral.sh/uv/)
- The managed Python version selected by `uv` (currently Python 3.13)

## Getting started

```sh
uv sync
uv run python services/manage.py migrate
uv run python services/manage.py runserver
```

The development server is available at <http://127.0.0.1:8000/>.

Run Django's project checks with:

```sh
uv run python services/manage.py check
```

Create an app under the shared app package with:

```sh
uv run python services/manage.py startapp example services/services/apps/example
```

Set the generated app config's `name` to `services.apps.example`, then add
`services.apps.example.apps.ExampleConfig` to `INSTALLED_APPS`.

## Project layout

```text
.
├── services/
│   ├── core/                 # Shared project functionality and user model
│   ├── manage.py
│   └── services/
│       ├── apps/             # Individual service apps
│       ├── settings.py       # Project settings
│       └── urls.py           # Root URL configuration
├── .python-version           # Python version managed by uv
├── pyproject.toml            # Project metadata and dependencies
└── uv.lock                   # Reproducible dependency lock
```

Keep cross-service infrastructure in the Django project or in a small shared
package only when multiple apps genuinely need it. Keep service-specific
models, views, URLs, templates, and tests inside their own app.

## User model

The project uses `core.User` in the shared `services/core/` app. It is an
`AbstractUser` subclass with a UUID primary key. Reference the configured user
model through `settings.AUTH_USER_MODEL` in model relations and
`get_user_model()` at runtime.

## Dependencies

Add runtime or development dependencies with `uv add` and `uv add --dev`.
Commit `pyproject.toml` and `uv.lock`; do not commit `.venv/`, local databases,
or secrets. Put local environment values in `.env` and document required
variable names in `.env.example` without adding real credentials.

## Skills

OpenCode skills are sourced from
[`lordematus/skills`](https://github.com/lordematus/skills), tracked as a Git
submodule at `.opencode/skills/`. This keeps the skills repository as the
single source of truth; this project records only the pinned submodule commit.

Clone with the skills included:

```sh
git clone --recurse-submodules git@github.com:lordematus/services.git
```

For an existing checkout, initialize or restore the skills with:

```sh
git submodule update --init --recursive
```

Read the relevant skill before making changes. To intentionally update the
pinned skills revision to the latest `main`, run
`git submodule update --remote --merge .opencode/skills`, then commit the
resulting submodule pointer in this repository.
