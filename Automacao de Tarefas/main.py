# bibliotecas = pacotes de código
# pip install pyautogui

import pyautogui
import time

# pyautogui.click -> clica
# pyautogui.write -> escreve
# pyautogui.press -> aperta uma tecla  
# pyautogui.hotkey -> aperta uma combinação de tecla
pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
# Passo 1: Entrar no Sistema da Empresa
pyautogui.press("win")
pyautogui.write("edge")
pyautogui.press("enter")

time.sleep(3)
# Passo 2: Fazer Login
pyautogui.write(link)
pyautogui.press("enter") 
time.sleep(3)

pyautogui.click(x=1111, y=363)
pyautogui.write("henderson_dias@email.com")
pyautogui.press("tab") # passar para o campo senha
pyautogui.write("123456")
pyautogui.press("tab") # passar para o botão
pyautogui.press("enter")

time.sleep(4)

# Passo 3: Abrir a base de dados

import pandas as pd

tabela = pd.read_csv("produtos.csv")
print(tabela)
    # Passo 4: Cadastrar 1 produto
    
# Passo 4: Cadastrar um produto
for linha in tabela.index:
    # clicar no campo de código
    pyautogui.click(x=1166, y=265)
    # pegar da tabela o valor do campo que a gente quer preencher
    codigo = tabela.loc[linha, "codigo"]
    # preencher o campo
    pyautogui.write(str(codigo))
    # passar para o proximo campo
    pyautogui.press("tab")
    # preencher o campo
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter") # cadastra o produto (botao enviar)
    # dar scroll de tudo pra cima
    pyautogui.scroll(1000)
    # Passo 5: Repetir o processo de cadastro até o fim    
    
