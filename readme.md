# NPS quadraimob
## **Visão Geral**
Este caso de uso descreve a integração do portal de vendas com o sistema de NPS da quadraimob.
```mermaid
sequenceDiagram
    participant G as Gerenciador Portal
    participant S as Sistema de Vendas
    participant W as Webhook Service
    participant N as Sistema NPS
    participant C as Cliente
    
    G->>S: 1. Atualiza status para "processo_finalizado"
    S->>S: 2. Valida: Status anterior ≠ "processo_finalizado"
    S->>S: 3. Atualiza data_atualizacao
    S->>W: 4. Dispara webhook com payload completo
    Note over W: Inclui dados do cliente,<br>empreendimento e vendas
    W->>N: 5. Verifica se status = "processo_finalizado"
    N->>N: 6. Organiza fluxo NPS
    Note over N: Templates 
    N->>C: 7. Envia pesquisa NPS por e-mail/SMS/WhatsApp
    C-->>N: 8. Cliente responde pesquisa
```
## **Atores**
| Ator | Descrição | Responsabilidade |
|------|-----------|------------------|
| **Gerenciador do Portal de Vendas** | Secretaria/Administrador do sistema | Gerenciar os status da venda imobiliária |
| **Sistema de Webhook** | Serviço de eventos | Disparar payload para endpoints configurados |
| **Sistema de NPS** | Sistema de Net Promoter Score | Gerenciar envio de pesquisas de satisfação |
| **Cliente/Comprador** | Adquirente do imóvel | Receber e responder à pesquisa NPS |
### **Disparo do Webhook (api)**
**Endpoint do Webhook (api):** `POST {host}/api/v1/contacts`

**Headers:**
```http
Content-Type: application/json
X-API-Key: API_KEY
```
**Payload Completo:**
```json
{
  "fieldValues": {
    "email": "imogo@imogo.com.br",
    "nome": "Josué Juca Nonato",
    "id_venda": "venda-teste",
    "status": "Finalizada",
    "data_criacao": "15/06/2026",
    "data_atualizacao": "15/06/2026",
    "dados_empreendimento_nome": "Empreendimento X",
    "dados_empreendimento_unidade": "Unidade 101",
    "sexo": "Masculino",
    "telefone": "5511999999999",
  },
  "tags": [
    "portal"
  ]
}
```
## **Exemplo de Resposta do Webhook**
```json
{
  "id": "string",
  "fieldValues": {
    "email": "imogo@imogo.com.br",
    "nome": "Josué Juca Nonato",
    "id_venda": "venda-teste",
    "status": "Finalizada",
    "data_criacao": "15/06/2026",
    "data_atualizacao": "15/06/2026",
    "dados_empreendimento_nome": "Empreendimento X",
    "dados_empreendimento_unidade": "Unidade 101",
    "sexo": "Masculino",
    "telefone": "5511999999999",
  },
  "tags": [
    "portal"
  ],
  "createdAt": "2026-06-18T12:47:15.837Z",
  "updatedAt": "2026-06-18T12:47:15.837Z"
}
```

---

## **Códigos de Resposta HTTP**

| Código | Status | Descrição |
|--------|--------|-----------|
| `201` | Created | Contato criado com sucesso |
| `401` | Unauthorized | Autenticação inválida ou ausente |
| `409` | Conflict | Contato já existe (chave única) |
| `422` | Unprocessable Entity | Campos obrigatórios faltando |
| `500` | Internal Server Error | Erro desconhecido |
| `502` | Bad Gateway | Bad gateway |
