# Boundaries Data Platform

Plataforma de integração, tratamento e análise de dados desenvolvida para a **Boundaries LTDA, uma empresa fictícia do setor de cosméticos**.

O projeto simula um ambiente empresarial com operações de e-commerce, vendas, clientes, produtos, notas fiscais, estoque e financeiro. A proposta é construir um fluxo de dados que represente desafios comuns de integração e análise de informações em uma empresa.

## Objetivo

Desenvolver uma estrutura de dados capaz de integrar diferentes fontes, automatizar processos de extração e transformação, centralizar informações e disponibilizar dados para análises e indicadores de negócio.

## Arquitetura

A solução é organizada em quatro etapas principais:

1. **API REST:** disponibiliza os dados simulados da operação por meio de endpoints desenvolvidos em Python com FastAPI.
2. **Integração e transformação:** fluxos no n8n realizam as requisições à API e utilizam JavaScript nos nodes Code para tratar e transformar os dados.
3. **Armazenamento:** os dados processados são enviados ao Supabase, utilizando PostgreSQL.
4. **Visualização:** os dados armazenados são utilizados na construção de dashboards no Google Data Studio.

```mermaid
flowchart TD
    A[API REST - Python / FastAPI] --> B[n8n - Integração e automação]
    B --> C[JavaScript - Tratamento e transformação]
    C --> D[Supabase / PostgreSQL]
    D --> E[Google Data Studio]
    F[Docker Compose] -. Infraestrutura .-> A
    F -. Infraestrutura .-> B
```

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento da API REST |
| FastAPI | Framework para construção da API |
| JavaScript | Tratamento e transformação de dados nos nodes Code do n8n |
| n8n | Orquestração e automação dos fluxos de integração |
| PostgreSQL | Banco de dados relacional |
| Supabase | Plataforma de armazenamento e gerenciamento dos dados |
| SQL | Consultas e manipulação dos dados |
| Docker | Containerização dos serviços |
| Docker Compose | Orquestração do ambiente local |
| Google Data Studio | Visualização de dados e dashboards |
| Git e GitHub | Versionamento e documentação do projeto |

## Estrutura do projeto

```text
boundaries-data-platform/
│
├── api/
│   ├── data/
│   │   ├── clientes.json
│   │   ├── cupons.json
│   │   ├── manifest.json
│   │   ├── movimentacoes_estoque.json
│   │   ├── notas_fiscais.json
│   │   ├── notas_fiscais_recebidas.json
│   │   ├── pedidos.json
│   │   ├── produtos.json
│   │   ├── projetos.json
│   │   ├── reembolsos.json
│   │   ├── tabelas_preco.json
│   │   └── transportadoras.json
│   │
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
│
├── docker-compose.yml
├── .gitignore
└── README.md
```

## API REST

A API foi desenvolvida em Python utilizando FastAPI e disponibiliza dados fictícios por meio de endpoints REST.

A estrutura contempla informações relacionadas a:

- Pedidos;
- Notas fiscais;
- Produtos;
- Clientes;
- Transportadoras;
- Projetos;
- Notas fiscais recebidas;
- Reembolsos;
- Movimentações de estoque;
- Cupons;
- Tabelas de preço.

### Paginação

Os endpoints que disponibilizam coleções de registros possuem suporte à paginação, permitindo controlar a quantidade de dados retornados por requisição.

Parâmetros:

- `pagina`: número da página solicitada.
- `registros_por_pagina`: quantidade de registros por página, limitada a 100.

Exemplo de requisição:

```http
GET /api/v1/pedidos?pagina=1&registros_por_pagina=100
```

A resposta inclui os registros e metadados de paginação, como quantidade total de registros e número total de páginas.

A documentação interativa da API pode ser acessada pelo Swagger.

## Integração e transformação de dados

O n8n é responsável por orquestrar os fluxos de integração entre a API e o banco de dados.

Nos nodes Code, são utilizados scripts em JavaScript para executar operações de tratamento e transformação dos dados antes de sua persistência no Supabase.

Essa etapa permite organizar as informações recebidas da API e prepará-las para consultas e análises posteriores.

## Banco de dados

Os dados processados são armazenados no Supabase, utilizando PostgreSQL.

A estrutura contempla tabelas dimensionais e tabelas de fatos, incluindo:

- `dim_produtos`
- `dim_clientes`
- `fato_pedidos`
- `fato_nf_itens`
- `fato_titulos_receber`

A modelagem busca organizar as informações de forma a facilitar o cruzamento de dados e a construção de indicadores de negócio.

## Visualização e análise de dados

Os dados armazenados são utilizados na construção de dashboards no Google Data Studio.

A proposta é transformar os registros operacionais em informações que apoiem a análise de desempenho comercial e operacional, considerando diferentes canais de venda e aspectos da operação.

## Como executar o projeto

### Pré-requisitos

- Git;
- Docker Desktop;
- Docker Compose.

### Clonar o repositório

```bash
git clone https://github.com/jaquelinemsilva/boundaries-data-platform.git
cd boundaries-data-platform
```

### Iniciar os serviços

```bash
docker compose up --build -d
```

### Acessar os serviços

| Serviço | Endereço |
|---|---|
| API | http://localhost:8000 |
| Documentação Swagger | http://localhost:8000/docs |
| n8n | http://localhost:5678 |

O Supabase é utilizado como serviço externo e requer a configuração das credenciais de conexão no n8n.

## Próximas melhorias

- Aprimorar a qualidade e consistência dos dados disponibilizados pela API;
- Expandir o tratamento de informações financeiras;
- Ampliar a cobertura dos canais de venda;
- Evoluir a modelagem de dados;
- Desenvolver novos indicadores e dashboards;
- Aprimorar a documentação técnica.

## Sobre os dados

A Boundaries LTDA é uma empresa fictícia de cosméticos criada exclusivamente para fins educacionais e de desenvolvimento deste projeto.

Todos os dados utilizados são simulados e não representam informações reais de clientes, empresas ou transações comerciais.

## Autora

**Jaqueline M. Silva**

[GitHub](https://github.com/jaquelinemsilva)