import PIL.Image
import textwrap
import pathlib
import google.generativeai as genai
from IPython.display import display
from IPython.display import Markdown

api_key = 'REMOVED_FOR_GITHUB'

GOOGLE_API_KEY=(api_key)

genai.configure(api_key=GOOGLE_API_KEY)

#Importação da imagem
img = PIL.Image.open(r"C:\Users\Nicolas\Downloads\image.png")

#Definições da geração do modelo
generation_config = {
    "candidate_count": 1, #Quantidade de respostas
    "temperature": 0 #Temperatura do modelo para gerar um texto, vai até 1, quanto maior, mais criativo o modelo vai ser
}

#Definições de segurança
safety_settings = {
    "HARASSMENT": "BLOCK_NONE", #Bloqueios
    "HATE": "BLOCK_NONE",
    "SEXUAL": "BLOCK_NONE",
    "DANGEROUS": "BLOCK_NONE"
}

model = genai.GenerativeModel(model_name='gemini-1.5-flash', generation_config=generation_config, safety_settings=safety_settings)

response = model.generate_content(["Vou te passar um comprovante de paCOMPANY_NAME e quero que você me traga tudo que está escrito, separando todas as informações por pipe '|'", img], stream=True)

response.resolve()
print(response.text)