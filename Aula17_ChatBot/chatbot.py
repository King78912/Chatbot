class ChatBot:
    def __init__(self):
        self.responses = {
            "ola": "Ola! Como posso ajudar oce hoje",
            "quem ganhou a copa de 2002?": "foi o Brasil!",
            "qual a capital de tocantins?": "A capital do Tocantins é Palmas",
            "quanto é 40x7?": "40x7= 280",
            "quantas hora tem 1 ano?": " 1 ano comum tem 8.760 horas, agora um ano bissexto possui 8.784 horas",
            "qual capital da frança?": "a capital da frança é paris",
            "quem foi o presidente do brasil em 1992?": "o presidente do Brasil foi Fernando Collor de Mello",
            "quem foi campeão da olimpiada de skate de 2024?": "foi Yuto Horigome (Japão)",
            "conte uma piada": "Porque a cadeira não pode ser famosa?, porque ela e muito assentada!",
            "quantos anos o brasil tem?": "o Brasil foi descoberto em 22 de abril de 1500, então em 2026 o Brasil tem, 526 anos!",

              


        }


    def get_responses(self, user_input):
        user_input = user_input.lower()
        return self.responses.get(user_input, "Desculpe, não consegui entender. Pode repitir novamente")