# Raízes do Nordeste — Qualidade de Software

## Sobre o projeto

Projeto Multidisciplinar de Qualidade de Software do curso de Análise e Desenvolvimento de Sistemas — UNINTER.

O protótipo contempla o programa de fidelidade da rede Raízes do Nordeste, com foco na garantia da qualidade, execução de testes e acompanhamento de indicadores.

## Tecnologias utilizadas

- Python
- Streamlit
- SQLite
- Pytest
- Pytest-cov
- Locust
- Draw.io
- Microsoft Excel

## Organização do repositório

| Pasta | Descrição |
|---|---|
| Diagramas | Modelagem e arquitetura do sistema |
| Evidencias | Evidências e resultados dos testes |
| Metricas | Indicadores e relatórios de qualidade |
| Sistema | Código-fonte da aplicação |
| Testes | Scripts de testes automatizados |

## Instalação e execução local

### 1. Clonar o repositório

```bash
git clone https://github.com/GiovaniVitor1/raizes-do-nordeste-qa.git
cd raizes-do-nordeste-qa/Sistema
```

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

Ativar no Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Ativar no Linux ou macOS:

```bash
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 4. Inicializar o banco de dados

```bash
python dados_iniciais.py
```

Durante a inicialização, serão solicitadas senhas para os perfis de administrador e atendente, com no mínimo oito caracteres.

| Perfil | E-mail |
|---|---|
| Administrador | admin@raizes.test |
| Atendente | atendente@raizes.test |
| Cliente | Cadastro pela interface |

O banco de dados será criado localmente e não está disponibilizado no repositório por motivos de segurança.

### 5. Executar o sistema

```bash
python -m streamlit run app.py
```

Acesse no navegador:

http://localhost:8501

## Execução dos testes automatizados

A partir da pasta Sistema, execute:

```bash
python -m pytest ../Testes -v
```

Para verificar a cobertura da lógica de negócio:

```bash
python -m pytest ../Testes -v --cov=auth --cov=fidelidade --cov=pagamento --cov-report=term-missing
```

## Consulta aos materiais complementares

As evidências, planilhas e relatórios estão disponíveis nas respectivas pastas do repositório.

Para visualizar os relatórios HTML de cobertura, baixe o repositório completo e abra o arquivo index.html da pasta Cobertura ou Cobertura_Final, dentro de Metricas.

## Observações

- Os pagamentos são simulados.
- O sistema foi desenvolvido como protótipo acadêmico.
- Utilize exclusivamente dados fictícios.
- Existem melhorias pendentes no controle de acesso da camada de negócio, registradas na documentação do projeto.
- O protótipo não se destina à utilização em produção.

## Autor

Giovani Vitor

Análise e Desenvolvimento de Sistemas — UNINTER

2026
