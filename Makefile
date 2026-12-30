COMPOSE := docker compose --env-file .env
DJANGO := $(COMPOSE) exec web python manage.py

.PHONY: help up rebuild down ps logs migrate makemigrations check shell createsuperuser gis

help:
	@echo make up              Start Django and PostGIS
	@echo make rebuild         Rebuild the Django image and start the stack
	@echo make down            Stop the stack and keep database data
	@echo make ps              Show service status
	@echo make logs            Follow service logs
	@echo make migrate         Apply Django migrations
	@echo make makemigrations  Generate migrations for changed models
	@echo make check           Run Django system checks
	@echo make shell           Open the Django shell
	@echo make createsuperuser Create a Django admin user
	@echo make startapp        Create a new Django app (requires name variable, e.g., make startapp name=appname)
	@echo make gis             Show gdalinfo and ogrinfo versions

up:
	$(COMPOSE) up -d --wait

rebuild:
	$(COMPOSE) up --build -d --wait

down:
	$(COMPOSE) down

down-volumes:
	$(COMPOSE) down -v

ps:
	$(COMPOSE) ps

logs:
	$(COMPOSE) logs --tail=100 --follow

migrate:
	$(DJANGO) migrate

makemigrations:
	$(DJANGO) makemigrations

check:
	$(DJANGO) check

shell:
	$(DJANGO) shell

createsuperuser:
	$(DJANGO) createsuperuser

startapp:
	$(DJANGO) startapp $(name)

gis:
	$(COMPOSE) exec web gdalinfo --version
	$(COMPOSE) exec web ogrinfo --version
