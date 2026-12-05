# Boundaries Data Platform

Plataforma de integração, tratamento, armazenamento e análise de dados desenvolvida para a **Boundaries LTDA, uma empresa fictícia do setor de cosméticos**.

O projeto simula um ambiente empresarial com operações de e-commerce, vendas, clientes, produtos, notas fiscais, estoque e financeiro. A proposta é construir uma estrutura de dados que represente desafios comuns de integração entre sistemas e análise de informações em uma empresa.

## Dashboard

O projeto conta com um dashboard desenvolvido no Google Data Studio para visualização e análise dos dados comerciais e operacionais.

**[Acessar dashboard — Boundaries | Business Intelligence](https://datastudio.google.com/reporting/c684bd71-bf10-409d-8d46-969315994d1d)**

## Objetivo

Desenvolver uma estrutura capaz de:

- Disponibilizar dados por meio de uma API REST;
- Automatizar processos de extração e integração;
- Realizar tratamento e transformação de dados;
- Centralizar informações em um banco de dados relacional;
- Organizar os dados para consultas e análises;
- Construir indicadores e dashboards para apoio à tomada de decisão.

## Arquitetura do projeto

A solução é organizada em quatro etapas principais:

1. **API REST:** disponibiliza os dados simulados da operação, desenvolvida em Python utilizando FastAPI.
2. **Integração e transformação:** fluxos no n8n realizam as requisições à API e utilizam JavaScript nos nodes Code para tratar e transformar os dados.
3. **Armazenamento:** os dados processados são enviados ao Supabase, utilizando PostgreSQL.
4. **Visualização:** os dados armazenados são utilizados na construção de dashboards no Google Data Studio.

### Fluxo de dados

```mermaid
flowchart TD
    A["API REST<br/>Python + FastAPI"] --> B["n8n<br/>Integração e automação"]
    B --> C["JavaScript<br/>Tratamento e transformação"]
    C --> D["Supabase<br/>PostgreSQL"]
    D --> E["Google Data Studio<br/>Dashboards e indicadores"]

    F["Docker Compose"] -.-> A
    F -.-> B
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

Os recursos contemplados incluem:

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

Os endpoints que disponibilizam coleções de registros possuem suporte à paginação.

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

Nos nodes Code, são utilizados scripts em JavaScript para executar operações de tratamento e transformação dos dados recebidos, preparando as informações para armazenamento no Supabase.

Essa etapa permite organizar os dados provenientes das diferentes fontes e disponibilizá-los para consultas e análises posteriores.

## Banco de dados e modelagem

Os dados processados são armazenados no Supabase, utilizando PostgreSQL.

A modelagem utiliza uma estrutura dimensional, organizada em duas tabelas de dimensões e três tabelas de fatos.

### Estrutura das tabelas

| Tabela | Tipo | Chave primária | Descrição |
|---|---|---|---|
| `dim_clientes` | Dimensão | `cliente_id_bi` | Dados cadastrais e geográficos dos clientes |
| `dim_produtos` | Dimensão | `produto_id_bi` | Informações e características dos produtos |
| `fato_pedidos` | Fato | `pedido_id_bi` | Informações comerciais, fiscais e logísticas dos pedidos |
| `fato_nf_itens` | Fato | `item_id_bi` | Informações dos itens das notas fiscais |
| `fato_titulos_receber` | Fato | `titulo_id_bi` | Informações financeiras dos títulos a receber |

### Diagrama de relacionamentos

```mermaid
erDiagram
    dim_clientes ||--o{ fato_pedidos : "cliente_id_bi"
    fato_pedidos ||--o{ fato_nf_itens : "pedido_id_bi"
    dim_produtos ||--o{ fato_nf_itens : "produto_id_bi"
    fato_pedidos ||--o{ fato_titulos_receber : "pedido_id_bi"

    dim_clientes {
        bigint cliente_id_bi PK
        bigint cliente_id_omie
        varchar nome
        varchar nome_fantasia
        varchar cidade
        varchar estado
        varchar bairro
    }

    dim_produtos {
        bigint produto_id_bi PK
        bigint produto_id_omie
        varchar sku
        varchar nome_produto
        varchar categoria
        numeric preco_atual
    }

    fato_pedidos {
        bigint pedido_id_bi PK
        bigint cliente_id_bi FK
        varchar canal_venda
        varchar subcanal_venda
        varchar projeto
        date data_pedido
        date data_faturamento
        numeric valor_total_nf
    }

    fato_nf_itens {
        bigint item_id_bi PK
        bigint pedido_id_bi FK
        bigint produto_id_bi FK
        varchar cfop
        numeric quantidade
        numeric valor_liquido_item
    }

    fato_titulos_receber {
        bigint titulo_id_bi PK
        bigint pedido_id_bi FK
        integer numero_parcela
        integer total_parcelas
        date data_vencimento
        numeric valor_titulo
        varchar status_titulo
    }
```

### Relacionamentos identificados

- `fato_pedidos.cliente_id_bi` → `dim_clientes.cliente_id_bi`
- `fato_nf_itens.pedido_id_bi` → `fato_pedidos.pedido_id_bi`
- `fato_nf_itens.produto_id_bi` → `dim_produtos.produto_id_bi`
- `fato_titulos_receber.pedido_id_bi` → `fato_pedidos.pedido_id_bi`

### Possibilidades de análise

A estrutura permite cruzar informações para análises como:

- Vendas por cliente, cidade e estado;
- Desempenho comercial por canal de venda;
- Faturamento por produto e categoria;
- Análise de itens de notas fiscais por CFOP;
- Valores financeiros e vencimentos de títulos;
- Relação entre pedidos, faturamento e contas a receber.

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
| API REST | http://localhost:8000 |
| Documentação Swagger | http://localhost:8000/docs |
| n8n | http://localhost:5678 |

O Supabase é utilizado como serviço externo e requer a configuração das credenciais de conexão no n8n.

## Próximas melhorias

- Aprimorar a qualidade e consistência dos dados disponibilizados pela API;
- Expandir o tratamento das informações financeiras;
- Ampliar a cobertura dos canais de venda;
- Evoluir a modelagem de dados;
- Desenvolver novos indicadores e dashboards;
- Aprimorar a documentação técnica.

## Sobre os dados

A Boundaries LTDA é uma empresa fictícia do setor de cosméticos, criada exclusivamente para fins educacionais e de desenvolvimento deste projeto.

Todos os dados utilizados são simulados e não representam informações reais de clientes, empresas ou transações comerciais.

## Autora

**Jaqueline M. Silva**

[GitHub](https://github.com/jaquelinemsilva)