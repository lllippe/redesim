📑 **Redesim API Integration (SERPRO) - PNRCONTADOR**

Este repositório contém uma implementação em Python utilizando Django REST Framework (DRF) para integração com o sistema PNRCONTADOR da Redesim (via APIs do SERPRO). O objetivo é automatizar a gestão de vínculos e processos de renúncia de contadores.

**🚀 Funcionalidades**

O script redesim.py disponibiliza três endpoints principais:

1. Consulta de Vínculos em Lote (RetornoConsultaPnrContadorView):
- Realiza a listagem completa de CNPJs vinculados a um escritório.
- **Lógica de Paginação**: Utiliza uma estrutura de repetição while que consome a API de forma iterativa baseada no lastCnpj até que todos os registros sejam recuperados.
- **Exportação**: Salva o resultado final em um arquivo .json estruturado.
2. **Solicitação de Renúncia** (RetornoRenunciaContadorView):
- Automatiza o envio de solicitações de renúncia de responsabilidade técnica para clientes específicos.
- Inclui a validação de ciência de declarações exigida pelo serviço SOLICRENUNCIA262.
3. **Consulta de Histórico de Renúncias** (ConsultarRenunciaContadorView):
- Permite filtrar e visualizar renúncias efetuadas dentro de um intervalo de datas (dtInicio e dtFim).

**🛠️ Tecnologias e Conceitos Aplicados**

- **Backend**: Python com Django REST Framework.
- **Integração**: Consumo de APIs REST (SERPRO) com autenticação via Bearer e JWT.
- **Manipulação de Dados**: Uso intenso de bibliotecas de serialização JSON para payload e persistência.
- **Segurança**: Implementação de BasicAuthentication e permissões de acesso IsAuthenticated.

**⚙️ Como Configurar**

1. Certifique-se de ter as credenciais do SERPRO configuradas no seu ambiente.
2. Importe as classes do redesim.py em suas views.py do Django.
3. Configure as rotas no urls.py para apontar para as classes de visualização.

  

Autor: Felipe Rossetto Pellizzari
LinkedIn: https://www.linkedin.com/in/felipe-pelissari/