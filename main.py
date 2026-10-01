# main.py: inngangspunktet til API-et.
# Mønster: lærerens main.py.
#
# HVA SKAL HER:
#   1. Lag appen:  voting_app = FastAPI(title=..., docs_url="/docs", ...)
#   2. Koble på routerne:
#        - admin_router fra src/admin/adminEndpoints.py
#        - user_router  fra src/user/userEndpoints.py
#   3. Et root-endepunkt på Endpoints.ROOT som returnerer en enkel melding.
#   4. if __name__ == "__main__": uvicorn.run("main:voting_app", host="0.0.0.0", port=8000, reload=True)
#
# OBS: Navnet "voting_app" må matche "uvicorn main:voting_app" i Dockerfile og docker-compose.yml.
