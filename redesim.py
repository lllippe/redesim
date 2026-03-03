class RetornoConsultaPnrContadorView(APIView):
    def get(self, request, *args, **kwargs):
        try:
            cnpj_escritorio = 'cnpj_escritorio'
            tem_mais_paginas = True
            ultimo_cnpj_recebido = None
            todos_os_cnpjs = []

            bearer_token_obtido, jwt_token_obtido = autenticate_integra()

            id_sistema = "PNRCONTADOR"
            id_servico = "CONSVINCULOS261"

            while tem_mais_paginas:
                payload_dados = {
                    "pagination": {
                        "size": 50,
                        "lastCnpj": ultimo_cnpj_recebido
                    }
                }

                dados_consulta_str = json.dumps(payload_dados)

                resultado_consulta = consultar_api_serpro(
                    bearer_token_obtido, jwt_token_obtido, id_sistema,
                    id_servico, dados_consulta_str, cnpj_escritorio
                )

                if resultado_consulta and "dados" in resultado_consulta:

                    conteudo_pagina = json.loads(resultado_consulta["dados"])

                    cnpjs_da_pagina = conteudo_pagina.get("cnpjs", [])
                    todos_os_cnpjs.extend(cnpjs_da_pagina)

                    total_no_banco = conteudo_pagina.get("totalInTheDatabase", 0)
                    ultimo_cnpj_recebido = conteudo_pagina.get("lastCnpj")

                    if len(todos_os_cnpjs) >= total_no_banco or not cnpjs_da_pagina:
                        tem_mais_paginas = False
                    else:
                        time.sleep(0.1)
                else:
                    tem_mais_paginas = False

            nome_arquivo = f"todos_vinculos_{cnpj_escritorio}.json"

            dados_finais = {
                "cnpj_escritorio": cnpj_escritorio,
                "quantidade_total": len(todos_os_cnpjs),
                "vinculos": todos_os_cnpjs
            }

            with open(nome_arquivo, 'w', encoding='utf-8') as f:
                json.dump(dados_finais, f, ensure_ascii=False, indent=4)

            print(f"Sucesso! {len(todos_os_cnpjs)} CNPJs salvos em {nome_arquivo}.")

            return Response(dados_finais, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"erro": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]


class RetornoRenunciaContadorView(APIView):
    def get(self, request, *args, **kwargs):
        try:
            cnpj_escritorio = 'cnpj_escritorio'
            cnpj_cliente_alvo = self.kwargs['client']
            cpf_contador = 'cpf_contador'

            bearer_token_obtido, jwt_token_obtido = autenticate_integra()

            id_sistema = "PNRCONTADOR"
            id_servico = "SOLICRENUNCIA262"

            payload_dados = {
                "solicitacaoRenunciaContador": {
                    "cnpj": cnpj_cliente_alvo,
                    "cnpjEmpresaContabil": cnpj_escritorio,
                    "cpfPreenchedor": cpf_contador,
                },
                "cienciaDeclaracoes": True
            }

            dados_consulta_str = json.dumps(payload_dados)

            resultado_consulta = consultar_api_serpro(
                bearer_token_obtido, jwt_token_obtido, id_sistema,
                id_servico, dados_consulta_str, cnpj_escritorio
            )

            if resultado_consulta:
                status_resposta = str(resultado_consulta.get("status"))
                if status_resposta == "200":
                    print(f"Sucesso! Renuncia do CNPJ: {cnpj_cliente_alvo} efetuada.")
                    return Response(resultado_consulta, status=status.HTTP_200_OK)
                else:
                    msg = resultado_consulta.get("mensagens", "Erro desconhecido")
                    print(f"Falha na renuncia do CNPJ {cnpj_cliente_alvo}: {msg}")
                    return Response(resultado_consulta, status=status.HTTP_400_BAD_REQUEST)

            return Response({"erro": "Sem resposta do SERPRO"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        except Exception as e:
           return Response({"erro_interno": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]


class ConsultarRenunciaContadorView(APIView):
    def get(self, request, *args, **kwargs):
        cnpj_escritorio = 'cnpj_escritorio'
        dt_inicio = self.kwargs["dtInicio"]
        dt_fim = self.kwargs["dtFim"]

        bearer_token_obtido, jwt_token_obtido = autenticate_integra()

        id_sistema = "PNRCONTADOR"
        id_servico = "CONSRENUNCIA263"

        payload_dados = {
            "page": 0,
            "pageSize": 50,
            "dtInicio": dt_inicio,
            "dtFim": dt_fim
        }

        dados_consulta_str = json.dumps(payload_dados)

        resultado_consulta = consultar_api_serpro(
            bearer_token_obtido, jwt_token_obtido, id_sistema,
            id_servico, dados_consulta_str, cnpj_escritorio
        )

        if resultado_consulta:
            status_resposta = str(resultado_consulta.get("status"))
            if status_resposta == "200":
                print(f"Sucesso Consulta!")
                return Response(resultado_consulta.get("dados"), status=status.HTTP_200_OK)
            else:
                msg = resultado_consulta.get("mensagens", "Erro desconhecido")
                print(f"Falha consulta!")
                return Response(resultado_consulta, status=status.HTTP_200_OK)

    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]