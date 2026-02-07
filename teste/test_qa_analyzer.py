from core.ai.qa_analyzer import QAAnalyzer


if __name__ == "__main__":
    issue = """
    Issue DRHSSTPT-1724 - [RM] [QUIRONS] Evolução de APIs - PERSON
    Alterar envio do campo registration para null quando tipo for CANDIDATO.
    """

    analyzer = QAAnalyzer()
    result = analyzer.analyze(issue)

    print(result)
