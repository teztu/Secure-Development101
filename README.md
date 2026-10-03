# Task 1 – Authentication API (MC101)

RESTful API i FastAPI for registrering, innlogging, info og sletting av **admins** og **users**.
Admins må bruke MFA, og koden sendes på e-post via Ethereal (SMTP).

## Endepunkter

| Metode | URL | Auth | Beskrivelse |
|---|---|---|---|
| POST | `/admin/register` | – | Registrer admin |
| POST | `/admin/request-mfa` | – | Sjekk passord, send MFA-kode på e-post |
| POST | `/admin/login` | – | E-post + passord + MFA-kode → token |
| GET | `/admin/info` | Bearer | Valider token, returner payload |
| DELETE | `/admin/` | Bearer | Slett egen admin-konto |
| POST | `/user/register` | – | Registrer user |
| POST | `/user/login` | – | E-post + passord → token |
| GET | `/user/info` | Bearer | Valider token, returner payload |
| DELETE | `/user/` | Bearer | Slett egen user-konto |

## Oppsett

```bash
conda create -n mc101 python=3.12
conda activate mc101
poetry install
cp .env.example .env        # fyll inn verdiene
docker compose up --build   # terminal 1
poetry run alembic revision --autogenerate -m "init"   # terminal 2, første gang
poetry run alembic upgrade head
```

Åpne http://localhost:8000/docs

Etter `poetry add <pakke>`: kjør `make poetry-export`, så Docker får oppdatert `requirements.txt`.

`smtplib` og `email` er en del av Pythons standardbibliotek og installeres ikke med Poetry.

## Designvalg

<!-- Fyll inn: hvorfor egne JWT-secrets for admin/user, hvorfor MFA-koden lagres hashet i DB med utløp og forsøksgrense, osv. -->
