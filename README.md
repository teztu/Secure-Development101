

# MC101 Task 1
API for a voting system built with FASTAPI.

Task 1 will:
 - Register and login for admin and users.( NAME/EMAIL/PASSWORD )
- JWT-Tokens after login
- MFA method through an ADMIN Route 
- Authentication by retrieving admin/user token and validating user and returning the payload.
- An endpoint that allows for admin/user deletion upon request.



## Prerequisites

- Conda
- Python 3.12 
- Poetry
- Git
- Docker
- Make

## How to init

1. init git
2. conda
   `conda create -n [NAME] python=[PYTHON-VERSION like 3.12 or 3.13 ...]`
3. poetry
   `poetry init`
   `poetry add PACKAGE`
   `poetry remove PACKAGE`
   `poetry install`
   `poetry update`
   `make poetry-export`
4. Dockker
   " Boot up your docker "
   `docker compose up -d --build`
   'docker compose ps'
   "Two images should be running, one for your API, and one for the PostgreSQL"
5. 