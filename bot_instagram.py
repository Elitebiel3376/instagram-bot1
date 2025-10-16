from instagrapi import Client
import openai
import os
import time

# === VARIÁVEIS DE AMBIENTE ===
IG_USERNAME = os.environ.get("IG_USERNAME")
IG_PASSWORD = os.environ.get("IG_PASSWORD")
OPENAI_KEY = os.environ.get("OPENAI_KEY")

openai.api_key = OPENAI_KEY

# === CONEXÃO COM INSTAGRAM ===
cl = Client()
cl.login(IG_USERNAME, IG_PASSWORD)

print("Bot iniciado! Rodando 24h...")

# === FUNÇÃO DE RESPOSTA ===
def responder_mensagem(pergunta):
    resposta = openai.ChatCompletion.create(
        model="gpt-5-mini",
        messages=[{"role": "user", "content": pergunta}]
    )
    return resposta['choices'][0]['message']['content']

# === LOOP PRINCIPAL ===
while True:
    try:
        inbox = cl.direct_threads()
        for thread in inbox:
            ultima_mensagem = thread.messages[-1].text
            # Ignora mensagens do próprio bot
            if thread.messages[-1].user_id != cl.user_id:
                resposta = responder_mensagem(ultima_mensagem)
                cl.direct_send(resposta, thread.id)
        time.sleep(10)  # Checa a cada 10 segundos
    except Exception as e:
        print("Erro:", e)
        time.sleep(15)  # Espera 15s antes de tentar de novo
