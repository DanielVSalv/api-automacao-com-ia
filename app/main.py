from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="API de Automação com IA", version="1.0.0")


class RequestInput(BaseModel):
    text: str = Field(min_length=3, max_length=5000)


class RequestResult(BaseModel):
    category: str
    priority: str
    suggested_action: str


KEYWORDS = {
    "financeiro": ("pagamento", "reembolso", "cobrança", "fatura"),
    "fraude": ("fraude", "golpe", "conta invadida"),
    "suporte": ("erro", "bug", "falha", "não funciona"),
}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/v1/requests", response_model=RequestResult)
def classify(payload: RequestInput):
    text = payload.text.lower()
    for category, terms in KEYWORDS.items():
        if any(term in text for term in terms):
            if category == "financeiro":
                priority = "alta" if "duplicado" in text or "reembolso" in text else "média"
                action = "Encaminhar para a equipe financeira"
            elif category == "fraude":
                priority = "crítica"
                action = "Bloquear transações suspeitas e abrir investigação"
            else:
                priority = "média"
                action = "Abrir chamado técnico"
            return RequestResult(category=category, priority=priority, suggested_action=action)
    return RequestResult(category="geral", priority="baixa", suggested_action="Solicitar mais contexto ao solicitante")
