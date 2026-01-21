import tkinter as tk
from tkinter import messagebox
# Import the logic class from the other file
from morse_logic import MorseTranslator


class MorseApp(tk.Tk):
    def __init__(self):
        super().__init__()

        # Initialize the backend logic
        self.translator = MorseTranslator()

        # Window Setup
        self.title("Professional Morse Translator")
        self.geometry("600x600")
        self.configure(bg="#f4f4f9")

        self._create_widgets()

    def _create_widgets(self):
        """Builds the GUI elements."""
        # Header
        header = tk.Label(self, text="Morse Code Translator", font=("Helvetica", 20, "bold"), bg="#f4f4f9", fg="#333")
        header.pack(pady=20)

        # Input Area
        tk.Label(self, text="Input:", bg="#f4f4f9", font=("Arial", 12)).pack(anchor="w", padx=20)
        self.input_text = tk.Text(self, height=6, width=60, font=("Consolas", 11), bd=2, relief="groove")
        self.input_text.pack(padx=20, pady=5)

        # Button Frame
        btn_frame = tk.Frame(self, bg="#f4f4f9")
        btn_frame.pack(pady=20)

        # Buttons (Using lambda to pass functions)
        self._create_btn(btn_frame, "Text → Morse", self.handle_encrypt, "#4CAF50")
        self._create_btn(btn_frame, "Morse → Text", self.handle_decrypt, "#008CBA")
        self._create_btn(btn_frame, "Clear", self.handle_clear, "#e53935")

        # Output Area
        tk.Label(self, text="Result:", bg="#f4f4f9", font=("Arial", 12)).pack(anchor="w", padx=20)
        self.output_text = tk.Text(self, height=6, width=60, font=("Consolas", 11), state="disabled", bg="#e8e8e8",
                                   bd=2, relief="sunken")
        self.output_text.pack(padx=20, pady=5)

    def _create_btn(self, parent, text, command, color):
        """Helper to create consistent styled buttons."""
        btn = tk.Button(parent, text=text, command=command, bg=color, fg="white",
                        font=("Arial", 11, "bold"), width=15, pady=5, bd=0, activebackground="#333")
        btn.pack(side=tk.LEFT, padx=10)

    def handle_encrypt(self):
        text = self.input_text.get("1.0", tk.END).strip()
        try:
            result = self.translator.text_to_morse(text)
            self._update_output(result)
        except ValueError:
            messagebox.showwarning("Warning", "Please enter text to translate.")

    def handle_decrypt(self):
        morse = self.input_text.get("1.0", tk.END).strip()
        try:
            result = self.translator.morse_to_text(morse)
            self._update_output(result)
        except ValueError:
            messagebox.showwarning("Warning", "Please enter Morse code to translate.")

    def handle_clear(self):
        self.input_text.delete("1.0", tk.END)
        self._update_output("")

    def _update_output(self, text):
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, text)
        self.output_text.config(state="disabled")