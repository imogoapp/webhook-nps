import requests

# Ajuste o host e a chave de API conforme necessário

def test_nps(host="https://", api_key="sk_live_"):
	# Essa é a base do payload que será enviado para a API do NPS.
	payload = {
		"fieldValues": {
			"email": "contato@imogo.com.br",
			"nome": "Josué Juca",
			"id_venda": "venda-teste-safdaf",
			"status": "Finalizada",
			"data_criacao": "15/06/2026",
			"data_atualizacao": "15/06/2026",
			"dados_empreendimento_nome": "Empreendimento X",
			"dados_empreendimento_unidade": "Unidade 101",
			"sexo": "Masculino",
			"telefone": "5511999999999",
		},
		"tags": ["portal"],
	}
	# A tag "portal" é extremamente importante, pois ela inicia o fluxo de envio do NPS. Sem ela, o contato vai ser criado mas não iniciará o fluxo.    

	url = f"{host}/api/v1/contacts"	
        
	headers = {"X-API-Key": api_key}
	resp = requests.post(url, headers=headers, json=payload, timeout=30)
	resp.raise_for_status()
	return resp.json()

if __name__ == "__main__":
	result = test_nps()
	print(result)
