import google.generativeai as genai

def executa_gemini():
    """Executa análise de imagem usando o Gemini."""
    api_key = 'REMOVED_FOR_GITHUB'
    genai.configure(api_key=api_key)
        
    generation_config = {
        "candidate_count": 1,
        "temperature": 0
    }
    safety_settings = {
        "HARASSMENT": "BLOCK_NONE",
        "HATE": "BLOCK_NONE",
        "SEXUAL": "BLOCK_NONE",
        "DANGEROUS": "BLOCK_NONE"
    }

    model = genai.GenerativeModel(
        model_name='gemini-1.5-flash',
        generation_config=generation_config,
        safety_settings=safety_settings
    )

    response = model.generate_content( 
        [f"Por que o céu é azul?"], stream=True
    )
    response.resolve()

    resposta = response.text
    
    return resposta

resposta = executa_gemini()
print(resposta)