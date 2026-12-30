# GeoDjango development setup

Docker Compose runs Django 5.2 on Python 3.13 and PostgreSQL 17 with PostGIS.
The Django image installs Python dependencies from `uv.lock` and provides
GDAL, GEOS, and PROJ. You do not need to install GIS libraries on Windows.

## Start the project

Start Docker Desktop with Linux containers. In PowerShell, if `.env` does
not exist, copy the template and replace all three placeholder values
before starting Compose:

```powershell
Copy-Item .env.example .env
notepad .env
```

Keep the PostgreSQL admin and app passwords different. The database image
enables PostGIS and creates a non-superuser role for Django on the first
start of a new database volume. Changing passwords in `.env` later does
not rotate passwords already stored in PostgreSQL.

```powershell
docker compose up --build -d --wait
docker compose exec web python manage.py migrate
docker compose exec web python manage.py check
```

Open <http://localhost:8000/admin/>. Django listens on localhost only;
PostgreSQL has no published host port. Edit Django code under `app`;
the folder is mounted in the web container for live reload.

The **Manager** section of the admin lists owners, land parcels, landmarks,
roads, and buildings. Use the map on each spatial model's form to draw or
edit its geometry.

## API authentication

All data endpoints require a JWT. Django admin still uses its session login.

1. `POST /api/login/` with a JSON body containing `username` and `password`
   for an active Django user. The response contains `access` and `refresh` tokens.
2. Send `Authorization: Bearer <access_token>` with each data API request.
3. When the access token expires, `POST /api/token/refresh/` with
   `{"refresh": "<refresh_token>"}` to obtain a new access token.

`POST /api/token/` remains available as an alias for login.

## API list endpoints

Lists under `/api/` return up to 10 results per page. Use `?page=2` or follow
the `next` and `previous` links. Filters are exact matches and can be combined
with pagination. `owner` and `parcel` take numeric IDs.

| Endpoint | Filters |
| --- | --- |
| `/api/owners/` | `full_name` |
| `/api/landparcels/` | `parcel_number`, `land_use_type`, `owner` |
| `/api/landmarks/` | `landmark_type` |
| `/api/administrativeboundaries/` | `boundary_type` |
| `/api/roads/` | `road_type` |
| `/api/buildings/` | `building_type`, `parcel`, `owner` |

## Static files and uploads

Put project-wide CSS, JavaScript, and images in `app/static`. Django also finds
assets in each installed app's `static` directory. With `DJANGO_DEBUG=1`,
the development server serves static assets at `/static/` and serves files
from `app/media` (user uploads) at `/media/`.

To collect static assets into `app/staticfiles`, run:

```powershell
docker compose exec web python manage.py collectstatic --noinput
```

Collected files and uploads are not committed or copied into the Docker image.
In production, serve `/static/` and `/media/` outside Django's development
server and keep uploads in persistent storage.

## Make shortcuts

From the project root, run `make` to list the available commands. The Compose
shortcuts explicitly load the root `.env` file. Variables already set in your
shell take precedence over values in that file. For example:

```text
make up
make migrate
make logs
make down
```

Use `make rebuild` after changing `uv.lock` or the Dockerfile. On Windows,
if GNU Make is available in Ubuntu WSL rather than PowerShell, enable Docker
Desktop's WSL integration for Ubuntu and run `wsl -d Ubuntu -- make up`
from PowerShell. The `docker compose` commands still work without Make.

## Check the GIS tools

```powershell
docker compose exec web gdalinfo --version
docker compose exec web ogrinfo --version
docker compose exec web python -c "from django.contrib.gis.gdal import GDAL_VERSION; print(GDAL_VERSION)"
```

To stop the stack, run `docker compose down`. The named database volume
persists across restarts. Rebuild the web image after changing `uv.lock`.
This setup uses Django's development server and is not for production.
