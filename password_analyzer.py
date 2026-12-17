import tkinter as tk
from tkinter import messagebox
import secrets
import string
import re

# Color Palette matching your current UI
BG_MAIN = "#0B1320"
BG_CARD = "#131E30"
BG_INPUT = "#263348"
ACCENT_BLUE = "#38BDF8"
ACCENT_HOVER = "#0284C7"
TEXT_PRIMARY = "#FFFFFF"
TEXT_SECONDARY = "#94A3B8"

class PassGuardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PASSGUARD | Password Analyzer")
        self.root.geometry("500x680")
        self.root.configure(bg=BG_MAIN)
        self.root.resizable(False, False)

        self.show_pass_var = tk.BooleanVar(value=False)
        self.setup_ui()

    def setup_ui(self):
        # Header
        tk.Label(
            self.root, text="PASSGUARD", font=("Segoe UI", 24, "bold"),
            fg=ACCENT_BLUE, bg=BG_MAIN
        ).pack(pady=(25, 2))

        tk.Label(
            self.root, text="PASSWORD STRENGTH ANALYZER", font=("Segoe UI", 9, "bold"),
            fg=TEXT_SECONDARY, bg=BG_MAIN
        ).pack(pady=(0, 20))

        # Main Card Container
        card = tk.Frame(self.root, bg=BG_CARD, padx=25, pady=25)
        card.pack(fill="x", padx=25)

        tk.Label(
            card, text="Analyze Your Password", font=("Segoe UI", 14, "bold"),
            fg=TEXT_PRIMARY, bg=BG_CARD
        ).pack(anchor="w")

        tk.Label(
            card, text="Enter a password to check its security.", font=("Segoe UI", 9),
            fg=TEXT_SECONDARY, bg=BG_CARD
        ).pack(anchor="w", pady=(2, 12))

        # Password Input Box
        self.pass_entry = tk.Entry(
            card, font=("Consolas", 12), bg=BG_INPUT, fg=TEXT_PRIMARY,
            insertbackground=TEXT_PRIMARY, relief="flat", show="*"
        )
        self.pass_entry.pack(fill="x", ipady=10)
        self.pass_entry.bind("<KeyRelease>", lambda e: self.analyze_password())

        # Controls Row: Show Password & Suggest Password
        controls_frame = tk.Frame(card, bg=BG_CARD)
        controls_frame.pack(fill="x", pady=(10, 15))

        tk.Checkbutton(
            controls_frame, text="Show password", variable=self.show_pass_var,
            command=self.toggle_password, font=("Segoe UI", 9),
            fg=TEXT_SECONDARY, bg=BG_CARD, selectcolor=BG_INPUT,
            activebackground=BG_CARD, activeforeground=TEXT_PRIMARY
        ).pack(side="left")

        suggest_btn = tk.Button(
            controls_frame, text="⚡ Suggest Strong Password",
            command=self.generate_strong_password, font=("Segoe UI", 9, "bold"),
            fg=ACCENT_BLUE, bg=BG_CARD, activeforeground=TEXT_PRIMARY,
            activebackground=BG_CARD, relief="flat", cursor="hand2"
        )
        suggest_btn.pack(side="right")

        # Analyze & Copy Buttons Row
        btn_frame = tk.Frame(card, bg=BG_CARD)
        btn_frame.pack(fill="x")

        tk.Button(
            btn_frame, text="ANALYZE PASSWORD", command=self.analyze_password,
            font=("Segoe UI", 10, "bold"), fg=BG_MAIN, bg=ACCENT_BLUE,
            activebackground=ACCENT_HOVER, relief="flat", cursor="hand2", pady=10
        ).pack(side="left", fill="x", expand=True, padx=(0, 5))

        tk.Button(
            btn_frame, text="COPY", command=self.copy_password,
            font=("Segoe UI", 10, "bold"), fg=TEXT_PRIMARY, bg=BG_INPUT,
            activebackground="#334155", relief="flat", cursor="hand2", pady=10, padx=15
        ).pack(side="right")

        # Results Section
        results_frame = tk.Frame(self.root, bg=BG_MAIN, padx=25)
        results_frame.pack(fill="x", pady=(25, 0))

        tk.Label(
            results_frame, text="ANALYSIS RESULTS", font=("Segoe UI", 9, "bold"),
            fg=TEXT_SECONDARY, bg=BG_MAIN
        ).pack(anchor="w")

        self.status_label = tk.Label(
            results_frame, text="WAITING FOR INPUT", font=("Segoe UI", 16, "bold"),
            fg=TEXT_PRIMARY, bg=BG_MAIN
        )
        self.status_label.pack(anchor="w", pady=(5, 10))

        # Custom Strength Bar
        self.bar_bg = tk.Frame(results_frame, bg=BG_INPUT, height=10)
        self.bar_bg.pack(fill="x")
        self.bar_fill = tk.Frame(self.bar_bg, bg=ACCENT_BLUE, height=10, width=0)
        self.bar_fill.place(x=0, y=0, relheight=1.0)

        # Checklist Section
        tk.Label(
            results_frame, text="SECURITY CHECKLIST", font=("Segoe UI", 9, "bold"),
            fg=TEXT_SECONDARY, bg=BG_MAIN
        ).pack(anchor="w", pady=(20, 8))

        self.checklist_box = tk.Frame(results_frame, bg=BG_CARD, padx=15, pady=15)
        self.checklist_box.pack(fill="x")

        self.criteria_labels = {}
        criteria_texts = {
            "length": "At least 12 characters long",
            "upper": "Contains uppercase letters (A-Z)",
            "lower": "Contains lowercase letters (a-z)",
            "digit": "Contains numbers (0-9)",
            "special": "Contains special characters (!@#$%^&*)"
        }

        for key, text in criteria_texts.items():
            lbl = tk.Label(
                self.checklist_box, text=f"○  {text}", font=("Segoe UI", 9),
                fg=TEXT_SECONDARY, bg=BG_CARD, anchor="w"
            )
            lbl.pack(fill="x", pady=2)
            self.criteria_labels[key] = (lbl, text)

    def toggle_password(self):
        self.pass_entry.config(show="" if self.show_pass_var.get() else "*")

    def generate_strong_password(self, length=16):
        # Guarantee at least one character from each category
        alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
        while True:
            password = ''.join(secrets.choice(alphabet) for _ in range(length))
            if (any(c.islower() for c in password)
                    and any(c.isupper() for c in password)
                    and any(c.isdigit() for c in password)
                    and any(c in "!@#$%^&*()-_=+" for c in password)):
                break

        # Auto-fill the entry box and show the password so the user can see it
        self.pass_entry.delete(0, tk.END)
        self.pass_entry.insert(0, password)
        self.show_pass_var.set(True)
        self.toggle_password()
        self.analyze_password()

    def copy_password(self):
        pwd = self.pass_entry.get()
        if pwd:
            self.root.clipboard_clear()
            self.root.clipboard_append(pwd)
            messagebox.showinfo("Copied", "Password copied to clipboard!")

    def analyze_password(self):
        pwd = self.pass_entry.get()
        if not pwd:
            self.status_label.config(text="WAITING FOR INPUT", fg=TEXT_PRIMARY)
            self.bar_fill.place(relwidth=0.0)
            for key, (lbl, text) in self.criteria_labels.items():
                lbl.config(text=f"○  {text}", fg=TEXT_SECONDARY)
            return

        checks = {
            "length": len(pwd) >= 12,
            "upper": bool(re.search(r"[A-Z]", pwd)),
            "lower": bool(re.search(r"[a-z]", pwd)),
            "digit": bool(re.search(r"\d", pwd)),
            "special": bool(re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=]", pwd))
        }

        score = sum(checks.values())

        # Update Checklist UI
        for key, passed in checks.items():
            lbl, text = self.criteria_labels[key]
            if passed:
                lbl.config(text=f"✔  {text}", fg="#4ADE80")
            else:
                lbl.config(text=f"✖  {text}", fg="#F87171")

        # Update Status & Progress Bar
        levels = {
            1: ("VERY WEAK", "#EF4444", 0.2),
            2: ("WEAK", "#F97316", 0.4),
            3: ("MODERATE", "#EAB308", 0.6),
            4: ("STRONG", "#22C55E", 0.8),
            5: ("VERY STRONG", "#38BDF8", 1.0)
        }
        status_text, color, width_pct = levels.get(score, ("VERY WEAK", "#EF4444", 0.1))
        self.status_label.config(text=status_text, fg=color)
        self.bar_fill.config(bg=color)
        self.bar_fill.place(relwidth=width_pct)

if __name__ == "__main__":
    root = tk.Tk()
    app = PassGuardApp(root)
    root.mainloop()
