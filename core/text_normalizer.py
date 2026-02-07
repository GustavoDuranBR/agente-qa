def normalize_text(text: str) -> str:
    """
    Normaliza texto de issues vindas de sistemas legados.
    Corrige os casos mais comuns de encoding quebrado sem
    arriscar perder informação técnica (stacktrace).
    """
    try:
        # Tentativa 1: corrigir latin1 -> utf-8
        fixed = text.encode("latin1").decode("utf-8")
        return fixed
    except Exception:
        pass

    try:
        # Tentativa 2: utf-8 seguro
        fixed = text.encode("utf-8", errors="ignore").decode("utf-8")
        return fixed
    except Exception:
        pass

    # Último recurso: retorna como veio
    return text
