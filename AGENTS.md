# AGENTS.md — Caim application fork

Read [README.md](README.md), [LICENSE.md](LICENSE.md), and the existing source before changing this fork of [caim-org/caim-app](https://github.com/caim-org/caim-app).

## Source map

- `caim/settings.py`, `caim/urls.py`: Django configuration and routes.
- `caim_base/models/`, `views/`, `forms.py`, `animal_search.py`: application and search logic.
- `caim_base/templates/`, `static/`, `templatetags/`: templates, frontend and media filters.
- `caim_base/tests/`, `migrations/`: regression tests and schema history.
- `Dockerfile`, `docker-compose.yml`, `requirements.txt`: development dependencies; `seed.py`, `fake_data.py`, `seed_data/`: development data.
- `astoria-waterfront-map.html`: standalone file; do not assume it is integrated into Django.

## Development rules

Use a disposable local PostGIS environment and fake data. Inspect Compose configuration and host port occupancy before starting services. Do not expose the development server or use production credentials, real animal-adoption/customer records, live Salesforce, email or cloud storage in tests. Do not run deployment scripts, push container images or alter cloud resources without explicit authorization.

Keep changes compatible with the checked-in Django templates and existing frontend conventions. When modifying comments/shortlists, verify authorization as well as functionality. Preserve migrations, upstream attribution and existing license.

## Local verification

After reviewing configuration, building the local containers and preparing the disposable database as described in the README:

```sh
docker compose run --rm django python manage.py check
docker compose run --rm django python manage.py test caim_base
```

These are development commands, not a claim of existing green tests. Prefer focused tests alongside the changed code. Check migration impact and document prerequisites, commands, actual outcomes and remaining limitations. Fork-specific bug fixes should be distinguishable from upstream changes.
