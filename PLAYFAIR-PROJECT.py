import tkinter as tk
from tkinter import ttk, messagebox, font
import re


def generate_key_matrix(key):
    key = key.upper().replace("J", "I")
    seen = []
    for ch in key:
        if ch.isalpha() and ch not in seen:
            seen.append(ch)
    for ch in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if ch not in seen:
            seen.append(ch)
    matrix = [seen[i*5:(i+1)*5] for i in range(5)]
    return matrix

def find_position(matrix, char):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == char:
                return r, c
    return None

def prepare_text(text):
    text = text.upper().replace("J", "I")
    text = re.sub(r'[^A-Z]', '', text)
    prepared = []
    i = 0
    while i < len(text):
        a = text[i]
        if i + 1 < len(text):
            b = text[i + 1]
            if a == b:
                prepared.append(a)
                prepared.append('X')
                i += 1
            else:
                prepared.append(a)
                prepared.append(b)
                i += 2
        else:
            prepared.append(a)
            prepared.append('X')
            i += 1
    return prepared

def playfair_encrypt(plain, key):
    matrix = generate_key_matrix(key)
    pairs = prepare_text(plain)
    cipher = []
    for i in range(0, len(pairs), 2):
        r1, c1 = find_position(matrix, pairs[i])
        r2, c2 = find_position(matrix, pairs[i+1])
        if r1 == r2:
            cipher.append(matrix[r1][(c1+1) % 5])
            cipher.append(matrix[r2][(c2+1) % 5])
        elif c1 == c2:
            cipher.append(matrix[(r1+1) % 5][c1])
            cipher.append(matrix[(r2+1) % 5][c2])
        else:
            cipher.append(matrix[r1][c2])
            cipher.append(matrix[r2][c1])
    return ''.join(cipher)

def playfair_decrypt(cipher, key):
    matrix = generate_key_matrix(key)
    cipher = cipher.upper().replace("J", "I")
    cipher = re.sub(r'[^A-Z]', '', cipher)
    if len(cipher) % 2 != 0:
        cipher += 'X'
    pairs = [cipher[i:i+2] for i in range(0, len(cipher), 2)]
    plain = []
    for pair in pairs:
        r1, c1 = find_position(matrix, pair[0])
        r2, c2 = find_position(matrix, pair[1])
        if r1 == r2:
            plain.append(matrix[r1][(c1-1) % 5])
            plain.append(matrix[r2][(c2-1) % 5])
        elif c1 == c2:
            plain.append(matrix[(r1-1) % 5][c1])
            plain.append(matrix[(r2-1) % 5][c2])
        else:
            plain.append(matrix[r1][c2])
            plain.append(matrix[r2][c1])
    return ''.join(plain)


BG        = "#0d0f1a"
PANEL     = "#131629"
BORDER    = "#1e2240"
ACCENT    = "#00e5ff"
ACCENT2   = "#7b5ea7"
GREEN     = "#39ff14"
RED       = "#ff4d6d"
TEXT      = "#cdd6f4"
TEXT_DIM  = "#6c7086"
ENTRY_BG  = "#1a1d2e"


class PlayfairApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Playfair Cipher — Encrypt & Decrypt")
        self.geometry("880x700")
        self.resizable(True, True)
        self.configure(bg=BG)

        self._build_fonts()
        self._build_ui()

    def _build_fonts(self):
        self.f_title  = font.Font(family="Courier New", size=20, weight="bold")
        self.f_label  = font.Font(family="Courier New", size=10, weight="bold")
        self.f_entry  = font.Font(family="Courier New", size=11)
        self.f_btn    = font.Font(family="Courier New", size=11, weight="bold")
        self.f_matrix = font.Font(family="Courier New", size=12, weight="bold")
        self.f_small  = font.Font(family="Courier New", size=8)

    def _build_ui(self):
       
        header = tk.Frame(self, bg=BG, pady=10)
        header.pack(fill="x")

        tk.Label(header, text="⬡  PLAYFAIR CIPHER", font=self.f_title,
                 bg=BG, fg=ACCENT).pack()
        tk.Label(header, text="classical polygraphic substitution cryptosystem",
                 font=self.f_small, bg=BG, fg=TEXT_DIM).pack()

        sep = tk.Frame(self, bg=BORDER, height=1)
        sep.pack(fill="x", padx=20)

       
        content = tk.Frame(self, bg=BG)
        content.pack(fill="both", expand=True, padx=20, pady=10)
        content.columnconfigure(0, weight=3)
        content.columnconfigure(1, weight=2)

        left  = tk.Frame(content, bg=BG)
        right = tk.Frame(content, bg=BG)
        left.grid(row=0, column=0, sticky="nsew", padx=(0,10))
        right.grid(row=0, column=1, sticky="nsew")

       
        self._section(left, "KEY")
        self.key_var = tk.StringVar(value="MONARCHY")
        key_entry = tk.Entry(left, textvariable=self.key_var,
                             font=self.f_entry, bg=ENTRY_BG, fg=ACCENT,
                             insertbackground=ACCENT, relief="flat",
                             highlightthickness=1, highlightcolor=ACCENT,
                             highlightbackground=BORDER)
        key_entry.pack(fill="x", pady=(0,4))
        key_entry.bind("<KeyRelease>", lambda e: self._refresh_matrix())

        tk.Label(left, text="(J is treated as I  •  non-alpha chars ignored)",
                 font=self.f_small, bg=BG, fg=TEXT_DIM).pack(anchor="w", pady=(0,8))

        
        mode_row = tk.Frame(left, bg=BG)
        mode_row.pack(fill="x", pady=(0,8))
        self.mode = tk.StringVar(value="encrypt")
        tk.Radiobutton(mode_row, text="ENCRYPT", variable=self.mode, value="encrypt",
                       font=self.f_label, bg=BG, fg=GREEN, selectcolor=PANEL,
                       activebackground=BG, activeforeground=GREEN,
                       indicatoron=True).pack(side="left", padx=(0,20))
        tk.Radiobutton(mode_row, text="DECRYPT", variable=self.mode, value="decrypt",
                       font=self.f_label, bg=BG, fg=RED, selectcolor=PANEL,
                       activebackground=BG, activeforeground=RED,
                       indicatoron=True).pack(side="left")

        self._section(left, "INPUT TEXT")
        self.input_text = tk.Text(left, height=6, font=self.f_entry,
                                  bg=ENTRY_BG, fg=TEXT, insertbackground=TEXT,
                                  relief="flat", highlightthickness=1,
                                  highlightcolor=ACCENT, highlightbackground=BORDER,
                                  wrap="word")
        self.input_text.pack(fill="x")

        
        btn_row = tk.Frame(left, bg=BG)
        btn_row.pack(fill="x", pady=10)

        tk.Button(btn_row, text="▶  RUN", font=self.f_btn,
                  bg=ACCENT2, fg="white", relief="flat",
                  activebackground=ACCENT, activeforeground=BG,
                  cursor="hand2", padx=18, pady=6,
                  command=self._run).pack(side="left", padx=(0,8))
        tk.Button(btn_row, text="⟳  CLEAR", font=self.f_btn,
                  bg=BORDER, fg=TEXT_DIM, relief="flat",
                  activebackground=PANEL, activeforeground=TEXT,
                  cursor="hand2", padx=12, pady=6,
                  command=self._clear).pack(side="left")

        self._section(left, "OUTPUT TEXT")
        self.output_text = tk.Text(left, height=6, font=self.f_entry,
                                   bg=ENTRY_BG, fg=GREEN, insertbackground=GREEN,
                                   relief="flat", highlightthickness=1,
                                   highlightcolor=GREEN, highlightbackground=BORDER,
                                   wrap="word", state="disabled")
        self.output_text.pack(fill="x")

        tk.Button(left, text="⎘  Copy Output", font=self.f_small,
                  bg=BG, fg=TEXT_DIM, relief="flat",
                  activebackground=PANEL, activeforeground=TEXT,
                  cursor="hand2", pady=2,
                  command=self._copy).pack(anchor="e", pady=(4,0))

       
        self._section(right, "5×5 KEY MATRIX")
        self.matrix_frame = tk.Frame(right, bg=PANEL, bd=0,
                                     highlightthickness=1,
                                     highlightbackground=BORDER)
        self.matrix_frame.pack(pady=(0,12))
        self.matrix_cells = []
        for r in range(5):
            row_cells = []
            for c in range(5):
                lbl = tk.Label(self.matrix_frame, text="·",
                               font=self.f_matrix, width=3, height=1,
                               bg=PANEL, fg=TEXT, relief="flat",
                               padx=6, pady=6)
                lbl.grid(row=r, column=c, padx=2, pady=2)
                row_cells.append(lbl)
            self.matrix_cells.append(row_cells)

       
        self._section(right, "HOW IT WORKS")
        rules = [
            ("1.", "Build 5×5 grid from key (J→I)."),
            ("2.", "Split plaintext into digraphs."),
            ("3.", "If pair letters same → insert X."),
            ("4.", "Same row  → shift right (+1 col)."),
            ("5.", "Same col  → shift down  (+1 row)."),
            ("6.", "Rectangle → swap columns."),
        ]
        for num, rule in rules:
            row = tk.Frame(right, bg=BG)
            row.pack(fill="x", pady=1)
            tk.Label(row, text=num, font=self.f_small, bg=BG,
                     fg=ACCENT, width=3, anchor="e").pack(side="left")
            tk.Label(row, text=rule, font=self.f_small, bg=BG,
                     fg=TEXT_DIM, anchor="w").pack(side="left", padx=4)

       
        self.status_var = tk.StringVar(value="Ready.")
        status = tk.Label(self, textvariable=self.status_var,
                          font=self.f_small, bg=BORDER, fg=TEXT_DIM,
                          anchor="w", padx=10, pady=4)
        status.pack(fill="x", side="bottom")

        self._refresh_matrix()

    def _section(self, parent, title):
        tk.Label(parent, text=title, font=self.f_label,
                 bg=BG, fg=ACCENT).pack(anchor="w", pady=(8,2))

   
    def _refresh_matrix(self):
        key = self.key_var.get() or "A"
        try:
            matrix = generate_key_matrix(key)
            highlight_chars = []
            k = key.upper().replace("J","I")
            for ch in k:
                if ch.isalpha():
                    highlight_chars.append(ch)

            for r in range(5):
                for c in range(5):
                    ch = matrix[r][c]
                    self.matrix_cells[r][c].config(
                        text=ch,
                        fg=ACCENT if ch in highlight_chars else TEXT,
                        bg="#1a2040" if ch in highlight_chars else PANEL
                    )
        except Exception:
            pass

    def _run(self):
        key   = self.key_var.get().strip()
        raw   = self.input_text.get("1.0", "end").strip()
        mode  = self.mode.get()

        if not key:
            messagebox.showwarning("Missing Key", "Please enter a cipher key.")
            return
        if not raw:
            messagebox.showwarning("Missing Input", "Please enter some text to process.")
            return

        try:
            if mode == "encrypt":
                result = playfair_encrypt(raw, key)
               
                grouped = ' '.join(result[i:i+5] for i in range(0,len(result),5))
                label = "Encrypted"
                color = GREEN
            else:
                result = playfair_decrypt(raw, key)
                grouped = result
                label = "Decrypted"
                color = ACCENT

            self.output_text.config(state="normal", fg=color)
            self.output_text.delete("1.0", "end")
            self.output_text.insert("1.0", grouped)
            self.output_text.config(state="disabled")
            self.status_var.set(
                f"✔  {label} successfully  •  "
                f"Input: {len(re.sub(r'[^A-Za-z]','',raw))} chars  •  "
                f"Output: {len(result)} chars"
            )
        except Exception as ex:
            messagebox.showerror("Error", str(ex))
            self.status_var.set(f"✘  Error: {ex}")

    def _clear(self):
        self.input_text.delete("1.0", "end")
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.config(state="disabled")
        self.status_var.set("Cleared.")

    def _copy(self):
        text = self.output_text.get("1.0", "end").strip()
        if text:
            self.clipboard_clear()
            self.clipboard_append(text)
            self.status_var.set("✔  Output copied to clipboard.")
        else:
            messagebox.showinfo("Nothing to copy", "Output is empty.")


if __name__ == "__main__":
    app = PlayfairApp()
    app.mainloop()
