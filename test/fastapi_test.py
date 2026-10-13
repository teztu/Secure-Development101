# Testing FastAPI applications using pytest and TestClient
import pytest
from fastapi.testclient import TestClient
#import httpx
from main import bank_app
# Assuming your FastAPI app is defined in main.py

from src.user.userSchema import UserRegData
from utils.constants import Endpoints

# client = httpx.Client(base_url="http://localhost:8000")  # This will create a test client for the voting_app
client = TestClient(bank_app)  # This will create a test client for the bank_app
#client = httpx.Client(base_url="http://localhost:8000")   # This will create a test client for the voting_app
## Using testclient assumes everything is running locally.
# However, even though th testclient is goign to use the same code as here,
# since we have done most of the setup for the app through the docker, it will
# miss those configs. As an exmaple, the database connection and url in the
# app config looks over the docker assuming the api is running inside the docker.
# however here, the testclient, if we use pytest command, will not run inside the
# docker.
# there are different methods to solve this,
# 1. Instead of using Testclient, we run docker app, and then use HTTP request for tests.
# This is simple, but will polute the dev db if we have huge ammounnt of test cases regulary.
# 2. We can make another composer for testing, with an isolated database specifically for testing
# but using the same api, and also adding a pytest service so it can have access to those things because
# pytest is running inside a container and the db name for test db service
# will autoamtically point to the test database.
#
def test_read_main():
    response = client.get(Endpoints.ROOT)
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Bank Account app!"}



# Add tests for admin registration, login, and other endpoints as needed.
# User fixtures and test cases where it is needed.

# Testing registration endpoints for users.
@pytest.mark.parametrize(
    "user_data",
    [
        UserRegData(
            email="user1@example.com",
            name="user1",
            address="address 69",
            password="password123",
        ),
        UserRegData(
            email="user2@example.com",
            name="user2",
            address="kristianiaroad 800",
            password="password1232",
        ),
    ]
)
def test_user_registration(user_data):
    payload = user_data.model_dump(exclude={"password"})
    payload["password"] = user_data.password.get_secret_value()
    response = client.post(Endpoints.USER + Endpoints.REGISTER, json=payload)
    assert response.status_code == 201


def test_account_registration():
    #checks if endpoint is protected
    response = client.post(Endpoints.ACCOUNT + Endpoints.ROOT)
    assert response.status_code == 401

def test_get_accounts():
    #checks if endpoint is protected.
    response = client.get(Endpoints.ACCOUNT + Endpoints.ROOT)
    assert response.status_code == 401
