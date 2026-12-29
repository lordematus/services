# Agent guidance

## Project context

- This repository is the `services` Django project: a personal hub for multiple
  independent web-service/SaaS apps.
- Use `uv` for Python environment and dependency management; run project
  commands through `uv run`.
- Django project settings and URLs live in `services/services/`.
- Keep shared project functionality in `services/core/`. Place each independent
  service app directly in `services/<app_name>/`, alongside `manage.py` and the
  inner `services/` project package. Give each app its own models, views, URLs,
  templates, and tests; register its `AppConfig` in `INSTALLED_APPS`.
- Keep shared code minimal and promote it only when multiple apps need it.

## Working conventions

- At the start of each task, check that `.opencode/skills/` is initialized and
  has no local changes. Fetch `origin/main`, compare it with the checked-out
  submodule revision, and update it with
  `git submodule update --remote --merge .opencode/skills` when it is behind.
  Never discard local submodule changes; preserve them or ask before proceeding.
- After refreshing, read the relevant skill before working. `lordematus/skills`
  is the source of truth; do not copy skill files into this repository. Include
  a changed submodule pointer in the task's PR. If the remote cannot be reached,
  use the pinned skill and disclose that it may be stale.
- Preserve the `uv.lock` lockfile and update it through `uv` when dependencies
  change.
- Never commit `.venv/`, local SQLite databases, secrets, or real environment
  values.
- Run `uv run python services/manage.py check` after Django changes and invoke
  app tests by dotted module path, for example
  `uv run python services/manage.py test core.tests`.
- Prefer small, app-scoped changes and follow existing Django conventions.
