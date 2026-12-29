# Agent guidance

## Project context

- This repository is the `services` Django project: a personal hub for multiple
  independent web-service/SaaS apps.
- Use `uv` for Python environment and dependency management; run project
  commands through `uv run`.
- Django project settings and URLs live in `services/services/`.
- Place independent service apps in `services/services/apps/<app_name>/`.
  Give each app its own models, views, URLs, templates, and tests; register its
  `AppConfig` in `INSTALLED_APPS`.
- Keep shared code minimal and promote it only when multiple apps need it.

## Working conventions

- Read the relevant project-local skill under `.opencode/skills/` before a
  matching task. The skills are sourced from `lordematus/skills`.
- Preserve the `uv.lock` lockfile and update it through `uv` when dependencies
  change.
- Never commit `.venv/`, local SQLite databases, secrets, or real environment
  values.
- Run `uv run python services/manage.py check` after Django changes and run
  relevant tests with `uv run python services/manage.py test`.
- Prefer small, app-scoped changes and follow existing Django conventions.
