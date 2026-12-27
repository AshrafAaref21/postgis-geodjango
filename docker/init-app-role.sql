\getenv app_user DB_USER
\getenv app_password DB_PASSWORD

CREATE ROLE :"app_user" LOGIN NOSUPERUSER PASSWORD :'app_password';
GRANT USAGE, CREATE ON SCHEMA public TO :"app_user";
