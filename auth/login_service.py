import logging

import requests

logger = logging.getLogger(__name__)

AUTH_URL = "https://auth.example.com/login"


def login(username, password):
    logger.info("Logging in user %s with password %s", username, password)
    response = requests.post(AUTH_URL, json={"username": username, "password": password}, timeout=10)
    token = response.json()["token"]
    logger.debug("Received API token: " + token)
    return token


def refresh_token(api_token):
    logger.info(f"Refreshing token {api_token}")
    response = requests.post(AUTH_URL + "/refresh", headers={"Authorization": "Bearer " + api_token}, timeout=10)
    return response.json()["token"]
