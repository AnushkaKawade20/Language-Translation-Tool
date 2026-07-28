import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import requests
from urllib.parse import quote
import threading
import os
import tempfile
from datetime import datetime

# ---------- Audio Libraries (try to import) ----------
try:
    from gtts import gTTS
    AUDIO_AVAILABLE = True
except ImportError:
    AUDIO_AVAILABLE = False
    print("⚠️ gTTS not installed. Run: pip install gtts")

try:
    from playsound import playsound
    PLAYS_AVAILABLE = True
except ImportError:
    PLAYS_AVAILABLE = False
    print("⚠️ playsound not installed. Run: pip install playsound==1.2.2")

# ---------- Translation Logic ----------
def translate_text(text, source_lang, target_lang):
    if not text.strip():
        return "⚠️ Please enter some text."
    url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl={source_lang}&tl={target_lang}&dt=t&q={quote(text)}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        translated = ""
        if data and data[0]:
            for part in data[0]:
                if part[0]:
                    translated += part[0]
        return translated if translated else "⚠️ No translation returned."
    except Exception as e:
        return f"❌ Error: {str(e)}"

# ---------- Main Application ----------
class IndustrialTranslatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🚀 AI Language Translator Pro")
        self.root.geometry("1000x850")
        self.root.minsize(900, 750)

        # ---------- Premium Color Palette ----------
        self.colors = {
            'bg_main': '#f0f2f5',
            'bg_white': '#ffffff',
            'header_bg': '#0f3443',       # Dark teal
            'nav_bg': '#1a1a2e',          # Navy
            'nav_text': '#ffffff',
            'primary': '#00b4d8',
            'secondary': '#0077b6',
            'accent_orange': '#f77f00',
            'accent_purple': '#7209b7',
            'accent_green': '#06d6a0',
            'accent_red': '#ef476f',
            'text_dark': '#1a1a2e',
            'text_light': '#6c757d',
            'border': '#dee2e6',
        }

        self.root.configure(bg=self.colors['bg_main'])

        # ---------- 18+ Languages ----------
        self.languages = {
            "English": "en", "Spanish": "es", "French": "fr",
            "German": "de", "Chinese (Simplified)": "zh-CN",
            "Hindi": "hi", "Marathi": "mr", "Gujarati": "gu",
            "Tamil": "ta", "Arabic": "ar", "Japanese": "ja",
            "Portuguese": "pt", "Russian": "ru", "Italian": "it",
            "Korean": "ko", "Dutch": "nl", "Turkish": "tr"
        }
        self.lang_names = list(self.languages.keys())

        # ---------- ttk Styling ----------
        style = ttk.Style()
        style.theme_use('clam')

        style.configure("Modern.TCombobox",
                        fieldbackground=self.colors['bg_white'],
                        background=self.colors['bg_white'],
                        foreground=self.colors['text_dark'],
                        arrowcolor=self.colors['primary'],
                        bordercolor=self.colors['border'],
                        lightcolor=self.colors['bg_white'],
                        darkcolor=self.colors['border'],
                        selectbackground=self.colors['primary'],
                        selectforeground='white',
                        font=('Segoe UI', 12))

        style.configure("Modern.TLabelframe",
                        background=self.colors['bg_white'],
                        foreground=self.colors['text_dark'],
                        bordercolor=self.colors['border'],
                        relief='solid',
                        borderwidth=1)
        style.configure("Modern.TLabelframe.Label",
                        background=self.colors['bg_white'],
                        foreground=self.colors['text_dark'],
                        font=('Segoe UI', 13, 'bold'))

        # ---------- Main Container ----------
        main_frame = tk.Frame(root, bg=self.colors['bg_main'])
        main_frame.pack(fill='both', expand=True)

        # ============================================================
        # 1. NAVIGATION BAR
        # ============================================================
        nav_frame = tk.Frame(main_frame, bg=self.colors['nav_bg'], height=50)
        nav_frame.pack(fill='x')
        nav_frame.pack_propagate(False)

        logo_label = tk.Label(nav_frame, text="🚀 AI Translator Pro",
                              font=('Segoe UI', 16, 'bold'),
                              bg=self.colors['nav_bg'],
                              fg='#34e89e')
        logo_label.pack(side='left', padx=25)

        nav_links = ["Home", "Translate", "History", "Settings", "Help"]
        for link in nav_links:
            lbl = tk.Label(nav_frame, text=link,
                           font=('Segoe UI', 11),
                           bg=self.colors['nav_bg'],
                           fg=self.colors['nav_text'])
            lbl.pack(side='left', padx=15)

        time_label = tk.Label(nav_frame, text=datetime.now().strftime("%H:%M"),
                              font=('Segoe UI', 11),
                              bg=self.colors['nav_bg'],
                              fg=self.colors['nav_text'])
        time_label.pack(side='right', padx=25)

        # ============================================================
        # 2. HEADER (Fixed: Removed bg='' error)
        # ============================================================
        header_frame = tk.Frame(main_frame, bg=self.colors['header_bg'], height=110)
        header_frame.pack(fill='x', pady=(0, 15))
        header_frame.pack_propagate(False)

        title_label = tk.Label(header_frame,
                               text="🌍 Break Language Barriers",
                               font=('Segoe UI', 32, 'bold'),
                               bg=self.colors['header_bg'],  # ✅ FIXED
                               fg='white')
        title_label.pack(pady=(15, 0))

        subtitle_label = tk.Label(header_frame,
                                  text="Translate instantly between 18+ languages • Powered by Google Translate",
                                  font=('Segoe UI', 13),
                                  bg=self.colors['header_bg'],  # ✅ FIXED
                                  fg='#d4edda')
        subtitle_label.pack()

        # ============================================================
        # 3. MAIN CONTENT (White Card)
        # ============================================================
        content_card = tk.Frame(main_frame, bg=self.colors['bg_white'],
                                relief='raised', bd=1,
                                highlightbackground=self.colors['border'],
                                highlightthickness=1)
        content_card.pack(fill='both', expand=True, padx=30, pady=(0, 20))

        inner = tk.Frame(content_card, bg=self.colors['bg_white'])
        inner.pack(fill='both', expand=True, padx=25, pady=20)

        # ---------- Input Section ----------
        input_frame = ttk.LabelFrame(inner, text="✏️ Enter your text",
                                     style="Modern.TLabelframe")
        input_frame.pack(fill='both', expand=True, pady=(0, 15))

        self.input_text = scrolledtext.ScrolledText(input_frame,
                                                    height=4,
                                                    font=('Segoe UI', 14),
                                                    wrap=tk.WORD,
                                                    bg='#fafafa',
                                                    fg=self.colors['text_dark'],
                                                    insertbackground=self.colors['primary'],
                                                    relief='flat',
                                                    bd=1,
                                                    highlightcolor=self.colors['primary'],
                                                    highlightthickness=1)
        self.input_text.pack(fill='both', expand=True, padx=12, pady=12)

        # ---------- Language Selectors ----------
        lang_frame = tk.Frame(inner, bg=self.colors['bg_white'])
        lang_frame.pack(fill='x', pady=12)

        src_label = tk.Label(lang_frame, text="📤 Source",
                             font=('Segoe UI', 12, 'bold'),
                             bg=self.colors['bg_white'],
                             fg=self.colors['text_dark'])
        src_label.grid(row=0, column=0, padx=(0, 5), sticky='w')

        self.src_var = tk.StringVar(value="English")
        src_dropdown = ttk.Combobox(lang_frame,
                                    textvariable=self.src_var,
                                    values=self.lang_names,
                                    state='readonly',
                                    width=18,
                                    style="Modern.TCombobox")
        src_dropdown.grid(row=1, column=0, padx=(0, 10), sticky='w')

        self.swap_btn = tk.Button(lang_frame,
                                  text="🔄 SWAP",
                                  command=self.swap_languages,
                                  bg=self.colors['primary'],
                                  fg='white',
                                  font=('Segoe UI', 12, 'bold'),
                                  padx=20, pady=8,
                                  relief='raised', bd=0,
                                  activebackground=self.colors['secondary'],
                                  activeforeground='white',
                                  cursor='hand2')
        self.swap_btn.grid(row=0, column=1, rowspan=2, padx=15)

        tgt_label = tk.Label(lang_frame, text="📥 Target",
                             font=('Segoe UI', 12, 'bold'),
                             bg=self.colors['bg_white'],
                             fg=self.colors['text_dark'])
        tgt_label.grid(row=0, column=2, padx=(5, 5), sticky='w')

        self.tgt_var = tk.StringVar(value="Spanish")
        tgt_dropdown = ttk.Combobox(lang_frame,
                                    textvariable=self.tgt_var,
                                    values=self.lang_names,
                                    state='readonly',
                                    width=18,
                                    style="Modern.TCombobox")
        tgt_dropdown.grid(row=1, column=2, padx=(5, 0), sticky='w')

        # ---------- Action Buttons ----------
        action_frame = tk.Frame(inner, bg=self.colors['bg_white'])
        action_frame.pack(fill='x', pady=15)

        self.translate_btn = tk.Button(action_frame,
                                       text="⚡ TRANSLATE NOW",
                                       command=self.perform_translation,
                                       bg=self.colors['accent_orange'],
                                       fg='white',
                                       font=('Segoe UI', 16, 'bold'),
                                       padx=40, pady=14,
                                       relief='raised', bd=0,
                                       activebackground='#e06b00',
                                       activeforeground='white',
                                       cursor='hand2')
        self.translate_btn.pack(side='left', padx=5)

        self.clear_btn = tk.Button(action_frame,
                                   text="🗑️ CLEAR ALL",
                                   command=self.clear_all,
                                   bg=self.colors['accent_red'],
                                   fg='white',
                                   font=('Segoe UI', 13, 'bold'),
                                   padx=25, pady=14,
                                   relief='raised', bd=0,
                                   activebackground='#d63d5c',
                                   activeforeground='white',
                                   cursor='hand2')
        self.clear_btn.pack(side='left', padx=15)

        # ---------- Result Section ----------
        result_frame = ttk.LabelFrame(inner, text="📄 Translation Result",
                                      style="Modern.TLabelframe")
        result_frame.pack(fill='both', expand=True, pady=(10, 12))

        result_container = tk.Frame(result_frame, bg=self.colors['bg_white'])
        result_container.pack(fill='both', expand=True, padx=2, pady=2)

        self.result_display = scrolledtext.ScrolledText(result_container,
                                                        height=4,
                                                        font=('Segoe UI', 16),
                                                        wrap=tk.WORD,
                                                        bg='#f8f9fa',
                                                        fg=self.colors['text_dark'],
                                                        insertbackground=self.colors['primary'],
                                                        relief='flat',
                                                        bd=1)
        self.result_display.pack(fill='both', expand=True, padx=10, pady=10)
        self.result_display.insert('1.0', "✨ Your translation will appear here...")
        self.result_display.config(state='disabled')

        # ---------- Utility Buttons (Copy + Audio) ----------
        util_frame = tk.Frame(inner, bg=self.colors['bg_white'])
        util_frame.pack(fill='x', pady=8)

        self.copy_btn = tk.Button(util_frame,
                                  text="📋 COPY",
                                  command=self.copy_result,
                                  bg=self.colors['accent_green'],
                                  fg='white',
                                  font=('Segoe UI', 12, 'bold'),
                                  padx=25, pady=10,
                                  relief='raised', bd=0,
                                  activebackground='#05b888',
                                  activeforeground='white',
                                  cursor='hand2')
        self.copy_btn.pack(side='left', padx=5)

        self.audio_btn = tk.Button(util_frame,
                                   text="🔊 PLAY AUDIO",
                                   command=self.play_audio,
                                   bg=self.colors['accent_purple'],
                                   fg='white',
                                   font=('Segoe UI', 12, 'bold'),
                                   padx=25, pady=10,
                                   relief='raised', bd=0,
                                   activebackground='#5a0a8e',
                                   activeforeground='white',
                                   cursor='hand2')
        self.audio_btn.pack(side='left', padx=12)

        self.status = tk.Label(util_frame,
                               text="✅ System Ready",
                               font=('Segoe UI', 11, 'italic'),
                               bg=self.colors['bg_white'],
                               fg=self.colors['text_light'])
        self.status.pack(side='right', padx=10)

        # ============================================================
        # 4. FEATURES BANNER
        # ============================================================
        features_frame = tk.Frame(main_frame, bg=self.colors['bg_main'], height=50)
        features_frame.pack(fill='x', pady=(5, 0))
        features_frame.pack_propagate(False)

        features = [
            "🌐 18+ Languages",
            "🔊 Text-to-Speech",
            "📋 One-Click Copy",
            "🔄 Smart Swap",
            "⚡ Instant Translation"
        ]

        for feature in features:
            lbl = tk.Label(features_frame,
                           text=feature,
                           font=('Segoe UI', 11),
                           bg=self.colors['bg_main'],
                           fg=self.colors['text_dark'])
            lbl.pack(side='left', padx=20)

        # ============================================================
        # 5. FOOTER
        # ============================================================
        footer = tk.Label(main_frame,
                          text="© 2026 AI Translator Pro | Built with ❤️ for College Project | All Rights Reserved",
                          font=('Segoe UI', 9),
                          bg=self.colors['bg_main'],
                          fg=self.colors['text_light'])
        footer.pack(fill='x', pady=(5, 10))

    # ---------- Core Functions ----------
    def swap_languages(self):
        src = self.src_var.get()
        tgt = self.tgt_var.get()
        self.src_var.set(tgt)
        self.tgt_var.set(src)
        self.status.config(text="🔄 Languages swapped!")

    def clear_all(self):
        self.input_text.delete('1.0', tk.END)
        self.result_display.config(state='normal')
        self.result_display.delete('1.0', tk.END)
        self.result_display.insert('1.0', "✨ Your translation will appear here...")
        self.result_display.config(state='disabled')
        self.status.config(text="🧹 Cleared everything.")

    def perform_translation(self):
        text = self.input_text.get('1.0', tk.END).strip()
        if not text:
            messagebox.showwarning("Empty Input", "Please enter some text to translate.")
            return
        src_name = self.src_var.get()
        tgt_name = self.tgt_var.get()
        src_code = self.languages.get(src_name, "en")
        tgt_code = self.languages.get(tgt_name, "es")

        self.status.config(text="⏳ Translating... Please wait")
        self.translate_btn.config(state='disabled', text="⏳ Processing...")
        self.root.update()

        def do_translation():
            result = translate_text(text, src_code, tgt_code)
            self.root.after(0, self.update_result, result)

        threading.Thread(target=do_translation, daemon=True).start()

    def update_result(self, result):
        self.result_display.config(state='normal')
        self.result_display.delete('1.0', tk.END)
        self.result_display.insert('1.0', result)
        self.result_display.config(state='disabled')
        self.translate_btn.config(state='normal', text="⚡ TRANSLATE NOW")
        self.status.config(text="✅ Translation complete!")

    def copy_result(self):
        self.result_display.config(state='normal')
        text = self.result_display.get('1.0', tk.END).strip()
        self.result_display.config(state='disabled')
        if not text or text.startswith("⚠️") or text.startswith("❌") or "Your translation" in text:
            messagebox.showinfo("Info", "No valid translation to copy.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.root.update()
        self.status.config(text="📋 Copied to clipboard!")

    def play_audio(self):
        if not AUDIO_AVAILABLE:
            messagebox.showerror("Audio Error", "gTTS not installed.\nRun: pip install gtts")
            return
        if not PLAYS_AVAILABLE:
            messagebox.showerror("Audio Error", "playsound not installed.\nRun: pip install playsound==1.2.2")
            return

        self.result_display.config(state='normal')
        text = self.result_display.get('1.0', tk.END).strip()
        self.result_display.config(state='disabled')

        if not text or text.startswith("⚠️") or text.startswith("❌") or "Your translation" in text:
            messagebox.showinfo("Info", "No valid translation to speak. Please translate first.")
            return

        tgt_name = self.tgt_var.get()
        lang_code = self.languages.get(tgt_name, "en")
        lang_code_simple = lang_code.split('-')[0]

        self.status.config(text="🔊 Generating audio...")
        self.audio_btn.config(state='disabled', text="⏳ Generating...")
        self.root.update()

        def generate_and_play():
            try:
                with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
                    temp_filename = fp.name
                tts = gTTS(text=text, lang=lang_code_simple, slow=False)
                tts.save(temp_filename)

                self.root.after(0, lambda: self.status.config(text="🔊 Playing audio..."))

                playsound(temp_filename)

                try:
                    os.unlink(temp_filename)
                except:
                    pass

                self.root.after(0, self.audio_done, "✅ Audio played successfully!")
            except Exception as e:
                self.root.after(0, self.audio_done, f"❌ Audio error: {str(e)}")

        threading.Thread(target=generate_and_play, daemon=True).start()

    def audio_done(self, message):
        self.status.config(text=message)
        self.audio_btn.config(state='normal', text="🔊 PLAY AUDIO")


# ---------- Run ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = IndustrialTranslatorApp(root)
    root.mainloop()