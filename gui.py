import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from tkinter import ttk
import threading

from core.markdown_generator import MarkdownGenerator
from core.ai.qa_analyzer import QAAnalyzer
from core.test_case_factory import TestCaseFactory


class AgenteQAGUI(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Agente QA - Análise e Geração de Casos de Teste")
        self.geometry("900x780")

        # Estado interno
        self.current_test_cases = []
        self.testcase_vars = []

        self._build_interface()

    # ==========================================================
    # UI
    # ==========================================================

    def _build_interface(self):
        # ===== Texto da Issue =====
        tk.Label(self, text="Texto da Issue (obrigatório):").pack(anchor="w", padx=10)

        self.issue_text = scrolledtext.ScrolledText(self, height=9)
        self.issue_text.pack(fill="x", padx=10, pady=4)

        # ===== Diretório =====
        output_frame = tk.Frame(self)
        output_frame.pack(fill="x", padx=10, pady=4)

        tk.Label(output_frame, text="Diretório de saída:").pack(side="left")

        self.output_dir_var = tk.StringVar(value="outputs/test_cases")
        tk.Entry(output_frame, textvariable=self.output_dir_var, width=45).pack(
            side="left", padx=5
        )

        tk.Button(
            output_frame,
            text="Selecionar",
            command=self._select_output_dir
        ).pack(side="left")

        # ===== Resultado da Análise =====
        analysis_frame = tk.LabelFrame(self, text="Resultado da Análise")
        analysis_frame.pack(fill="x", padx=10, pady=6)

        analysis_frame.columnconfigure(0, weight=3)
        analysis_frame.columnconfigure(1, weight=1)

        # --- Dados ---
        data_frame = tk.Frame(analysis_frame)
        data_frame.grid(row=0, column=0, sticky="nsew", padx=5)

        tk.Label(data_frame, text="Issue identificada:").grid(row=0, column=0, sticky="w")
        self.issue_id_var = tk.StringVar(value="-")
        tk.Label(data_frame, textvariable=self.issue_id_var).grid(
            row=0, column=1, sticky="w"
        )

        lists_frame = tk.Frame(data_frame)
        lists_frame.grid(row=1, column=0, columnspan=2, sticky="nsew", pady=4)
        lists_frame.columnconfigure(0, weight=1)
        lists_frame.columnconfigure(1, weight=1)

        # Pontos críticos
        tk.Label(lists_frame, text="Pontos críticos:").grid(row=0, column=0, sticky="w")
        self.test_items_box = tk.Listbox(lists_frame, height=6)
        self.test_items_box.grid(row=1, column=0, sticky="nsew", padx=(0, 5))

        # Riscos
        tk.Label(lists_frame, text="Riscos:").grid(row=0, column=1, sticky="w")
        self.risks_box = tk.Listbox(lists_frame, height=6)
        self.risks_box.grid(row=1, column=1, sticky="nsew", padx=(5, 0))

        # --- Ações ---
        action_frame = tk.Frame(analysis_frame)
        action_frame.grid(row=0, column=1, sticky="ns", padx=10)

        tk.Button(
            action_frame,
            text="Analisar Issue",
            command=self._start_analysis,
            bg="#1565C0",
            fg="white",
            height=2,
            width=20,
        ).pack(pady=(5, 5))

        self.generate_button = tk.Button(
            action_frame,
            text="Gerar Casos de Teste",
            command=self._generate_cases,
            bg="#2E7D32",
            fg="white",
            height=2,
            width=20,
            state="disabled",
        )
        self.generate_button.pack()

        # ===== Barra de progresso =====
        progress_frame = tk.Frame(self)
        progress_frame.pack(fill="x", padx=10, pady=(0, 5))

        self.progress = ttk.Progressbar(progress_frame, mode="indeterminate")
        self.progress.pack(fill="x")

        # ===== Preview =====
        preview_frame = tk.LabelFrame(self, text="Preview dos Casos de Teste")
        preview_frame.pack(fill="x", padx=10, pady=6)

        self.tc_canvas = tk.Canvas(preview_frame, height=200)
        self.tc_canvas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(
            preview_frame, orient="vertical", command=self.tc_canvas.yview
        )
        scrollbar.pack(side="right", fill="y")

        self.tc_canvas.configure(yscrollcommand=scrollbar.set)

        self.tc_container = tk.Frame(self.tc_canvas)
        self.tc_canvas.create_window((0, 0), window=self.tc_container, anchor="nw")

        self.tc_container.bind(
            "<Configure>",
            lambda e: self.tc_canvas.configure(
                scrollregion=self.tc_canvas.bbox("all")
            ),
        )

        # ===== Seleção =====
        select_frame = tk.Frame(self)
        select_frame.pack(fill="x", padx=10, pady=4)

        tk.Button(
            select_frame,
            text="Marcar todos",
            command=self._select_all_testcases
        ).pack(side="left", padx=5)

        tk.Button(
            select_frame,
            text="Desmarcar todos",
            command=self._unselect_all_testcases
        ).pack(side="left")

        # ===== Log =====
        tk.Label(self, text="Status / Log:").pack(anchor="w", padx=10)
        self.log_area = scrolledtext.ScrolledText(self, height=5, state="disabled")
        self.log_area.pack(fill="x", padx=10, pady=(0, 8))

    # ==========================================================
    # Actions
    # ==========================================================

    def _select_output_dir(self):
        directory = filedialog.askdirectory()
        if directory:
            self.output_dir_var.set(directory)

    def _select_all_testcases(self):
        for var, _ in self.testcase_vars:
            var.set(True)

    def _unselect_all_testcases(self):
        for var, _ in self.testcase_vars:
            var.set(False)

    def _log(self, msg: str):
        self.log_area.configure(state="normal")
        self.log_area.insert(tk.END, msg + "\n")
        self.log_area.configure(state="disabled")
        self.log_area.see(tk.END)

    def _clear_analysis(self):
        self.issue_id_var.set("-")
        self.test_items_box.delete(0, tk.END)
        self.risks_box.delete(0, tk.END)

        for w in self.tc_container.winfo_children():
            w.destroy()

        self.testcase_vars.clear()
        self.current_test_cases.clear()
        self.generate_button.config(state="disabled")

    # ===================== IA FLOW =====================

    def _start_analysis(self):
        texto = self.issue_text.get("1.0", tk.END).strip()
        if not texto:
            messagebox.showwarning("Atenção", "O texto da issue é obrigatório.")
            return

        self._clear_analysis()
        self._log("🔍 Analisando issue com IA...")
        self.progress.start(10)

        thread = threading.Thread(
            target=self._analyze_issue_thread,
            args=(texto,),
            daemon=True
        )
        thread.start()

    def _analyze_issue_thread(self, texto: str):
        try:
            analyzer = QAAnalyzer()
            result = analyzer.analyze(texto)
            self.after(0, self._on_analysis_success, result)
        except Exception as e:
            self.after(0, self._on_analysis_error, e)

    def _on_analysis_success(self, ai_result: dict):
        self.progress.stop()

        self.issue_id_var.set(ai_result.get("issue_id", "SEM-ID"))
        self._log(f"Issue analisada: {ai_result.get('issue_id')}")

        for cp in ai_result.get("critical_points", []):
            self.test_items_box.insert(tk.END, cp["description"])

        for ca in ai_result.get("critical_analysis", []):
            self.risks_box.insert(tk.END, ca["risk"])

        self.current_test_cases = TestCaseFactory.from_ai_json(ai_result)
        self._render_testcase_preview()

        self.generate_button.config(state="normal")
        self._log("✅ Análise concluída com sucesso.")

    def _on_analysis_error(self, error: Exception):
        self.progress.stop()
        messagebox.showerror("Erro na análise", str(error))
        self._log(f"❌ Erro: {error}")

    # ===================== OUTPUT =====================

    def _generate_cases(self):
        selected = [tc for var, tc in self.testcase_vars if var.get()]
        if not selected:
            messagebox.showwarning("Atenção", "Nenhum caso selecionado.")
            return

        gen = MarkdownGenerator(output_dir=self.output_dir_var.get())
        for tc in selected:
            gen.generate(tc)

        messagebox.showinfo(
            "Concluído",
            f"{len(selected)} casos de teste gerados com sucesso."
        )
        self._log(f"{len(selected)} casos de teste gerados.")

    def _render_testcase_preview(self):
        for w in self.tc_container.winfo_children():
            w.destroy()

        self.testcase_vars.clear()

        for tc in self.current_test_cases:
            var = tk.BooleanVar()
            chk = tk.Checkbutton(
                self.tc_container,
                text=f"{tc.id} | {tc.titulo}",
                variable=var,
                anchor="w",
                justify="left",
            )
            chk.pack(fill="x", anchor="w")
            self.testcase_vars.append((var, tc))


if __name__ == "__main__":
    app = AgenteQAGUI()
    app.mainloop()
