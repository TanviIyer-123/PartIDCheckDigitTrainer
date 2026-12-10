import tkinter as tk

class PartIDCheckDigitTrainer(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Part-ID Check Digit Trainer [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        self.id_var = tk.StringVar(value="1234")

        self._build_ui()

    def _build_ui(self):
        # Header
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(header, text="Part-ID Check Digit Trainer Lab",
                 font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8").pack(anchor="w")
        tk.Label(header, text="Enter a 4-digit part ID and calculate the checksum digit (Sum mod 10).",
                 font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8").pack(anchor="w")

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, padx=20, pady=20)
        panel.pack(fill=tk.BOTH, expand=True)

        # Algorithm description
        info_frame = tk.Frame(panel, bg="#F8FAFC", relief=tk.SOLID, bd=1)
        info_frame.pack(fill=tk.X, pady=(0, 20))
        tk.Label(info_frame,
                 text="Algorithm:  Check Digit = (D1 + D2 + D3 + D4) mod 10\n"
                      "Example:  ID = 2 5 3 1  →  Sum = 11  →  Check Digit = 1  →  Full ID: 2531-1",
                 font=("Segoe UI", 9), fg="#475569", bg="#F8FAFC",
                 justify="left", padx=12, pady=10).pack(anchor="w")

        # Input row
        input_row = tk.Frame(panel, bg="white")
        input_row.pack(anchor="w", pady=(0, 15))

        tk.Label(input_row, text="Enter Part ID (4 digits):",
                 font=("Segoe UI", 10, "bold"), fg="#475569", bg="white").pack(side=tk.LEFT, padx=(0, 10))

        entry = tk.Entry(input_row, textvariable=self.id_var,
                         font=("Segoe UI", 14), width=10,
                         relief=tk.SOLID, bd=1)
        entry.pack(side=tk.LEFT)
        entry.bind("<Return>", lambda e: self._calculate())

        # Visual digit breakdown canvas
        self.canvas = tk.Canvas(panel, width=790, height=90, bg="white", highlightthickness=0)
        self.canvas.pack(anchor="w", pady=(0, 10))

        # Buttons
        btn_row = tk.Frame(panel, bg="white")
        btn_row.pack(anchor="w", pady=10)

        tk.Button(btn_row, text="Calculate Checksum",
                  command=self._calculate,
                  bg="#3B82F6", fg="white",
                  font=("Segoe UI", 9, "bold"),
                  relief=tk.FLAT, padx=12, pady=8, cursor="hand2").pack(side=tk.LEFT, padx=(0, 10))

        tk.Button(btn_row, text="Clear",
                  command=self._clear,
                  bg="#E2E8F0", fg="#1E293B",
                  font=("Segoe UI", 9, "bold"),
                  relief=tk.FLAT, padx=12, pady=8, cursor="hand2").pack(side=tk.LEFT)

        self.status_lbl = tk.Label(panel, text="Status: Ready.",
                                   font=("Segoe UI", 10, "bold"), fg="#3B82F6", bg="white",
                                   wraplength=760, justify="left")
        self.status_lbl.pack(anchor="w", pady=(20, 0))

    def _draw_breakdown(self, digits, checksum):
        c = self.canvas
        c.delete("all")
        colors = ["#BFDBFE", "#A7F3D0", "#FDE68A", "#FECACA"]
        x = 20
        total = 0
        for idx, d in enumerate(digits):
            val = int(d)
            total += val
            c.create_rectangle(x, 10, x + 60, 70, fill=colors[idx], outline="#94A3B8")
            c.create_text(x + 30, 40, text=d, font=("Segoe UI", 22, "bold"), fill="#1E293B")
            c.create_text(x + 30, 80, text=f"+{val}", font=("Segoe UI", 9), fill="#64748B")
            x += 70

        # Equals sign
        c.create_text(x + 10, 40, text="=", font=("Segoe UI", 22, "bold"), fill="#64748B")
        x += 30

        # Sum box
        c.create_rectangle(x, 10, x + 70, 70, fill="#E0E7FF", outline="#818CF8")
        c.create_text(x + 35, 35, text=str(total), font=("Segoe UI", 20, "bold"), fill="#3730A3")
        c.create_text(x + 35, 60, text="Sum", font=("Segoe UI", 9), fill="#64748B")
        x += 90

        # mod 10
        c.create_text(x, 40, text="mod 10 =", font=("Segoe UI", 13), fill="#64748B")
        x += 90

        # Check digit box
        c.create_rectangle(x, 10, x + 70, 70, fill="#D1FAE5", outline="#10B981", width=2)
        c.create_text(x + 35, 35, text=str(checksum), font=("Segoe UI", 22, "bold"), fill="#065F46")
        c.create_text(x + 35, 60, text="Check ✓", font=("Segoe UI", 9), fill="#065F46")

    def _calculate(self):
        val = self.id_var.get().strip()
        if val.isdigit() and len(val) == 4:
            checksum = sum(int(c) for c in val) % 10
            self._draw_breakdown(list(val), checksum)
            self.status_lbl.config(
                text=f"✅  Checksum Digit: [{checksum}]     Full Barcode ID: {val}-{checksum}     Validated Successfully.",
                fg="#10B981")
        else:
            self.canvas.delete("all")
            self.status_lbl.config(
                text="⚠️ Error: Please enter exactly 4 numeric digits.", fg="#EF4444")

    def _clear(self):
        self.id_var.set("")
        self.canvas.delete("all")
        self.status_lbl.config(text="Status: Ready.", fg="#3B82F6")


if __name__ == "__main__":
    PartIDCheckDigitTrainer().mainloop()
