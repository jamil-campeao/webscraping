# Automação de Questionário GPTW com LLM

Este projeto automatiza o preenchimento do questionário Great Place to Work (GPTW) utilizando Selenium para navegação web e um LLM local (via Ollama) para interpretar as perguntas e sugerir respostas baseadas em um contexto fornecido.

## Pré-requisitos

Antes de começar, certifique-se de ter instalado:

1.  **Python 3.8+**
2.  **Google Chrome** instalado.
3.  **Ollama** instalado e rodando localmente.
    - Instale o Ollama em [ollama.com](https://ollama.com).
    - Baixe o modelo Llama 3.2 (3B):
      ```bash
      ollama pull llama3.2:3b
      ```
    - Certifique-se de que o servidor do Ollama está rodando (padrão em `http://localhost:11434`).

## Instalação

1.  Clone este repositório (ou baixe os arquivos).
2.  Crie um ambiente virtual (recomendado):
    ```bash
    python -m venv venv
    source venv/bin/activate  # Linux/Mac
    # ou
    venv\Scripts\activate  # Windows
    ```
3.  Instale as dependências:
    ```bash
    pip install -r requirements.txt
    ```

## Estrutura do Projeto

-   `automacao.py`: Contém a lógica de navegação e interação com a página do questionário usando Selenium.
-   `llm.py`: Configura a integração com o Ollama (LangChain) para processar as perguntas e gerar respostas.
-   `main2.ipynb`: Jupyter Notebook que orquestra a execução (login, navegação e chamada da automação).
-   `requirements.txt`: Lista de bibliotecas Python necessárias.
-   `respostas.json`: Arquivo onde as respostas geradas pelo LLM são salvas.

## Como Usar

A maneira mais fácil de rodar o projeto é através do Jupyter Notebook `main2.ipynb`.

1.  Abra o notebook:
    ```bash
    jupyter notebook main2.ipynb
    ```
    Ou abra-o no VS Code com a extensão Jupyter instalada.

2.  **Configuração de Login**:
    -   No notebook, localize a célula que preenche o email e senha.
    -   **Atenção**: Insira suas credenciais reais ou configure variáveis de ambiente para maior segurança.

3.  **Definição do Contexto**:
    -   Edite a variável `meu_contexto` na última célula. Este texto guiará o LLM sobre como responder as perguntas (ex: "Sou muito feliz na empresa, gosto dos benefícios...").

4.  **Execução**:
    -   Execute as células sequencialmente.
    -   O navegador Chrome abrirá e fará login.
    -   O script irá rolar pelas perguntas, enviar o texto para o LLM e clicar na resposta sugerida (1 a 5).

## Personalização

-   **Modelo LLM**: Para alterar o modelo, edite a variável `model_name` em `llm.py`.
-   **Prompt**: O prompt do sistema pode ser ajustado em `llm.py` para mudar a "personalidade" ou regras de resposta do assistente.

## Solução de Problemas

-   **Erro de Elemento não encontrado**: O layout do site pode ter mudado. Verifique os seletores XPath em `automacao.py`.
-   **Erro de Conexão com LLM**: Verifique se o Ollama está rodando (`ollama serve`) e se o modelo foi baixado corretamente.
