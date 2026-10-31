# Prueba 1
kit_body_1 = {
    "name": "a"
}

# Prueba 2 (511 caracteres)
kit_body_2 = {
    "name": "A" * 511
}

# Prueba 3
kit_body_3 = {
    "name": ""
}

# Prueba 4 (512 caracteres)
kit_body_4 = {
    "name": "A" * 512
}

# Prueba 5
kit_body_5 = {
    "name": "\"№%@\","
}

# Prueba 6
kit_body_6 = {
    "name": " A Aaa "
}

# Prueba 7
kit_body_7 = {
    "name": "123"
}

# Prueba 8
kit_body_8 = {}
def positive_assert(name):
    kit_body = data.get_kit_body(name)

 
# Prueba 9
kit_body_9 = {
    "name": 123
}
def positive_assert(name):
    kit_body = data.get_kit_body(name)

    auth_token = sender_stand_request.get_new_user_token()

    response = sender_stand_request.post_new_kits(
        kit_body,
        auth_token
    )

    assert response.status_code == 201
    assert response.json()["name"] == name


def negative_assert_code_400(kit_body):
    auth_token = sender_stand_request.get_new_user_token()

    response = sender_stand_request.post_new_kits(
        kit_body,
        auth_token
    )

    assert response.status_code == 400
