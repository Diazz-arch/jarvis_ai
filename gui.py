from urllib import response

import customtkinter as ctk
from chatbot import get_response, set_user_name
from voice import speak, listen
import threading
import time

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

class ChatApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Jarvis AI")
        self.geometry("520x720")

        self.user_name = "User"

        self.header = ctk.CTkLabel(self, text="Jarvis AI 🤖", font=("Arial", 22, "bold"))
        self.header.pack(pady=10)

        # nama
        self.name_frame = ctk.CTkFrame(self)
        self.name_frame.pack(pady=5)

        self.name_entry = ctk.CTkEntry(self.name_frame, placeholder_text="Nama kamu...")
        self.name_entry.pack(side="left", padx=5)

        self.set_name_btn = ctk.CTkButton(self.name_frame, text="Set", command=self.set_name)
        self.set_name_btn.pack(side="left")

        # chat area
        self.chat_frame = ctk.CTkScrollableFrame(self, width=500, height=520)
        self.chat_frame.pack(pady=10)

        # input
        self.input_frame = ctk.CTkFrame(self)
        self.input_frame.pack(pady=5)

        self.chat_entry = ctk.CTkEntry(self.input_frame, width=300)
        self.chat_entry.pack(side="left", padx=5)

        self.chat_entry.bind("<Return>", self.send_message_event)

        self.send_btn = ctk.CTkButton(self.input_frame, text="Kirim", command=self.send_message)
        self.send_btn.pack(side="left", padx=5)

        self.mic_btn = ctk.CTkButton(self.input_frame, text="🎤", width=50, command=self.voice_input)
        self.mic_btn.pack(side="left")

    def set_name(self):
        name = self.name_entry.get()
        if name:
            self.user_name = name
            set_user_name(name)
            self.add_message(f"Nama diset ke {name}", "system")

    def add_message(self, message, sender):
        if sender == "bot":
            color = "#2b2b2b"
            anchor = "w"
        elif sender == "user":
            color = "#1f6aa5"
            anchor = "e"
        else:
            color = "#444"
            anchor = "center"

        bubble = ctk.CTkLabel(
            self.chat_frame,
            text=message,
            wraplength=320,
            fg_color=color,
            corner_radius=12,
            padx=12,
            pady=6
        )
        bubble.pack(anchor=anchor, pady=6, padx=10)

    def send_message_event(self, event):
        self.send_message()

    def send_message(self):
        user_text = self.chat_entry.get()
        if not user_text:
            return

        self.add_message(user_text, "user")
        self.chat_entry.delete(0, "end")

        threading.Thread(target=self.process_response, args=(user_text,)).start()

    def process_response(self, user_text):

        # typing bubble
        typing_label = ctk.CTkLabel(
        self.chat_frame,
        text="Jarvis sedang mengetik...",
        fg_color="#333333",
        corner_radius=10,
        padx=10,
        pady=5
    )

        typing_label.pack(anchor="w", pady=5, padx=10)

        self.update()

        # delay biar realistis
        time.sleep(1)

        response = get_response(user_text)

        # hapus typing
        typing_label.destroy()

        # tampilkan response asli
        self.add_message(response, "bot")

        # suara
        speak(response)

    def voice_input(self):
        def run():
            user_text = listen()
            if not user_text:
                self.add_message("Gak kedengeran bro 😅", "system")
                return

            self.add_message(user_text, "user")
            response = get_response(user_text)
            self.add_message(response, "bot")
            speak(response)

        threading.Thread(target=run).start()


if __name__ == "__main__":
    app = ChatApp()
    app.mainloop()