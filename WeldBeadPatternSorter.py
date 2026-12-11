import tkinter as tk

PATTERNS = [
    {
        "label": "Pattern A",
        "sub":   "(Undercut)",
        "correct": False,
        "bg":    "#FEE2E2",
        "fg":    "#7F1D1D",
        "kind":  "undercut",
    },
    {
        "label": "Pattern B",
        "sub":   "(Uniform Fillet)",
        "correct": True,
        "bg":    "#D1FAE5",
        "fg":    "#065F46",
        "kind":  "uniform",
    },
    {
        "label": "Pattern C",
        "sub":   "(Porosity)",
        "correct": False,
        "bg":    "#FEF3C7",
        "fg":    "#78350F",
        "kind":  "porosity",
    },
]


class WeldBeadPatternSorter(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Weld Bead Pattern Sorter [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)
        self._build_ui()

    # ──────────────────────────────────────────────────────────────────
    def _build_ui(self):
        # ── Header ──────────────────────────────────────────────────
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(18, 6))

        tk.Label(
            header,
            text="Weld Bead Pattern Sorter Lab",
            font=("Segoe UI", 16, "bold"),
            fg="#1E293B", bg="#F0F4F8",
        ).pack(anchor="w")
        tk.Label(
            header,
            text="Select the correct weld bead profile pattern that matches the engineering target.",
            font=("Segoe UI", 10),
            fg="#64748B", bg="#F0F4F8",
        ).pack(anchor="w")

        # ── White card ───────────────────────────────────────────────
        card = tk.Frame(self, bg="white", relief=tk.SOLID, bd=1)
        card.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 16))

        inner = tk.Frame(card, bg="white")
        inner.pack(fill=tk.BOTH, expand=True, padx=18, pady=14)

        # ── Target reference row ─────────────────────────────────────
        tk.Label(
            inner,
            text="▶  Target Reference: Uniform Fillet Weld (Type B)",
            font=("Segoe UI", 11, "bold"),
            fg="#1E293B", bg="white",
        ).pack(anchor="w", pady=(0, 6))

        target_canvas = tk.Canvas(
            inner, width=760, height=100,
            bg="#F8FAFC", highlightthickness=1, highlightbackground="#CBD5E1",
        )
        target_canvas.pack(anchor="w", pady=(0, 14))
        self._draw_target_bead(target_canvas, width=760, height=100)

        # ── Divider ──────────────────────────────────────────────────
        tk.Frame(inner, bg="#E2E8F0", height=1).pack(fill=tk.X, pady=(0, 14))

        tk.Label(
            inner,
            text="Choose the pattern that matches the target above:",
            font=("Segoe UI", 10),
            fg="#475569", bg="white",
        ).pack(anchor="w", pady=(0, 10))

        # ── Pattern buttons ──────────────────────────────────────────
        btn_row = tk.Frame(inner, bg="white")
        btn_row.pack(anchor="w")

        for p in PATTERNS:
            col_frame = tk.Frame(btn_row, bg="white")
            col_frame.pack(side=tk.LEFT, padx=(0, 16))

            # Mini preview canvas
            preview = tk.Canvas(
                col_frame, width=180, height=70,
                bg=p["bg"],
                highlightthickness=1, highlightbackground="#94A3B8",
            )
            preview.pack()
            self._draw_pattern_preview(preview, p["kind"])

            # Click button below preview
            btn = tk.Button(
                col_frame,
                text=f"{p['label']}\n{p['sub']}",
                command=lambda cor=p["correct"], lbl=p["label"]: self._check(cor, lbl),
                bg=p["bg"], fg=p["fg"],
                font=("Segoe UI", 9, "bold"),
                relief=tk.FLAT, bd=0,
                padx=10, pady=8,
                cursor="hand2",
                width=20,
            )
            btn.pack(fill=tk.X)

        # ── Status label ─────────────────────────────────────────────
        self.status_lbl = tk.Label(
            inner,
            text="Status:  Select a weld bead pattern above.",
            font=("Segoe UI", 10, "bold"),
            fg="#3B82F6", bg="white",
            anchor="w",
        )
        self.status_lbl.pack(anchor="w", pady=(18, 0))

    # ──────────────────────────────────────────────────────────────────
    def _draw_target_bead(self, canvas, width=760, height=100):
        """Uniform smooth fillet weld — the correct target."""
        # Base plate
        canvas.create_rectangle(20, height - 28, width - 20, height - 8,
                                 fill="#94A3B8", outline="#64748B", width=1)
        # Smooth uniform bead ovals
        bead_y_top = height - 62
        bead_y_bot = height - 28
        for x in range(28, width - 50, 26):
            canvas.create_oval(x, bead_y_top, x + 50, bead_y_bot,
                                fill="#F59E0B", outline="#D97706", width=1)
        canvas.create_text(
            width // 2, 12,
            text="Target:  Uniform Fillet Weld — consistent, smooth bead height along seam",
            font=("Segoe UI", 9),
            fill="#475569",
        )

    # ──────────────────────────────────────────────────────────────────
    def _draw_pattern_preview(self, canvas, kind: str):
        """Draw a mini weld bead shape for each defect/pattern type."""
        w, h = 180, 70
        base_top = h - 22
        # Base plate
        canvas.create_rectangle(8, base_top, w - 8, h - 8,
                                 fill="#94A3B8", outline="")

        if kind == "uniform":
            # Even bead
            for x in range(12, w - 18, 22):
                canvas.create_oval(x, base_top - 24, x + 38, base_top,
                                   fill="#F59E0B", outline="#D97706", width=1)

        elif kind == "undercut":
            # Bead with a dipping undercut line at the toe
            for x in range(12, w - 18, 22):
                canvas.create_oval(x, base_top - 20, x + 38, base_top,
                                   fill="#F59E0B", outline="#D97706", width=1)
            # Red undercut groove line
            pts = [12, base_top, 35, base_top + 6, 60, base_top - 4,
                   90, base_top + 7, 120, base_top - 3, 155, base_top + 5, w - 12, base_top]
            canvas.create_line(pts, fill="#DC2626", width=2, smooth=True)
            canvas.create_text(w // 2, 10, text="⚠ Undercut defect",
                               font=("Segoe UI", 7, "bold"), fill="#DC2626")

        elif kind == "porosity":
            # Bead with visible gas pores
            for x in range(12, w - 18, 22):
                canvas.create_oval(x, base_top - 20, x + 38, base_top,
                                   fill="#F59E0B", outline="#D97706", width=1)
            for px, py in [(30, base_top - 14), (60, base_top - 10),
                           (90, base_top - 16), (120, base_top - 11), (150, base_top - 13)]:
                canvas.create_oval(px, py, px + 9, py + 9,
                                   fill="#FEF3C7", outline="#92400E", width=1)
            canvas.create_text(w // 2, 10, text="⚠ Porosity (gas pores)",
                               font=("Segoe UI", 7, "bold"), fill="#92400E")

    # ──────────────────────────────────────────────────────────────────
    def _check(self, correct: bool, label: str):
        if correct:
            self.status_lbl.config(
                text=f"🎉  {label} selected — Correct! Weld bead quality accepted.",
                fg="#10B981",
            )
        else:
            self.status_lbl.config(
                text=f"❌  {label} selected — Incorrect! A defect was detected. Try again.",
                fg="#EF4444",
            )


if __name__ == "__main__":
    WeldBeadPatternSorter().mainloop()
