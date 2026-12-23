import customtkinter as ctk

class APP(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.configuracoes_janela()
        self.tela_login()

    #CONFIGURAÇÕES DA JANELA:
    def configuracoes_janela(self):
        self.title("Tela de Login")
        self.geometry("700x450")
        self.resizable(False, False)

    #TELA DE LOGIN:
    def tela_login(self):
        #CRIA O TITULO DA TELA:
        self.titulo_label = ctk.CTkLabel(self, text="Sistema de Login\n", font=("Century Gothic bold", 20))
        self.titulo_label.pack()

        #CRIA O QUADRADO CINZA NA TELA:
        self.frame_login = ctk.CTkFrame(self, width=350, height=350)
        self.frame_login.pack()
        self.frame_login.grid_propagate(False)

        #PEGAR AS INFORMAÇÕES DO USUÁRIO:
        self.username_login_entry = ctk.CTkEntry(self.frame_login, width=300, placeholder_text="Digite o seu usuário",  font=("Century Gothic bold", 20)).grid(row=1, column=0, pady=10, padx=10)

        self.user_senha_login_entry = ctk.CTkEntry(self.frame_login, width=300, placeholder_text="Digite a sua senha",  font=("Century Gothic bold", 20)).grid(row=5, column=0, pady=30, padx=30)

        self.ver_senha = ctk.CTkCheckBox(self.frame_login, text="Ver senha", font=("Century Gothic bold", 15)).grid(row=6, column=0, pady=10, padx=10)

        self.btn_login = ctk.CTkButton(self.frame_login, width=100, text="Fazer login", font=("Century Gothic bold", 20)).grid(row=10, column=0, pady=30, padx=30)

        self.cadastro = ctk.CTkButton(self.frame_login, width=100, text="Cadastre-se", font=("Century Gothic bold", 20), fg_color="green").grid(row=11, column=0, pady=1, padx=10)

if __name__ ==  "__main__":
    app = APP()
    app.mainloop()