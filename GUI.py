import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from functions import frequency_sweep, find_optimum, calculate_frequency_point
BG = "#F1F5F9"
CARD = "#FFFFFF"
HEADER = "#0F2A43"
TEXT = "#1E293B"
MUTED = "#64748B"
ACCENT = "#0D9488"
ACCENT_DARK = "#0F766E"
HIGHLIGHT = "#F59E0B"
SECTIONS = [
    ("Source", [
        ("Vs", "Vs (V)"),
        ("f", "f (Hz)")
    ]),
    ("Transmitter", [
        ("L1", "L1 (H)"),
        ("C1", "C1 (F)"),
        ("R1", "R1 (ohm)")
    ]),
    ("Receiver", [
        ("L2", "L2 (H)"),
        ("C2", "C2 (F)"),
        ("R2", "R2 (ohm)"),
        ("RL", "RL (ohm)")
    ]),
    ("Coupling and sweep", [
        ("k", "k (0 to 1)"),
        ("f_min", "f_min (Hz)"),
        ("f_max", "f_max (Hz)"),
        ("step", "step (Hz)")
    ])
]
EXAMPLE = {
    "Vs": "10",
    "f": "50",
    "L1": "0.1",
    "C1": "100e-6",
    "R1": "1",
    "L2": "0.1",
    "C2": "100e-6",
    "R2": "1",
    "RL": "10",
    "k": "0.2",
    "f_min": "20",
    "f_max": "100",
    "step": "1"}
LABELS = {
    "frequency": ("Frequency", "Hz"),
    "efficiency": ("Efficiency", "%"),
    "primary_current": ("I1", "A"),
    "secondary_current": ("I2", "A"),
    "input_power": ("Pin", "W"),
    "output_power": ("Pout", "W")}
def format_result(data):
    lines = []
    for key, value in data.items():
        name, unit = LABELS.get(key, (key, ""))
        if isinstance(value, complex):
            value = abs(value)
        if isinstance(value, (int, float)):
            value = round(value, 4)
        lines.append(str(name) + ": " + str(value) + " " + unit)
    return "\n".join(lines)
def run_gui(results=None, best_result=None):
    window = tk.Tk()
    window.title("Wireless Power Transfer Simulator")
    window.geometry("1150x700")
    window.configure(bg=BG)
    # Header
    header = tk.Frame(window, bg=HEADER)
    header.pack(fill="x")
    tk.Label(
        header,
        text="Wireless Power Transfer Simulator",
        bg=HEADER,
        fg="white",
        font=("Segoe UI", 16, "bold")
    ).pack(anchor="w", padx=18, pady=10)
    # Main body
    body = tk.Frame(window, bg=BG)
    body.pack(fill="both", expand=True, padx=12, pady=12)
    # Input section
    left = tk.Frame(body, bg=CARD, padx=14, pady=8)
    left.pack(side="left", fill="y")
    entries = {}
    row = 0
    for title, fields in SECTIONS:
        tk.Label(
            left,
            text=title,
            bg=CARD,
            fg=ACCENT_DARK,
            font=("Segoe UI", 10, "bold")
        ).grid(row=row, column=0, columnspan=2,
               sticky="w", pady=(6, 1))
        row += 1
        for name, label in fields:
            tk.Label(
                left,
                text=label,
                bg=CARD,
                fg=TEXT,
                font=("Segoe UI", 9)
            ).grid(row=row, column=0, sticky="w", padx=(0, 8))
            box = tk.Entry(
                left,
                width=12,
                bg=BG,
                fg=TEXT,
                relief="flat",
                highlightthickness=1,
                highlightbackground="#CBD5E1",
                highlightcolor=ACCENT,
                font=("Segoe UI", 10) )
            box.grid(row=row, column=1, pady=1)
            entries[name] = box
            row += 1
    # Results section
    right = tk.Frame(body, bg=CARD, padx=14, pady=12, width=230)
    right.pack(side="right", fill="y")
    right.pack_propagate(False)
    tk.Label(
        right,
        text="Best result",
        bg=CARD,
        fg=HIGHLIGHT,
        font=("Segoe UI", 12, "bold")
    ).pack(anchor="w")
    best_label = tk.Label(
        right,
        text="-",
        bg=CARD,
        fg=TEXT,
        justify="left",
        wraplength=200,
        font=("Consolas", 11)
    )
    best_label.pack(anchor="w", pady=(4, 18))
    tk.Label(
        right,
        text="At your frequency",
        bg=CARD,
        fg=ACCENT_DARK,
        font=("Segoe UI", 12, "bold")
    ).pack(anchor="w")
    point_label = tk.Label(
        right,
        text="-",
        bg=CARD,
        fg=TEXT,
        justify="left",
        wraplength=200,
        font=("Consolas", 11)
    )
    point_label.pack(anchor="w", pady=4)
    # Graph section
    fig = Figure(figsize=(5, 4), facecolor=CARD)
    ax = fig.add_subplot(111)
    canvas = FigureCanvasTkAgg(fig, master=body)
    canvas.get_tk_widget().pack(
        side="left",
        fill="both",
        expand=True,
        padx=12 )
    def style_axes():
        ax.set_title(
            "Efficiency vs Frequency",
            color=TEXT,
            fontweight="bold")
        ax.set_xlabel("Frequency (Hz)", color=MUTED)
        ax.set_ylabel("Efficiency (%)", color=MUTED)
        ax.tick_params(colors=MUTED)
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        canvas.draw()
    def show(sweep, best, point=None):
        best_label.config(text=format_result(best))
        if point is not None:
            point_label.config(text=format_result(point))
        else:
            point_label.config(text="-")
        x = []
        y = []
        for result in sweep:
            x.append(result["frequency"])
            y.append(result["efficiency"])
        ax.clear()
        ax.plot(x, y, color=ACCENT, linewidth=2.5)
        ax.fill_between(x, y, color=ACCENT, alpha=0.12)
        ax.scatter(
            [best["frequency"]],
            [best["efficiency"]],
            color=HIGHLIGHT,
            s=70,
            zorder=3
        )
        style_axes()
    def read_inputs():
        values = {}
        bad = []
        for name, box in entries.items():
            try:
                values[name] = float(box.get().strip())
            except ValueError:
                bad.append(name)
        if bad:
            raise ValueError(
                "Fill these boxes with numbers:\n" + ", ".join(bad)
            )

        positive_values = ["f", "L1", "L2", "C1", "C2", "f_min", "step"]

        for name in positive_values:

            if values[name] <= 0:
                raise ValueError(name + " must be greater than 0")

        if values["f_max"] <= values["f_min"]:
            raise ValueError("f_max must be greater than f_min")

        if values["k"] < 0 or values["k"] > 1:
            raise ValueError("k must be between 0 and 1")

        values["vs"] = values.pop("Vs")
        values["Rl"] = values.pop("RL")

        return values

    def calculate(event=None):

        try:
            values = read_inputs()

            sweep = frequency_sweep(
                values,
                values["f_min"],
                values["f_max"],
                values["step"]
            )

            if isinstance(sweep, str):
                raise ValueError(sweep)

            point = calculate_frequency_point(values, values["f"])

            if isinstance(point, str):
                raise ValueError(point)

            best = find_optimum(sweep)

            show(sweep, best, point)

        except Exception as error:
            messagebox.showerror(
                "Check your inputs",
                str(error)
            )

    def clear():

        for box in entries.values():
            box.delete(0, "end")

        best_label.config(text="-")
        point_label.config(text="-")

        ax.clear()
        style_axes()

    def fill_example():

        for name, value in EXAMPLE.items():

            entries[name].delete(0, "end")
            entries[name].insert(0, value)

    def add_button(text, command, color):

        tk.Button(
            left,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground=HEADER,
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 10, "bold")
        ).grid(
            row=add_button.row,
            column=0,
            columnspan=2,
            sticky="ew",
            pady=(5, 0)
        )

        add_button.row += 1

    add_button.row = row

    add_button("Calculate", calculate, ACCENT)
    add_button("Example values", fill_example, HEADER)
    add_button("Clear", clear, MUTED)

    window.bind("<Return>", calculate)

    style_axes()

    if results:
        try:
            show(results, best_result)

        except Exception as error:
            messagebox.showerror("Error", str(error))

    window.mainloop()


if __name__ == "__main__":
    run_gui()