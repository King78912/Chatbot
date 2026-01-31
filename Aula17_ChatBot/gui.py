import tkinter as tk
from  chatbot import ChatBot

class ChatBotGUI:
    def __init__(self):
        self.chatbot = ChatBot()
        self.window = tk.Tk()
        self.window.title("ChatBot")

        self.user_name = None
        
        self.banned_words = ["bobão", "babaca", "burro",]

        self.chat_area = tk.Text(self.window, heigh=20, width=50, state="disabled")
        self.chat_area.pack()
        self.chat_area.tag_config("user", foreground="red")
        self.chat_area.tag_config("bot", foreground="black")
        self.chat_area.tag_config("system", foreground="blue")


        self.entry =  tk.Entry(self.window, width=50)
        self.entry.pack()
        self.entry.bind("<Return>", self.send_message)

        self.send_button = tk.Button(self.window, text="Enviar", command=self.send_message)
        self.send_button.pack()

        self.display_message("Sistema: Olá! Qual é seu nome\n", "system")

    def has_banned_word(self, text):
        text = text.lower()
        for word in self.banned_words:
            if word in text:
                return True
        return False


    def send_message(self, event=None):
        user_input = self.entry.get()

        if user_input :

           if self.has_banned_word(user_input):
            self.display_message("Bot: por favor, evite palavras ofensivas. \n", "bot") 
            self.entry.delete(0,tk.END)
            return 
              

        if self.user_name is None:
            self.user_name = user_input
            self.display_message(f"{self.user_name}: {user_input}\n", "user")
            self.display_message(f"Bot: Prazer em te conhecer, {self.user_name}!\n", "bot")
            self.display_message(f"Bot: Qual sua pergunta de hoje?\n", "bot")
            
        else:
            self.display_message(f"{self.user_name}: {user_input}\n", "user")
            response =  self.chatbot.get_responses(user_input)
            self.display_message(f"Bot: {response}\n", "bot")

        self.entry.delete(0, tk.END)

    def display_message(self, message, tag):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, message, tag)
        self.chat_area.config(state='disabled')
        self.chat_area.see(tk.END)

    def run(self):
        self.window.mainloop()


