import requests


def consultar_api_serpro(bearer_token, jwt_token, id_sistema, id_servico, dados_consulta, cnpj_contribuinte):
    """
    Realiza a consulta à API do Integra Contador usando os tokens de acesso.

    Args:
        bearer_token (str): O token Bearer (access_token) obtido na autenticação.
        jwt_token (str): O JWT token (id_token) obtido na autenticação.

    Returns:
        dict: O JSON de resposta da API em caso de sucesso, ou None em caso de falha.
    """

    URL_CONSULTA = "https://gateway.apiserpro.serpro.gov.br/integra-contador/v1/Consultar" #observar na documentação se será Consultar, Declarar, Emitir, etc.

    headers = {
        "Authorization": f"Bearer {bearer_token}",
        "Content-Type": "application/json",
        "jwt_token": jwt_token
    }

    payload = {
        "contratante": {
            "numero": "cnpj_escritorio",
            "tipo": 2
        },
        "autorPedidoDados": {
            "numero": "cnpj_escritorio",
            "tipo": 2
        },
        "contribuinte": {
            "numero": cnpj_contribuinte,
            "tipo": 2
        },
        "pedidoDados": {
            "idSistema": id_sistema,  # "DCTFWEB", "PGDASD", "DCTFWEB", "PNRCONTADOR", etc
            "idServico": id_servico,  # "CONSXMLDECLARACAO38", "CONSDECCOMPLETA33", "CONSXMLDECLARACAO38", "CONSVINCULOS261", etc
            "versaoSistema": "1.0",
            "dados": dados_consulta
        }
    }

    print("Enviando requisição de consulta à API...")
    try:
        response = requests.post(
            URL_CONSULTA,
            headers=headers,
            json=payload
        )

        if response.status_code == 200:
            print("Consulta bem-sucedida!")
            return response.json()
        elif response.status_code == 403:
            print("Consulta bem-sucedida!")
            return response.json()
        else:
            print(f"Falha na consulta. Código de status: {response.status_code}")
            print(f"Mensagem de erro: {response.text}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Ocorreu um erro durante a requisição de consulta: {e}")
        return None
