# Caim application

A personal fork of [caim-org/caim-app](https://github.com/caim-org/caim-app), a Django application for animal listings and adoption workflows. The fork is a development checkout, not a claim to operate the upstream service.

## Features and architecture

- Animal records, search and user shortlists.
- Plain-text comments: the author or a staff user can edit or delete a comment.
- Django templates with Bootstrap, jQuery, HTMX, and LightSlider for the frontend.
- PostgreSQL/PostGIS and geospatial support; optional media storage and image resizing.

| Area | Source |
| --- | --- |
| Django settings and routes | [caim/](caim/) |
| Models, views, forms and search | [caim_base/](caim_base/) |
| Templates and assets | [templates](caim_base/templates/), [static](caim_base/static/) |
| Tests and migrations | [tests](caim_base/tests/), [migrations](caim_base/migrations/) |
| Local stack | [Dockerfile](Dockerfile), [docker-compose.yml](docker-compose.yml), [requirements.txt](requirements.txt) |
| Contributor and agent workflow | [AGENTS.md](AGENTS.md) |

## Local development

The checked-in Compose file defines a Django service and a PostGIS 14 database. Install Docker with Compose support, then inspect the configuration before starting the services. The defaults are development-only: do not expose them publicly. The current file maps PostgreSQL to host port **5432** and the application to **8000**; resolve port conflicts locally. Its PostGIS image is configured for linux/amd64, which may require emulation on Apple Silicon.

```sh
git clone https://github.com/Johnetordoff/caim-app.git
cd caim-app
docker compose config --services
docker compose up -d postgres
docker compose run --rm django python manage.py migrate
docker compose up django
```

Open http://localhost:8000 once the development service has started. These commands reflect the checked-in Compose services; a successful clean install has not been established by this documentation update. Inspect [seed.py](seed.py) before loading optional test data, and use it only with a disposable database.

For native host development, inspect the [Python version file](.python-version) and [requirements](requirements.txt), create an isolated virtual environment, and install GDAL and Pango (on macOS, the original instructions use `brew install pango gdal`). Match database settings to your local PostGIS instance. Run migrations only against the intended development database.

### Verify changes

```sh
docker compose run --rm django python manage.py check
docker compose run --rm django python manage.py test caim_base
```

Contributors should branch from the fork's main branch, add focused tests, and submit a pull request with reproduction steps. Check [AGENTS.md](AGENTS.md) for agent-specific instructions.

## Media and frontend

Production-style S3 storage is controlled by `MEDIA_USE_S3`. The upstream architecture uses ImageKit for image transformations with CloudFront caching; `IMAGE_RESIZE_ORIGIN` and `IMAGE_RESIZE_CDN` configure the URL substitution.

```html
<img src="{{ image.photo.url|image_resize:'800x500 max' }}" />
```

Avatars use django-avatar. Comments are plaintext and use Django's `urlizetrunc` and `linebreaks` template filters. The shortlist feature adds or removes an animal for a user through an API.

## Deployment and safety

The inherited deployment layout targets AWS App Runner and ECR, with staging and production workflows in [.github/workflows/](.github/workflows/) and [deploy.sh](deploy.sh). These are reference files, not authorization to deploy. Treat any cloud identifiers as environment-specific; do not copy upstream account settings into a new deployment. Review the scripts and use credentials from an authorized secret store only. Keep external email, Salesforce, cloud storage and live data disabled during local tests.

## License and attribution

See [LICENSE.md](LICENSE.md) (MIT). Upstream project: [caim-org/caim-app](https://github.com/caim-org/caim-app).
