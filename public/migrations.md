Flask-Migrate Quickstart

This project includes Flask-Migrate to manage database schema migrations.

Common commands (run from project root, venv activated):

# initialize migrations (only once)
flask db init

# create a migration after model changes
flask db migrate -m "Describe changes"

# apply migrations
flask db upgrade

Notes:
- Set the FLASK_APP environment variable before running these commands, for example on Windows PowerShell:
  $env:FLASK_APP = "src.backend.app"

- If you prefer not to use Flask-Migrate in dev, the app will create tables automatically at startup when no migration history exists.
- For production, use a proper RDBMS (Postgres) and run migrations as part of deployment pipeline.
