from pathlib import Path
from models.test_case import TestCase


class MarkdownGenerator:
    """
    Gera arquivos Markdown a partir de TestCases.
    """

    def __init__(self, output_dir: str = "outputs/test_cases"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate(self, test_case: TestCase) -> Path:
        content = self._build_markdown(test_case)

        # Usa o identificador da issue no nome do arquivo, se existir
        if test_case.referencia_issue:
            safe_issue_id = test_case.referencia_issue.replace(" ", "_")
            filename = f"{safe_issue_id}_{test_case.id}.md"
        else:
            filename = f"{test_case.id}.md"

        file_path = self.output_dir / filename
        file_path.write_text(content, encoding="utf-8")

        return file_path

    # ----------------------------
    # Markdown builder
    # ----------------------------

    def _build_markdown(self, tc: TestCase) -> str:
        lines = []

        lines.append(f"# {tc.id} – {tc.titulo}")
        lines.append("")
        lines.append(f"**Objetivo:** {tc.objetivo}")
        lines.append("")

        if tc.referencia_issue:
            lines.append(f"**Issue de referência:** {tc.referencia_issue}")
            lines.append("")

        if tc.tipo:
            lines.append(f"**Tipo de teste:** {tc.tipo}")
        if tc.prioridade:
            lines.append(f"**Prioridade:** {tc.prioridade}")
        lines.append("")

        if tc.pre_condicoes:
            lines.append("## Pré-condições")
            for pc in tc.pre_condicoes:
                lines.append(f"- {pc}")
            lines.append("")

        lines.append("## Passos de teste")
        for step in tc.passos:
            lines.append(f"{step.ordem}. **Ação:** {step.acao}")
            lines.append(f"   - Resultado esperado: {step.resultado_esperado}")
        lines.append("")

        lines.append("## Resultado esperado final")
        lines.append(tc.resultado_esperado_final)
        lines.append("")

        lines.append("## Evidências")
        lines.append("- [ ] Print de tela")
        lines.append("- [ ] Log")
        lines.append("- [ ] Vídeo (se aplicável)")
        lines.append("")

        lines.append("## Resultado do teste")
        lines.append("- [ ] Passou")
        lines.append("- [ ] Falhou")
        lines.append("")

        lines.append("## Observações")
        lines.append("")

        return "\n".join(lines)
