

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
4. Docker

   " Boot up your docker "

   - Command 1: `docker compose build`, builds the docker based on docker-compose.yml
   - Command 2: `docker compose up`, starts up the app in containers
   - Command 3: `docker compose down`, stops the app using docker compose

5.