import configuration
import data
import requests


def post_new_user():
    return requests.post(
        configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
        json=data.user_body,
        headers=data.Headers
    )
def post_new_kits(kit_body, auth_token):
    current_headers=data.Headers.copy()
    current_headers["Authorization"] = "Bearer" + auth_token
    return requests.post(configuration.URL_SERVICE + configuration.KITS_PATH,
                         json=kit_body,
                         headers=current_headers
                         )
