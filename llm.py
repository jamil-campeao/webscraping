import json
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

base_url = "http://localhost:11434"
model_name = "llama3.2:3b"
llm = ChatOllama(base_url=base_url, model=model_name, temperature=0)


class RespostaQuestionario(BaseModel):
    numero_pergunta: str = Field(description="O número da pergunta, ex: '1'")
    valor_resposta: str = Field(description="O valor da resposta escolhida, de '1' a '5'")

parser = JsonOutputParser(pydantic_object=RespostaQuestionario)

system_template = """Você é um assistente útil que ajuda a responder perguntas de múltipla escolha com base em um contexto fornecido.
Você DEVE responder APENAS com um objeto JSON válido, sem texto adicional."""

human_template = """
***Tarefa:***: Responda a pergunta do questionário com base no meu sentimento descrito no contexto.

***Contexto:***
{context}

***Pergunta:***
{question}

***Instruções:***
- Analise o contexto e escolha a opção que melhor se aplica (1 a 5).
- Responda no formato JSON: {{"numero_pergunta": "XX", "valor_resposta": "Y"}}

{format_instructions}
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_template),
    ("human", human_template)
])

# 4. Criação da Chain
chain = prompt | llm | parser

def save_answer_local(answer: dict) -> None:
    """Salva a resposta no arquivo JSON localmente."""
    try:
        with open("respostas.json", "a", encoding='utf-8') as f:
            json.dump(answer, f, ensure_ascii=False)
            f.write("\n")
    except Exception as e:
        print(f"Erro ao salvar resposta: {e}")

def ask_llm(context: str, question: str):
    """Envia a pergunta ao LLM e salva a resposta."""
    # print(f"Perguntando ao LLM: {question[:50]}...")
    try:
        response = chain.invoke({
            "context": context, 
            "question": question,
            "format_instructions": parser.get_format_instructions()
        })
        
        if response:
            save_answer_local(response)
            return response
            
    except Exception as e:
        print(f"Erro na chamada do LLM: {e}")
        return None

if __name__ == "__main__":
    ctx = "Eu gosto muito de trabalhar aqui, me sinto muito valorizado e seguro."
    q = "01. Eu recebo os equipamentos e recursos necessários para realizar meu trabalho"
    print(ask_llm(ctx, q))
