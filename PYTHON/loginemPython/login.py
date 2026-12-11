import customtkinter as ctk

# configuração de aparência
ctk.set_appearance_mode('dark')

# criação das funções de funcinalidades
def show():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    #verificar se o usuário e senha estão corretos
    if usuario == 'naosei' and senha == 'asenha':
        resultado_login.configure(text='Login feito com sucesso', text_color='green')
        
    else:
        resultado_login.configure(text='Seu burro estupido, nâo sabe nem a propria senha, ' \
        'tente novamente.', text_color='red')

# criação de janelaapp 
app = ctk.CTk()
app.title('sistema de login')
app.geometry('300x300')
#criação de campo
#label
label_usuario = ctk.CTkLabel(app, text='Usuário:')
label_usuario.pack(pady=10)
#entry
campo_usuario = ctk.CTkEntry(app,placeholder_text='Digite seu Usuário')
campo_usuario.pack(pady=10)
#label
label_senha = ctk.CTkLabel(app, text='Senha:')
label_senha.pack(pady=10)
#entry
campo_senha = ctk.CTkEntry(app,placeholder_text='Digite sua senha')
campo_senha.pack(pady=10)
#Button
botao_login = ctk.CTkButton(app, text='Login',command=show)
botao_login.pack(pady=10)
# campo feedback de login
resultado_login =ctk.CTkLabel(app, text='')
resultado_login.pack(pady=10)
# iniciar a aplicação
app.mainloop()