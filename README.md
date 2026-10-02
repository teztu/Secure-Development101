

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

## How to run locally

Run from root

### 1.Conda env

```powershell
conda create -n mc101 python=3.12
```
Creates conda env

### 2. Aktiver miljøet

```powershell
conda activate mc101
```

`mc101` conda env is activated and is called in this example mc101

### 3. Install requisites using poetry

```powershell
poetry install
```

Poetry installs through `poetry.lock`. Message `No dependencies to install or update` means packages are installed

