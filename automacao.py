from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import re


def marcar_respostas_com_llm(driver, contexto, llm_callback):
    """
    Percorre as perguntas, consulta o LLM e marca a resposta sugerida.
    
    Args:
        driver: Instância do WebDriver.
        contexto: Texto descrevendo o sentimento/contexto para o LLM.
        llm_callback: Função que aceita (contexto, pergunta) e retorna dict {'valor_resposta': 'X'}.
    """
    print(f"Iniciando marcação via LLM. Contexto: {contexto[:50]}...")

    # Encontra todos os parágrafos que podem ser enunciados de perguntas
    elementos_texto = driver.find_elements(By.XPATH, "//p[contains(@class, 'chakra-text')]")
    
    perguntas_processadas = 0
    
    for p in elementos_texto:
        texto_pergunta = p.text.strip()
        # Verifica se o texto começa com número seguido de ponto
        match = re.match(r'^(\d+)\.', texto_pergunta)
        
        if match:
            numero_pergunta = match.group(1)
            perguntas_processadas += 1
            
            print(f"Processando pergunta {numero_pergunta}...")
            
            try:
                # Chama o LLM
                resposta_llm = llm_callback(contexto, texto_pergunta)
                
                if resposta_llm and 'valor_resposta' in resposta_llm:
                    valor_escolhido = resposta_llm['valor_resposta']
                    print(f"LLM sugeriu: {valor_escolhido}")
                    
                    # Encontra o input radio correspondente
                    xpath_radio = f"./following-sibling::div//label[.//input[@value='{valor_escolhido}']]"
                    opcao = p.find_element(By.XPATH, xpath_radio)
                    
                    # Scroll e Click
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", opcao)
                    time.sleep(0.5) # Delay maior para não sobrecarregar o LLM/Browser
                    opcao.click()
                else:
                    print(f"LLM não retornou uma resposta válida para a pergunta {numero_pergunta}.")
                    
            except Exception as e:
                print(f"Erro ao processar pergunta {numero_pergunta}: {e}")

    print(f"Concluído! {perguntas_processadas} perguntas processadas via LLM.")

