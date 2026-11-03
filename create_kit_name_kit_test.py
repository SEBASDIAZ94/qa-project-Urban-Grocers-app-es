import data
import sender_stand_request


def get_new_user_token():
    user_body = data.user_body.copy()
    response = sender_stand_request.post_new_user(user_body)
    return response.json()["authToken"]
    


def get_kit_body(name):
    return {
        "name": name
    }


def positive_assert(kit_body):
    auth_token = get_new_user_token()

    response = sender_stand_request.post_new_client_kit(
        kit_body,
        auth_token
    )

    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]



def negative_assert_code_400(kit_body):
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)

    assert response.status_code == 400


# Escenario 1
def test_create_kit_name_1_character():
    kit_body = get_kit_body("a")
    positive_assert(kit_body)


# Escenario 2
def test_create_kit_name_511_characters():
    kit_body = get_kit_body("A" * 511)
    positive_assert(kit_body)


# Escenario 3
def test_create_kit_name_0_characters():
    kit_body = get_kit_body("")
    negative_assert_code_400(kit_body)


# Escenario 4
def test_create_kit_name_512_characters():
    kit_body = get_kit_body("A" * 512)
    negative_assert_code_400(kit_body)


# Escenario 5
def test_create_kit_name_special_characters():
    kit_body = get_kit_body("\"№%@\",")
    positive_assert(kit_body)


# Escenario 6
def test_create_kit_name_spaces():
    kit_body = get_kit_body(" A Aaa ")
    positive_assert(kit_body)


# Escenario 7
def test_create_kit_name_numbers():
    kit_body = get_kit_body("123")
    positive_assert(kit_body)


# Escenario 8
def test_create_kit_name_missing_parameter():
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit({}, auth_token)

    assert response.status_code == 400


# Escenario 9
def test_create_kit_name_number_type():
    kit_body = {
        "name": 123
    }
    negative_assert_code_400(kit_body)

