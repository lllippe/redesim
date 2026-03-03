import os

import requests
import base64


def autenticate_integra():

    # Essas variáveis deverão ser armazenadas em variáveis de ambiente para garantir a segurança
    CONSUMER_KEY = "CONSUMER_KEY"
    CONSUMER_SECRET = "CONSUMER_SECRET"
    CERT_PATH = "CERT_PATH"
    CERT_PASS = "CERT_PASS"

    AUTH_URL = "https://autenticacao.sapi.serpro.gov.br/authenticate"

    consumer_credentials = f"{CONSUMER_KEY}:{CONSUMER_SECRET}"
    encoded_credentials = base64.b64encode(consumer_credentials.encode()).decode()

    headers = {
        "Authorization": f"Basic {encoded_credentials}",
        "Role-Type": "TERCEIROS",
        "Content-Type": "application/x-www-form-urlencoded"
    }

    data = {
        "grant_type": "client_credentials"
    }

    print("Enviando requisição de autenticação...")
    try:
        response = requests.post(
            AUTH_URL,
            headers=headers,
            data=data,
            cert=(CERT_PATH, CERT_PASS),
            verify=True
        )

        if response.status_code == 200:
            print("Autenticação bem-sucedida!")
            response_json = response.json()
            print("Resposta recebida:")
            # print(response_json)

            bearer_token = response_json.get("access_token")
            jwt_token = response_json.get("jwt_token") 

            return bearer_token, jwt_token

        else:
            print(f"Falha na autenticação. Código de status: {response.status_code}")
            print(f"Mensagem de erro: {response.text}")

    except requests.exceptions.RequestException as e:
        print(f"Ocorreu um erro durante a requisição: {e}")
    except FileNotFoundError:
        print(f"Erro: O arquivo do certificado digital '{CERT_PATH}' não foi encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")
