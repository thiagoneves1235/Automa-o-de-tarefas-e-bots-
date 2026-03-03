# Automatizar envio de Emails 

# Passo 1 : Entrar no Sistema
# Passo 2 : Fazer Loguin 
# Passo 3 : Abrir os Produtos a ser enviados
# Passo 4 : Cadastrar os produtos
# Passo 5 : Repetir o passo 4 ate acabar os Produtos
# pyautogui

import pyautogui
import time

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

pyautogui.PAUSE = 1

# Passo 1 : Entrar no Sistema

# Apertar a tecla do Windows 
pyautogui.press("win")

#Abrir o Navegador "Chrome"
pyautogui.write("Google Chrome")
pyautogui.press("Enter")

#Entrar no Sistema
pyautogui.write(link)
pyautogui.press("enter")
#Fazer uma pausa maior para o sistema carregar
time.sleep(3)

# Passo 2 : Fazer Loguin 
pyautogui.click(x=671, y=392)
pyautogui.write("tndevworks@gmail.com")
pyautogui.press("tab") # Passar para o proximo campo
pyautogui.write("tndevworks")
pyautogui.press("tab")
pyautogui.press("Enter")
#fazer uma pausa para o site carregar 
time.sleep(3)

# Passo 3 : Abrir os Produtos a ser enviados ( importar o arquivo)

import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:
    # Passo 4 : Cadastrar os produtos

    #Codigo
    codigo = str(tabela.loc[linha, "codigo"])

    pyautogui.click(x=655, y=261)
    pyautogui.write(codigo)
    pyautogui.press("tab")

    #Marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    #tipo
    tipo = str(tabela.loc[linha, "tipo"])

    pyautogui.write(tipo)
    pyautogui.press("tab")

    #categoria
    categoria = str(tabela.loc[linha, "categoria"])

    pyautogui.write(categoria)
    pyautogui.press("tab")

    #Preço_unitario
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])

    pyautogui.write(preco_unitario)
    pyautogui.press("tab")

    #custo
    custo = str(tabela.loc[linha, "custo"])

    pyautogui.write(custo)
    pyautogui.press("tab")

    #obs
    obs = str(tabela.loc[linha, "obs"])
    if obs !="nan":      
        pyautogui.write(obs)
    pyautogui.press("tab")
    pyautogui.press("Enter")
    
    # voltar para o inicio da tela
    pyautogui.scroll(5000)



# Passo 5 : Repetir o passo 4 ate acabar os Produtos


