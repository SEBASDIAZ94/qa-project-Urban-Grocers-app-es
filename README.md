# Proyecto Urban Grocers - Pruebas para la creación de kits

## Descripción del proyecto

Este proyecto contiene pruebas automatizadas para verificar la funcionalidad de creación de kits en la API de Urban Grocers.

El flujo automatizado realiza los siguientes pasos:

1. Crear un nuevo usuario.
2. Obtener el authToken generado para ese usuario.
3. Construir el cuerpo de la solicitud para crear un kit.
4. Enviar una solicitud autenticada a la API.
5. Validar la respuesta obtenida.

Las pruebas cubren escenarios positivos y negativos relacionados con el parámetro `name` al crear un kit.

## Tecnologías utilizadas

- Python 3
- Pytest
- Requests

## Estructura del proyecto

### configuration.py

Contiene la configuración del proyecto, incluyendo:

- URL principal del servidor.
- Endpoint para usuarios.
- Endpoint para kits.

### data.py

Contiene los datos de prueba utilizados durante la ejecución de las pruebas:

- Datos para crear usuarios.
- Datos para crear kits.
- Valores válidos e inválidos utilizados en los casos de prueba.

### sender_stand_request.py

Contiene las funciones encargadas de realizar las solicitudes HTTP a la API:

- Crear usuarios.
- Crear kits.
- Obtener respuestas del servidor.

### create_kit_name_kit_test.py

Contiene todas las pruebas automatizadas para verificar la creación de kits con diferentes valores del campo `name`.

## Funciones principales

### post_new_user()

Envía una solicitud para crear un nuevo usuario y devuelve la respuesta del servidor.

### get_new_user_token()

Crea un usuario y obtiene el token de autenticación necesario para las solicitudes posteriores.

### post_new_client_kit()

Envía una solicitud para crear un kit utilizando un token de autenticación válido.

### get_kit_body()

Genera el cuerpo de la solicitud para crear un kit utilizando diferentes valores para el campo `name`.

### positive_assert()

Verifica que:

- El código de respuesta sea 201.
- El campo `name` de la respuesta coincida con el enviado en la solicitud.

### negative_assert_code_400()

Verifica que el servidor devuelva el código 400 cuando se envían datos inválidos.

## Casos de prueba

Se validan los siguientes escenarios:

### Positivos

- 1 carácter.
- 511 caracteres.
- Espacios dentro del nombre.
- Caracteres especiales.
- Números como texto.

### Negativos

- 512 caracteres.
- 0 caracteres.
- Falta el parámetro `name`.
- Tipo de dato numérico.

## Instalación

Instala las dependencias necesarias:

```bash
pip install pytest requests

