# HCJ Motors
<img width="900" alt="Homepage do HCJ Motors — tema escuro" src="docs/images/logo-hcj-black.png" />
![logo](static/images/logo-hcj-black.png)

<img width="1350" alt="Homepage do HCJ Motors — tema escuro" src="docs/images/homepage_black.png" />
![Tema escuro](static/images/homepage_black.png)

<img width="1350" alt="Homepage do HCJ Motors — tema claro" src="docs/images/homepage_white.png" />
![Tema claro](static/images/homepage_white.png)

## Descrição do projeto

O HCJ Motors é uma plataforma web desenvolvida para facilitar a compra e venda de veículos. O sistema permite que visitantes explorem um catálogo de veículos, realizem pesquisas, utilizem filtros e consultem informações detalhadas sobre os anúncios. O projeto também contempla a criação de contas, o gerenciamento de anúncios pelos vendedores e o contato entre compradores e vendedores por meio do WhatsApp.

## Funcionalidades

- Visualização da página inicial e do catálogo de veículos
- Pesquisa de veículos por palavra-chave (marca ou modelo)
- Filtro de veículos por localização, marca, modelo, ano, quilometragem e preço
- Visualização de informações detalhadas e galeria de imagens dos veículos
- Alternância entre os temas claro e escuro
- Cadastro de usuários
- Cadastro, edição e consulta dos próprios anúncios de veículos

### Funcionalidades previstas no diagrama de casos de uso

- Autenticação de usuários
- Visualização do perfil e edição de dados pessoais
- Contato com o vendedor pelo WhatsApp para usuários autenticados
- Pausa e reativação de anúncios
- Visualização do painel administrativo
- Consulta de usuários cadastrados e de anúncios publicados
- Remoção de anúncios irregulares pela administração

## Casos de uso

<img width="1200" alt="Diagrama de casos de uso do HCJ Motors" src="docs/images/HCJ_Motors_diagrama.drawio.png" />
![Casos de uso](static/images/HCJ_Motors_diagrama.drawio.png)

## Tecnologias utilizadas

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Jinja2 (templates HTML)
- CSV (armazenamento de dados)
- Pillow (processamento de imagens)

## Arquitetura do projeto

O sistema utiliza uma arquitetura cliente-servidor organizada em três camadas: apresentação, aplicação e armazenamento de dados.

<img width="1200" alt="Diagrama de casos de uso do HCJ Motors" src="docs/images/mermaid-diagram.png" />
![Arquitetura](static/images/mermaid-diagram.png)

- **Cliente:** interface web acessada pelo navegador.
- **Servidor:** processamento das requisições, regras de negócio, rotas Flask e renderização dos templates Jinja2.
- **Armazenamento:** persistência de dados em arquivos CSV e armazenamento de imagens dos veículos.

## Como executar

1. Clone o repositório

```bash
git clone https://github.com/JNN2/HCJ-Project-de-concessionria-carro.git
```

2. Entre na pasta

```bash
cd HCJ-Project-de-concessionria-carro
```

3. Crie um ambiente virtual

Windows:

```bash
python -m venv .venv
```

Ative:

```bash
.venv\Scripts\activate
```

4. Instale as dependências

```bash
pip install -r requirements.txt
```

5. Execute o projeto

```bash
python app.py
```

6. Abra o navegador em

```text
http://127.0.0.1:5000
```

## Autores

- Jailton Costa Bezerra
- Cauã de Vasconcelos Nascimento
- Henrique Fernandes de Araujo
- Zenildo de Melo Cezar Neto

