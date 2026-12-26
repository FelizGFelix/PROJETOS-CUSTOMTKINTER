import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
import sqlite3
from sqlalchemy import create_engine

class BackEnd():
    def limpa_entry_cadastro(self):
        self.username_cadastro_entry.delete(0, ctk.END)
        self.user_senha_cadastro_entry.delete(0, ctk.END)

    def limpa_entry_login(self):
        self.username_login_entry.delete(0, ctk.END)
        self.user_senha_login_entry.delete(0, ctk.END)

    def conecta_db(self):
        self.conn = sqlite3.connect("cadastros.db")
        self.cursor = self.conn.cursor()

        print("Banco de dados criado!")

    def desconecta_db(self):
        self.conn.close()
        
        print("banco de dados desconectado!")

    def criar_tabela(self):
        self.conecta_db()
        self.cursor.execute("CREATE TABLE IF NOT EXISTS usuarios (user TEXT NOT NULL, senha TEXT NOT NULL)")

        self.conn.commit()
        print("Tabela criada com sucesso!")
        self.desconecta_db()

    def cadastrar_usuario(self):
        self.user = self.username_cadastro_entry.get()
        self.senha = self.user_senha_cadastro_entry.get() 

        print(self.user, self.senha)

        self.conecta_db()

        self.cursor.execute("INSERT INTO usuarios (user, senha) VALUES (?,?)", (self.user, self.senha))

        self.conn.commit()

        print("Valores salvos com sucesso!")

        self.desconecta_db()

    def verificar_login(self):
        self.username_login = self.username_login_entry.get()
        self.senha_login = self.user_senha_login_entry.get()

        self.limpa_entry_login()

        self.conecta_db()

        self.cursor.execute("SELECT * FROM usuarios WHERE (user=? AND senha=?)", (self.username_login, self.senha_login))

        dados = self.cursor.fetchone()

        self.desconecta_db()

        return dados is not None

class APP(ctk.CTk, BackEnd):
    def __init__(self):
        super().__init__()
        self.configuracoes_janela()
        self.criar_tabela()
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

        #PEGAR AS INFORMAÇÕES DO USUÁRIO PARA O LOGIN:
        self.username_login_entry = ctk.CTkEntry(self.frame_login, width=300, placeholder_text="Digite o seu usuário",  font=("Century Gothic bold", 20))
        self.username_login_entry.grid(row=1, column=0, pady=10, padx=10)

        self.user_senha_login_entry = ctk.CTkEntry(self.frame_login, width=300, placeholder_text="Digite a sua senha",  font=("Century Gothic bold", 20), show="#")
        self.user_senha_login_entry.grid(row=5, column=0, pady=30, padx=30)

        self.ver_senha = ctk.CTkCheckBox(self.frame_login, text="Ver senha", font=("Century Gothic bold", 15), command=self.mostrar_senha_login)
        self.ver_senha.grid(row=6, column=0, pady=10, padx=10)

        self.btn_login = ctk.CTkButton(self.frame_login, width=100, text="Fazer login", font=("Century Gothic bold", 20), command=self.login_realizado)
        self.btn_login.grid(row=10, column=0, pady=30, padx=30)

        self.cadastro = ctk.CTkButton(self.frame_login, width=100, text="Cadastre-se", font=("Century Gothic bold", 20), fg_color="green", command=self.tela_cadastro)
        self.cadastro.grid(row=11, column=0, pady=1, padx=10)

    #TELA DE CADASTRO:
    def tela_cadastro(self):
        #REMOVER A TELA ANTERIOR:
        self.titulo_label.destroy()
        self.frame_login.destroy()

        self.titulo_label = ctk.CTkLabel(self, text="Sistema de Cadastro\n", font=("Century Gothic bold", 20))
        self.titulo_label.pack()

        #CRIA O QUADRADO CINZA DO CADASTRO:
        self.frame_cadastro = ctk.CTkFrame(self, width=350, height=350)
        self.frame_cadastro.pack()
        self.frame_cadastro.grid_propagate(False)

        #PEGAR AS INFORMAÇÕES DO USUÁRIO PARA O CADASTRO:
        self.username_cadastro_entry = ctk.CTkEntry(self.frame_cadastro, width=300, placeholder_text="Crie o seu usuário",  font=("Century Gothic bold", 20))
        self.username_cadastro_entry.grid(row=1, column=0, pady=10, padx=10)
        
        self.user_senha_cadastro_entry = ctk.CTkEntry(self.frame_cadastro, width=300, placeholder_text="Crie a sua senha",  font=("Century Gothic bold", 20), show="#")
        self.user_senha_cadastro_entry.grid(row=5, column=0, pady=30, padx=30)

        self.ver_senha = ctk.CTkCheckBox(self.frame_cadastro, text="Ver senha", font=("Century Gothic bold", 15),  command=self.mostrar_senha_cadastro)
        self.ver_senha.grid(row=6, column=0, pady=10, padx=10)

        self.btn_cadastro = ctk.CTkButton(self.frame_cadastro, width=100, text="Fazer Cadastro", font=("Century Gothic bold", 20), fg_color="green", command=self.cadastro_realizado)
        self.btn_cadastro.grid(row=10, column=0, pady=30, padx=30)

    def cadastro_realizado(self):
        self.cadastrar_usuario()

        #CONFERE SE EXISTE ALGUM VALOR NO CADASTRO:
        usuario = self.username_cadastro_entry.get()
        senha = self.user_senha_cadastro_entry.get()

        if usuario == "" and senha == "":
            CTkMessagebox(self, title="Erro Cadastro", message="Cadastro não pode ser realizado pois algum dos campos está vazio!")

        else:
            CTkMessagebox(self, title="Cadastro realizado", message="Cadastro realizado com sucesso!")

            #REMOVER A TELA DE CADASTRO E VOLTAR PARA O LOGIN:
            self.titulo_label.destroy()
            self.frame_cadastro.destroy()
            self.tela_login()

    def login_realizado(self):
        usuario = self.username_login_entry.get()
        senha = self.user_senha_login_entry.get()

        if usuario == "" or senha == "":
            CTkMessagebox(self, title="Erro Login", message="Login não pode ser realizado pois algum dos campos está vazio!")

        elif self.verificar_login():
            CTkMessagebox(self, title="Login realizado", message="Login realizado com sucesso!")

            self.titulo_label.destroy()
            self.frame_login.destroy()
            self.tela_principal()

        else:
            CTkMessagebox(self, title="Erro Login", message="Usuário ou senha incorretos!")


    #MOSTRAR OU ESCONDER A SENHA DO LOGIN:
    def mostrar_senha_login(self):
        if self.ver_senha.get() == 1:                         
            self.user_senha_login_entry.configure(show="")    
        else:                                                
            self.user_senha_login_entry.configure(show="#")  

    #MOSTRAR OU ESCONDER A SENHA DO CADASTRO:
    def mostrar_senha_cadastro(self):
        if self.ver_senha.get() == 1:
            self.user_senha_cadastro_entry.configure(show="")
        else:
            self.user_senha_cadastro_entry.configure(show="#")

    def tela_principal(self):
        ctk.CTkLabel(self, text="PÁGINA PRINCIPAL\nVOCÊ ESTÁ DENTRO DO SISTEMA :3", font=("Century Gothic bold", 20)).pack()
        
if __name__ ==  "__main__":
    app = APP()
    app.mainloop()