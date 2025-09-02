import os
import flet as ft

def interface(page:ft.Page):
    page.title = "interface cp do fessor😁👍"
    page.theme_mode = "dark"

    texto_recebido = ft.TextField(label="Nome da pasta")

    def criar_pasta(e):
        texto = texto_recebido.value
        os.mkdir(texto)
        page.update()



    texto_recebido = ft.TextField(label= "insira")
    botoes = ft.ElevatedButton("CRIAR PASTA",bgcolor="PURPLE",color= "WHITE",width=200,on_click= criar_pasta)
    botao_que_cria_arquivo = ft.ElevatedButton("CRIAR ARQUIVO",bgcolor="RED",color="BLACK",width= 200,on_click=criar_pasta)
    page.add(ft.Row([texto_recebido],alignment="center"),
             ft.Row([botoes],alignment="center"),
             ft.Row([botao_que_cria_arquivo],alignment="center"))
             

ft.app(target=interface)





# os.mkdir("Projetos")
# print("Pasta criada!")

# open("Projrtos/matematica.")
# open("Projrtos/ciencias.")
# open("Projrtos/portugues.")
# arquivo = os.listdir("projetos")

# for item in arquivo:
#     print(item)
# os.rename("Projetos/relatorio_1.txt", "Projeto/historia.txt")


# if os.path.exists("historia.txt"):
#     os.remove("historia.txt")
#     print("Arquivo apagado")
# else:
#     print("Arquivo não encontrado")

