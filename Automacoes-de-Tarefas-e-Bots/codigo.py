import pyautogui
import time

# Passo 1: Entrar no sistema da empresa 

pyautogui.PAUSE = 1
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

pyautogui.press("win")
pyautogui.write("opera") # navegador usado na edição do código
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")
time.sleep(5)

# Passo 2: Fazer login

pyautogui.click(x=1051, y=503)
pyautogui.write("pythonimpressionador@gmail.com")

pyautogui.press("tab")
pyautogui.write("sua senha muito muito muito dificilima")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(4)

# Passo 3: Abrir a base de dados (importar arquivo)
import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

# Passo 4: Cadastrar um produto
for linha in tabela.index:

    pyautogui.click(x=782, y=366)  
    codigo = str(tabela.loc[linha, "codigo"]) 
    pyautogui.write(codigo)
    pyautogui.press("tab")
    # marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")
    # tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")
    # categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")
    # preço
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")
    # custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")
    # obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")

    pyautogui.press("enter")

    pyautogui.scroll(5000)
    


# Passo 5: Repetir o processo de cadastro até o fim       