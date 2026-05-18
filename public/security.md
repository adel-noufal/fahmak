Security & HTTPS guidance for Fahmak

- Production must use HTTPS. Do not serve the app over plain HTTP in production.
- Recommended deployment options that provide TLS easily:
  - Use a reverse proxy (nginx) with Let's Encrypt certbot for TLS termination.
  - Use a PaaS (Heroku, Render, Fly, Railway) which provide automatic TLS for custom domains.
  - Use a managed platform (Cloud Run, App Engine, Azure App Service) with HTTPS enabled.

- JWT secrets:
  - Configure a strong `JWT_SECRET_KEY` as an environment variable in production.
  - Rotate keys periodically if possible.
  - Keep secrets out of source control. Use environment variables or a secrets manager.

- Backend hardening:
  - Run the Flask app behind a production WSGI server such as Gunicorn or uWSGI.
  - Disable Flask debug mode in production.
  - Enforce TLS-only cookies and HSTS headers at the proxy layer.

- API keys for external providers:
  - Never expose provider API keys to the frontend.
  - Store them as environment variables on the server or use a secrets manager.

- Token expiry & refresh:
  - The app issues JWT access tokens with a configurable expiry (`JWT_ACCESS_TOKEN_EXPIRES`).
  - For production, consider short-lived access tokens and a refresh-token flow.

- Rate limiting & abuse defense:
  - Add rate limiting (Flask-Limiter or proxy-level) for public endpoints to avoid abuse.
  - Validate and sanitize all inputs before forwarding to external APIs.

- Further reading:
  - OWASP Top 10: https://owasp.org/www-project-top-ten/
  - Flask deployment checklist: https://flask.palletsprojects.com/en/latest/deploying/
