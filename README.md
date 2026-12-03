# 🌵 Raízes do Nordeste — Qualidade de Software

## 1. Sobre o projeto

Projeto Multidisciplinar de Qualidade de Software do curso de Análise e Desenvolvimento de Sistemas — UNINTER.

O projeto contempla o desenvolvimento e a avaliação da qualidade de um protótipo do programa de fidelidade da rede de lanchonetes Raízes do Nordeste.

O objetivo é avaliar características como desempenho, segurança, confiabilidade, usabilidade, responsividade e manutenibilidade, por meio do planejamento e da execução de testes manuais e automatizados.

## 2. Funcionalidades implementadas

- Cadastro de clientes.
- Autenticação de usuários.
- Controle de acesso por perfil.
- Registro de compras.
- Simulação de pagamentos.
- Acúmulo de pontos.
- Consulta ao saldo de pontos.
- Resgate de recompensas.
- Cancelamento de compras.
- Estorno de pontos.
- Histórico de movimentações.
- Painel de indicadores gerenciais.

## 3. Tecnologias utilizadas

- Python
- Streamlit
- SQLite
- Pytest
- Pytest-cov
- Locust
- Draw.io
- Microsoft Excel
- Visual Studio Code
- Git e GitHub

## 4. Organização do repositório

| Pasta | Descrição |
|---|---|
| Diagramas | Diagramas de arquitetura, casos de uso, fluxogramas e modelagem do banco de dados |
| Evidencias | Capturas de tela, relatórios e resultados dos testes realizados |
| Metricas | Planilha de indicadores, arquivos CSV e relatórios de cobertura |
| Sistema | Código-fonte, configurações e dependências da aplicação |
| Testes | Scripts de testes automatizados e de desempenho |

## 5. Pré-requisitos

Para executar o projeto localmente, recomenda-se utilizar:

- Python 3.14.5.
- Visual Studio Code ou outro editor de código.
- Terminal PowerShell, Prompt de Comando ou equivalente.
- Navegador web.
- Conexão com a internet para instalação das dependências.
- Git, caso seja escolhida a opção de clonagem do repositório.

O procedimento de instalação e execução foi validado no Windows, utilizando Python 3.14.5.

Para verificar a versão instalada do Python:

```bash
python --version
```

## 6. Download do projeto

Existem duas formas de obter os arquivos.

### Opção A — Download pelo ZIP

Esta opção não exige a instalação do Git.

1. Acesse o repositório:

   https://github.com/GiovaniVitor1/raizes-do-nordeste-qa

2. Clique no botão Code.
3. Selecione Download ZIP.
4. Extraia todos os arquivos em uma pasta do computador.
5. Abra a pasta extraída no Visual Studio Code.
6. Abra um novo terminal.
7. Acesse a pasta Sistema:

```powershell
cd Sistema
```

Certifique-se de que o terminal esteja na pasta que contém os arquivos app.py e requirements.txt.

### Opção B — Clonagem pelo Git

Caso o Git esteja instalado, execute:

```bash
git clone https://github.com/GiovaniVitor1/raizes-do-nordeste-qa.git
cd raizes-do-nordeste-qa/Sistema
```

Após utilizar uma das opções, prossiga com a instalação.

## 7. Configuração do ambiente

### 7.1 Criar o ambiente virtual

A partir da pasta Sistema, execute:

```bash
python -m venv .venv
```

### 7.2 Ativar o ambiente virtual

No Windows, utilizando PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

No Windows, utilizando Prompt de Comando (CMD):

```cmd
.venv\Scripts\activate.bat
```

No Linux ou macOS:

```bash
source .venv/bin/activate
```

Após a ativação, a identificação (.venv) deverá aparecer no início da linha do terminal.

### 7.3 Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

Aguarde a conclusão da instalação antes de prosseguir.

Caso o PowerShell bloqueie a ativação do ambiente virtual, é possível utilizar diretamente o interpretador do ambiente criado:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Nesse caso, utilize .\.venv\Scripts\python.exe no lugar de python nos próximos comandos.

## 8. Inicialização do banco de dados

O banco de dados SQLite não está disponibilizado no repositório, evitando a publicação de registros de usuários e hashes de senhas.

Para criar o banco de dados e cadastrar os dados iniciais, execute:

```bash
python dados_iniciais.py
```

Durante a execução, serão solicitadas duas senhas:

- Senha do administrador.
- Senha do atendente.

As senhas deverão possuir pelo menos oito caracteres.

Por segurança, os caracteres digitados não serão exibidos no terminal.

Ao finalizar, será apresentada a mensagem:

    Dados iniciais cadastrados com sucesso!

O procedimento inicializará as tabelas, unidades, recompensas e usuários administrativos necessários ao funcionamento do protótipo.

### 8.1 Perfis de acesso

| Perfil | E-mail | Senha |
|---|---|---|
| Administrador | admin@raizes.test | Definida durante a inicialização |
| Atendente | atendente@raizes.test | Definida durante a inicialização |
| Cliente | Definido no cadastro | Definida no cadastro |

Não existem senhas administrativas fixas disponibilizadas no repositório.

O avaliador deverá utilizar as senhas criadas durante a inicialização.

## 9. Execução do sistema

Com o ambiente virtual ativo e o banco de dados inicializado, execute:

```bash
python -m streamlit run app.py
```

O sistema deverá abrir automaticamente no navegador.

Caso isso não aconteça, acesse:

http://localhost:8501

O tema personalizado da aplicação está configurado no arquivo:

    Sistema/.streamlit/config.toml

Para preservar a aparência original, mantenha essa pasta na estrutura do projeto.

## 10. Funcionalidades por perfil

### Administrador

- Registrar compras.
- Simular pagamentos.
- Cancelar compras.
- Consultar indicadores gerenciais do programa de fidelidade.

### Atendente

- Registrar compras.
- Simular pagamentos.
- Cancelar compras.

### Cliente

- Criar uma conta.
- Realizar login.
- Consultar o saldo de pontos.
- Resgatar recompensas.
- Consultar o histórico de movimentações.

## 11. Roteiro para teste funcional

O roteiro a seguir permite verificar as principais funcionalidades do protótipo em uma instalação nova.

### 11.1 Cadastrar um cliente

Na tela inicial, selecione a opção Criar conta.

Utilize dados fictícios, como:

| Campo | Informação sugerida |
|---|---|
| Nome | Cliente Teste |
| E-mail | cliente@raizes.test |
| Senha | Definir uma senha de teste |
| Consentimento | Marcar a opção de concordância |

Realize o cadastro e efetue o login.

Resultado esperado:

- Cadastro realizado com sucesso.
- Acesso ao painel do cliente.
- Saldo inicial de zero pontos.

### 11.2 Registrar uma compra

Saia da conta do cliente e entre como atendente.

Utilize o e-mail atendente@raizes.test e a senha definida durante a inicialização.

Registre uma compra com os seguintes dados:

| Campo | Informação |
|---|---|
| Código da compra | 1, caso ainda não utilizado |
| Cliente | Cliente cadastrado anteriormente |
| Unidade | Tatuí |
| Valor | R$ 150,00 |
| Pagamento | Aprovado |

Resultado esperado:

- Compra concluída com sucesso.
- Crédito de 150 pontos ao cliente.

### 11.3 Consultar saldo e resgatar recompensa

Saia da conta do atendente e entre novamente como cliente.

Confira o saldo de 150 pontos.

Selecione:

- Unidade: Recife.
- Recompensa: Tapioca.
- Pontuação necessária: 60 pontos.

Clique em Reservar.

Resultado esperado:

- Recompensa resgatada com sucesso.
- Desconto de 60 pontos.
- Saldo atualizado para 90 pontos.

Esse procedimento também permite verificar a utilização de pontos em diferentes unidades da rede.

### 11.4 Consultar o histórico

Na conta do cliente, acesse a aba Meu histórico.

As seguintes movimentações deverão estar disponíveis:

| Movimentação | Unidade | Pontos |
|---|---|---:|
| Crédito | Tatuí | +150 |
| Resgate | Recife | -60 |

Saldo esperado: 90 pontos.

### 11.5 Verificar o bloqueio por saldo insuficiente

Com o saldo de 90 pontos, tente resgatar o Combo café da manhã, que exige 150 pontos.

Resultado esperado:

- Resgate bloqueado.
- Mensagem de saldo insuficiente.
- Saldo mantido em 90 pontos.

### 11.6 Verificar o cancelamento da compra

Entre novamente como atendente ou administrador.

Acesse a opção Cancelar compra e selecione a compra registrada anteriormente.

Resultado esperado:

- Cancelamento realizado.
- Estorno dos 150 pontos recebidos.
- Registro do estorno no histórico.
- Saldo de -60 pontos, considerando as movimentações anteriores.

O saldo negativo será compensado pelas próximas compras do cliente.

### 11.7 Verificar o perfil administrador

Realize o login com:

    admin@raizes.test

Utilize a senha criada durante a inicialização.

Confira o painel de indicadores gerenciais e as informações sobre clientes cadastrados, compras concluídas, compras canceladas e recompensas resgatadas.

## 12. Execução dos testes automatizados

Antes de executar os testes no mesmo terminal, encerre o Streamlit pressionando Ctrl + C.

Certifique-se de que o ambiente virtual permaneça ativo e que o terminal esteja na pasta Sistema.

### 12.1 Executar todos os testes

```bash
python -m pytest ../Testes -v
```

### 12.2 Executar os testes com cobertura de código

```bash
python -m pytest ../Testes -v --cov=auth --cov=fidelidade --cov=pagamento --cov-report=term-missing
```

### 12.3 Executar testes individualmente

Testes unitários:

```bash
python -m pytest ../Testes/test_unitarios.py -v
```

Testes de integração da autenticação:

```bash
python -m pytest ../Testes/test_integracao_auth.py -v
```

Testes de integração do programa de fidelidade:

```bash
python -m pytest ../Testes/test_integracao_fidelidade.py -v
```

Testes de segurança:

```bash
python -m pytest ../Testes/test_seguranca.py -v
```

Testes de desempenho:

```bash
python -m pytest ../Testes/test_desempenho.py -v
```

## 13. Resultados da validação

Em 03/12/2026, foi realizada uma instalação independente a partir do arquivo ZIP disponibilizado no GitHub.

Foram verificados o processo de instalação, a inicialização do banco de dados, a aplicação do tema personalizado, os três perfis de acesso, o cadastro de clientes, o registro de compras, o resgate de recompensas, o histórico de movimentações e a execução dos testes automatizados.

### Resultados dos testes automatizados

| Indicador | Resultado |
|---|---:|
| Testes executados | 34 |
| Testes aprovados | 34 |
| Testes reprovados | 0 |
| Taxa de aprovação | 100% |
| Cobertura dos módulos avaliados | 90,28% |
| Tempo de execução observado | 12,47 segundos |

### Cobertura por módulo

| Módulo | Cobertura |
|---|---:|
| auth.py | 92,50% |
| fidelidade.py | 88,78% |
| pagamento.py | 100% |
| Total | 90,28% |

A cobertura foi calculada considerando 130 instruções executadas de um total de 144 instruções nos três módulos avaliados.

A cobertura não representa a totalidade do código da aplicação.

O tempo de execução poderá variar conforme o equipamento e as condições do ambiente de teste.

## 14. Testes de carga e estresse

O projeto também disponibiliza um script para execução de testes utilizando a ferramenta Locust.

A partir da pasta Sistema, com o ambiente virtual ativo, é possível executar os seguintes cenários.

### 14.1 Teste de carga

```bash
python -m locust -f ../Testes/locustfile.py --headless -u 10 -r 2 -t 1m
```

Configuração:

- 10 usuários virtuais.
- Entrada de 2 usuários por segundo.
- Duração de 1 minuto.

### 14.2 Teste de estresse

```bash
python -m locust -f ../Testes/locustfile.py --headless -u 100 -r 10 -t 2m
```

Configuração:

- 100 usuários virtuais.
- Entrada de 10 usuários por segundo.
- Duração de 2 minutos.

Os testes avaliam as operações de consulta de saldo e histórico de movimentações na camada de negócio.

Não correspondem a testes completos de sessões HTTP ou de navegação simultânea na interface do Streamlit.

Os resultados de desempenho podem variar conforme o ambiente utilizado.

## 15. Consulta aos materiais complementares

### Diagramas

Disponíveis na pasta [Diagramas](./Diagramas).

### Evidências dos testes

Disponíveis na pasta [Evidencias](./Evidencias).

A pasta contém capturas de tela, relatórios HTML, arquivos XML e evidências dos testes manuais e automatizados.

### Métricas e indicadores

Disponíveis na pasta [Metricas](./Metricas).

A pasta contém:

- Planilha de indicadores de qualidade.
- Resultados dos testes de carga.
- Resultados dos testes de estresse.
- Relatórios de cobertura de código.

### Relatórios de cobertura

Os relatórios HTML estão disponíveis em:

    Metricas/Cobertura/index.html
    Metricas/Cobertura_Final/index.html

Para visualizar os relatórios corretamente, recomenda-se baixar o repositório completo, extrair os arquivos e abrir o respectivo index.html no navegador.

## 16. Solução de problemas comuns

### Python não reconhecido

Verifique se o Python está instalado e configurado nas variáveis de ambiente do sistema operacional.

### Dependência não encontrada

Confira se o ambiente virtual está ativo e execute novamente:

```bash
python -m pip install -r requirements.txt
```

### Nenhum cliente cadastrado

Em uma instalação nova, é necessário cadastrar um cliente antes de registrar compras.

### Erro ao localizar app.py ou requirements.txt

Confira se o terminal está aberto dentro da pasta Sistema.

### Porta 8501 ocupada

Execute o sistema utilizando outra porta:

```bash
python -m streamlit run app.py --server.port 8502
```

Nesse caso, acesse:

http://localhost:8502

### Tema diferente do original

Verifique a existência do arquivo:

    Sistema/.streamlit/config.toml

Execute o Streamlit a partir da pasta Sistema e confira as configurações de tema do navegador da aplicação.

## 17. Observações e limitações

- O sistema foi desenvolvido como protótipo acadêmico.
- Os pagamentos são simulados.
- Devem ser utilizados exclusivamente dados fictícios.
- O banco de dados é criado localmente.
- As senhas são definidas durante a inicialização.
- Existem melhorias pendentes no controle de acesso da camada de negócio, registradas na documentação do projeto.
- A disponibilidade mensal não foi medida em ambiente de produção.
- O protótipo não se destina à utilização comercial.
- A instalação foi validada no Windows. Outros sistemas operacionais não foram validados.
- O GitHub é utilizado para disponibilização do código-fonte e dos materiais complementares, não para execução online da aplicação.

## 18. Autor

**Giovani Vitor Gabriel Oliveira**

Análise e Desenvolvimento de Sistemas — UNINTER

Projeto Multidisciplinar de Qualidade de Software

2026
