import requests

def get_jwt(url: str, user: str, user_pass: str) -> str | None:
        auth_body = { "username": user, "password": user_pass }
        resp = requests.post(url, json=auth_body)
        return resp.json().get('jwt', None)

