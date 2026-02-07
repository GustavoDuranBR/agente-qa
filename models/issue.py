from typing import List, Optional
from pydantic import BaseModel, Field


class Evidence(BaseModel):
    tipo: str = Field(..., description="Tipo da evidência: vídeo, print, log, xml, etc")
    descricao: Optional[str] = Field(None, description="Descrição da evidência")
    referencia: Optional[str] = Field(None, description="Caminho ou identificador do arquivo")


class Issue(BaseModel):
    # Identificação
    id: Optional[str] = Field(None, description="ID da issue (Jira, Azure, GitHub, etc)")
    titulo: str = Field(..., description="Título resumido da demanda")
    descricao: str = Field(..., description="Descrição completa da demanda")

    # Classificação
    tipo: str = Field(..., description="Tipo da issue: bug, melhoria, tarefa, regressão")
    severidade: Optional[str] = Field(
        None, description="Severidade: baixa, média, alta, crítica"
    )
    prioridade: Optional[str] = Field(
        None, description="Prioridade: baixa, média, alta"
    )

    # Contexto
    sistema: Optional[str] = Field(None, description="Sistema ou produto afetado")
    modulo: Optional[str] = Field(None, description="Módulo ou área funcional")
    ambiente: Optional[str] = Field(None, description="Ambiente afetado")

    # Análise de negócio
    objetivo: Optional[str] = Field(
        None, description="Objetivo principal da demanda"
    )
    regras_negocio: List[str] = Field(
        default_factory=list, description="Regras de negócio explícitas ou implícitas"
    )

    # Qualidade
    riscos: List[str] = Field(
        default_factory=list, description="Riscos identificados"
    )
    itens_testaveis: List[str] = Field(
        default_factory=list, description="Pontos que precisam ser testados"
    )

    # Evidências
    evidencias: List[Evidence] = Field(
        default_factory=list, description="Evidências anexas"
    )

    # Metadados
    versao_afetada: Optional[str] = Field(None, description="Versão afetada")
    observacoes: Optional[str] = Field(None, description="Observações adicionais")

    class Config:
        extra = "ignore"
