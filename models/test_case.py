from typing import List, Optional
from pydantic import BaseModel, Field


class TestStep(BaseModel):
    ordem: int = Field(..., description="Ordem do passo")
    acao: str = Field(..., description="Ação executada pelo usuário ou sistema")
    resultado_esperado: str = Field(
        ..., description="Resultado esperado após a execução do passo"
    )


class TestCase(BaseModel):
    # Identificação
    id: Optional[str] = Field(None, description="Identificador do caso de teste")
    titulo: str = Field(..., description="Título do caso de teste")
    objetivo: str = Field(..., description="Objetivo do teste")

    # Contexto
    pre_condicoes: List[str] = Field(
        default_factory=list, description="Pré-condições para execução do teste"
    )

    # Execução
    passos: List[TestStep] = Field(
        default_factory=list, description="Passos para execução do teste"
    )

    # Resultado
    resultado_esperado_final: str = Field(
        ..., description="Resultado esperado ao final do teste"
    )

    # Classificação
    tipo: Optional[str] = Field(
        None, description="Tipo do teste: funcional, regressão, integração, etc"
    )
    prioridade: Optional[str] = Field(
        None, description="Prioridade do teste"
    )

    # Rastreabilidade
    referencia_issue: Optional[str] = Field(
        None, description="ID ou referência da issue"
    )

    class Config:
        extra = "ignore"
