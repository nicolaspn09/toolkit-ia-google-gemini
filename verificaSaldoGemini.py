import requests
import json

# Defina suas credenciais de API
api_key = 'REMOVED_FOR_GITHUB'

# Defina o endpoint da API
url = 'https://api.gemini.com/v1/balances'

# Cabeçalhos de autenticação
headers = {
    'Content-Type': 'application/json',
    'X-GEMINI-APIKEY': api_key,
    'X-GEMINI-PAYLOAD': '',
    'X-GEMINI-SIGNATURE': '',
}

# Faça a solicitação
response = requests.get(url, headers=headers)

# Verifique o status da resposta
if response.status_code == 200:
    # Parse o JSON da resposta
    balances = response.json()
    
    # Imprima os saldos dos tokens
    for balance in balances:
        print(f"Token: {balance['currency']}, Amount Available: {balance['amountAvailable']}")
else:
    print(f"Failed to fetch balances, status code: {response.status_code}")

