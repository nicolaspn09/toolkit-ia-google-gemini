#Python -m pip install -U google-generativeai

import textwrap
import pathlib
import google.generativeai as genai
from IPython.display import display
from IPython.display import Markdown

api_key = 'REMOVED_FOR_GITHUB'

GOOGLE_API_KEY=(api_key)

genai.configure(api_key=GOOGLE_API_KEY)

#Lista os modelos disponíveis
# for m in genai.list_models():
#   if 'generateContent' in m.supported_generation_methods:
#     print(m.name)

###Texto
#Definições da geração do modelo
generation_config = {
    "candidate_count": 1, #Quantidade de respostas
    "temperature": 1 #Temperatura do modelo para gerar um texto, vai até 1, quanto maior, mais criativo o modelo vai ser
}

#Definições de segurança
safety_settings = {
    "HARASSMENT": "BLOCK_NONE", #Bloqueios
    "HATE": "BLOCK_NONE",
    "SEXUAL": "BLOCK_NONE",
    "DANGEROUS": "BLOCK_NONE"
}

#Definição do modelo
model = genai.GenerativeModel(model_name="gemini-1.5-flash", generation_config=generation_config, safety_settings=safety_settings)

#Gera a pergunta
#response = model.generate_content("Me fale por que o céu é azul")

#Printa a resposta
#print(response.text)

#Começa um chat
chat = model.start_chat(history=[])

#Espera o usuário digitar algo
print("--------------------------------------------------------")
prompt = input("Esperando prompt: ")
print("--------------------------------------------------------")

while prompt != "Sair":
    response = chat.send_message(prompt)
    print(response.text)

    print("--------------------------------------------------------")
    prompt = input("Esperando prompt: ")
    print("--------------------------------------------------------")