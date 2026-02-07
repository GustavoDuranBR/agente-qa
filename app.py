import argparse
from pathlib import Path

from core.issue_parser import IssueParser
from core.test_case_builder import TestCaseBuilder
from core.markdown_generator import MarkdownGenerator


def main():
    parser = argparse.ArgumentParser(
        description="Agente QA - Geração automática de casos de teste"
    )

    parser.add_argument(
        "--issue",
        required=True,
        help="Caminho para o arquivo .txt contendo o texto da issue",
    )

    parser.add_argument(
        "--output",
        default="outputs/test_cases",
        help="Diretório de saída dos casos de teste (Markdown)",
    )

    args = parser.parse_args()

    issue_file = Path(args.issue)

    if not issue_file.exists():
        raise FileNotFoundError(f"Issue não encontrada: {issue_file}")

    # 1️⃣ Ler texto da issue
    texto_issue = issue_file.read_text(encoding="utf-8")

    # 2️⃣ Parse da issue
    issue = IssueParser().parse(texto_issue)

    if not issue.itens_testaveis:
        print("⚠️ Nenhum item testável identificado. Nenhum caso de teste gerado.")
        return

    # 3️⃣ Build dos casos de teste
    builder = TestCaseBuilder()
    test_cases = builder.build(issue)

    # 4️⃣ Geração dos arquivos Markdown
    generator = MarkdownGenerator(output_dir=args.output)

    print(f"\n📄 Issue identificada: {issue.id or 'SEM-ID'}")
    print(f"🧪 Casos de teste gerados: {len(test_cases)}\n")

    for tc in test_cases:
        path = generator.generate(tc)
        print(f"✔ Arquivo gerado: {path}")

    print("\n✅ Processo finalizado com sucesso.")


if __name__ == "__main__":
    main()
