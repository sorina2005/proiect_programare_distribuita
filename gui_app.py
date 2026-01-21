import customtkinter as ctk
from tkinter import messagebox
import threading
import time
from morse_logic import MorseTranslator

# Configurare Temă Generală
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")


class MorseApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.translator = MorseTranslator()

        self.title("Morse Master Station")
        self.geometry("650x750")

        # Grid Layout Principal
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=0)  # Header
        self.grid_rowconfigure(1, weight=1)  # Main Content

        self.press_start_time = 0
        self.flash_window = None

        self._create_ui()

    def _create_ui(self):
        # --- 1. HEADER (Titlu) ---
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, sticky="ew", pady=(20, 10))

        ctk.CTkLabel(self.header_frame, text="MORSE OPERATIONS CENTER",
                     font=("Roboto", 22, "bold"), text_color="#DDDDDD").pack()
        ctk.CTkLabel(self.header_frame, text="Manual Key • Audio • Visual Signal",
                     font=("Roboto", 12), text_color="gray").pack()

        # --- 2. ZONA PRINCIPALĂ (Card) ---
        self.main_frame = ctk.CTkFrame(self, corner_radius=20, fg_color="#212121")  # Fundal mai închis
        self.main_frame.grid(row=1, column=0, sticky="nsew", padx=25, pady=(0, 25))
        self.main_frame.grid_columnconfigure(0, weight=1)
        # Rânduri: 0=Input, 1=Key, 2=Actions, 3=Output
        self.main_frame.grid_rowconfigure((0, 3), weight=1)

        # --- SECTIUNEA A: INPUT ---
        self.input_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.input_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=15)

        ctk.CTkLabel(self.input_frame, text="INPUT DATA (TEXT / MORSE)",
                     font=("Roboto", 11, "bold"), text_color="#A0A0A0", anchor="w").pack(fill="x")

        # Caseta Input cu Border
        self.input_text = ctk.CTkTextbox(self.input_frame, height=80, font=("Consolas", 16),
                                         fg_color="#1a1a1a", border_width=2, border_color="#333333", corner_radius=10)
        self.input_text.pack(fill="both", expand=True, pady=5)
        self.input_text.bind("<KeyRelease>", self.handle_auto_translate)

        # --- SECTIUNEA B: TELEGRAPH KEY (Rotundă) ---
        self.key_container = ctk.CTkFrame(self.main_frame, fg_color="#2b2b2b", corner_radius=15, border_width=1,
                                          border_color="#444444")
        self.key_container.grid(row=1, column=0, padx=20, pady=10, sticky="ew")

        ctk.CTkLabel(self.key_container, text="MANUAL TELEGRAPH KEY",
                     font=("Roboto", 10, "bold"), text_color="gray").pack(pady=(10, 5))

        # BUTONUL CHEIE - Rotund și mai micuț, elegant
        self.telegraph_btn = ctk.CTkButton(self.key_container, text="PRESS",
                                           width=120, height=120,  # Pătrat pentru a fi rotund
                                           corner_radius=60,  # Raza = jumătate din mărime => Cerc
                                           font=("Roboto", 14, "bold"),
                                           fg_color="#3B3B3B", hover_color="#555555",
                                           border_width=3, border_color="#222222")
        self.telegraph_btn.pack(pady=(5, 15))

        self.telegraph_btn.bind("<Button-1>", self.on_key_press)
        self.telegraph_btn.bind("<ButtonRelease-1>", self.on_key_release)

        # Legenda
        ctk.CTkLabel(self.key_container, text="● Short = DOT   |   ▬ Long = DASH", font=("Arial", 10),
                     text_color="#666666").pack(pady=(0, 10))

        # --- SECTIUNEA C: CONTROL BUTOANE ---
        self.ctrl_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.ctrl_frame.grid(row=2, column=0, pady=10)

        # Butoane stilizate unitar
        self.btn_play = ctk.CTkButton(self.ctrl_frame, text="▶ TRANSMIT", command=self.handle_play_signal,
                                      width=140, height=40, font=("Roboto", 12, "bold"),
                                      fg_color="#FFA500", hover_color="#D98C00", text_color="black")
        self.btn_play.pack(side="left", padx=5)

        self.btn_space = ctk.CTkButton(self.ctrl_frame, text="SPACE", command=self.add_space,
                                       width=80, height=40, font=("Roboto", 12, "bold"),
                                       fg_color="#444444", hover_color="#555555")
        self.btn_space.pack(side="left", padx=5)

        self.btn_clear = ctk.CTkButton(self.ctrl_frame, text="CLEAR", command=self.handle_clear,
                                       width=80, height=40, font=("Roboto", 12, "bold"),
                                       fg_color="#C62828", hover_color="#8E1C1C")
        self.btn_clear.pack(side="left", padx=5)

        # --- SECTIUNEA D: OUTPUT ---
        self.output_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.output_frame.grid(row=3, column=0, sticky="nsew", padx=20, pady=15)

        ctk.CTkLabel(self.output_frame, text="DECODED MESSAGE",
                     font=("Roboto", 11, "bold"), text_color="#2CC985", anchor="w").pack(fill="x")

        self.output_text = ctk.CTkTextbox(self.output_frame, height=80, font=("Consolas", 16),
                                          fg_color="#1a1a1a", text_color="#2CC985",
                                          border_width=2, border_color="#2CC985", corner_radius=10)
        self.output_text.pack(fill="both", expand=True, pady=5)
        self.output_text.configure(state="disabled")

    # --- LOGICA (Rămâne neschimbată) ---
    def on_key_press(self, event):
        self.press_start_time = time.time()
        self.telegraph_btn.configure(fg_color="#FFA500", text_color="black",
                                     border_color="#FFA500")  # Feedback vizual la apăsare

    def on_key_release(self, event):
        duration = time.time() - self.press_start_time
        symbol = ""
        # Revenim la culoarea originală
        self.telegraph_btn.configure(fg_color="#3B3B3B", text_color="white", border_color="#222222")

        if duration < 0.25:
            symbol = "."
            threading.Thread(target=self.translator.play_tone, args=(800, 100), daemon=True).start()
        else:
            symbol = "-"
            threading.Thread(target=self.translator.play_tone, args=(800, 300), daemon=True).start()

        self.input_text.insert("end", symbol)
        self.handle_auto_translate()

    def add_space(self):
        self.input_text.insert("end", " ")
        self.handle_auto_translate()

    def handle_auto_translate(self, event=None):
        content = self.input_text.get("1.0", "end-1c").strip()
        if not content:
            self._update_output("")
            return

        allowed_morse = {'.', '-', '/', ' ', '\n'}
        is_morse = set(content).issubset(allowed_morse)
        try:
            if is_morse:
                result = self.translator.morse_to_text(content)
            else:
                result = self.translator.text_to_morse(content)
            self._update_output(result)
        except:
            pass

    def handle_play_signal(self):
        input_c = self.input_text.get("1.0", "end-1c").strip()
        output_c = self.output_text.get("1.0", "end-1c").strip()

        text_to_play = ""
        allowed_morse = {'.', '-', '/', ' ', '\n'}

        if input_c and set(input_c).issubset(allowed_morse):
            text_to_play = input_c
        elif output_c and set(output_c).issubset(allowed_morse):
            text_to_play = output_c

        if not text_to_play:
            messagebox.showinfo("Info", "No valid Morse code found.")
            return

        threading.Thread(target=self.play_sequence_with_flash, args=(text_to_play,), daemon=True).start()

    def play_sequence_with_flash(self, morse_code):
        self.btn_play.configure(state="disabled", text="SENDING...")
        self.after(0, self.create_flash_window)
        time.sleep(0.5)

        DOT_TIME = 0.2
        for char in morse_code:
            if char == '.':
                self.set_flash_color("#FFFF00")
                self.translator.play_tone(800, int(DOT_TIME * 1000))
                self.set_flash_color("black")
                time.sleep(DOT_TIME)
            elif char == '-':
                self.set_flash_color("#FF0000")
                self.translator.play_tone(800, int(DOT_TIME * 3000))
                self.set_flash_color("black")
                time.sleep(DOT_TIME)
            elif char == ' ':
                time.sleep(DOT_TIME * 2)
            elif char == '/':
                time.sleep(DOT_TIME * 4)

        self.after(0, self.destroy_flash_window)
        self.btn_play.configure(state="normal", text="▶ TRANSMIT")

    def create_flash_window(self):
        self.flash_window = ctk.CTkToplevel(self)
        self.flash_window.title("SIGNAL")
        self.flash_window.geometry("400x400")
        self.flash_window.configure(fg_color="black")
        self.flash_window.attributes("-topmost", True)

    def destroy_flash_window(self):
        if self.flash_window:
            self.flash_window.destroy()
            self.flash_window = None

    def set_flash_color(self, color):
        if self.flash_window:
            self.after(0, lambda: self.flash_window.configure(fg_color=color))

    def handle_clear(self):
        self.input_text.delete("1.0", "end")
        self._update_output("")

    def _update_output(self, text):
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("end", text)
        self.output_text.configure(state="disabled")