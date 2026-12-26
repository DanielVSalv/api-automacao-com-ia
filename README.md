# API de Automação com IA

API REST para classificar e priorizar solicitações com um provedor de LLM substituível.

## Stack
- Python 3.11+
- FastAPI
- Pydantic
- Docker
- OpenAPI/Swagger

## Executar
```bash
docker compose up --build
```

Documentação: `http://localhost:8000/docs`

## Exemplo
```bash
curl -X POST http://localhost:8000/v1/requests \
  -H "content-type: application/json" \
  -d '{"text":"Meu pagamento foi duplicado e preciso de reembolso"}'
```
