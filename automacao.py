import pyautogui
import time
import keyboard
import pandas as pd

# ========================================
# CONFIGURAÇÕES IMPORTANTES
# ========================================

# Caminho do arquivo Excel (mude para o nome correto)
arquivo_excel = r"c:\Users\SAMSUNG\Documents\VS\resultado_final.xlsx"

# Coordenadas do aplicativo
app = {
    'inscrever': (1148, 567),
    'cpf': (1064, 395),
    'nome': (1053, 413),
    'email': (1065, 495),
    'telefone': (1035, 440),
    'nasc': (1046, 527),

    'continuar_fora': (1142, 485),
    'continuar': (1144, 519),

    'curso': (1067, 356),
    'curso_sel': (1094, 402),
    'formato': (1049, 437),
    'formato_sel': (1033, 401),
    'turno': (1061, 525),
    'turno_sel': (1032, 487),
    'unidade': (1065, 606),
    'unidade_sel': (1105, 536),
    'buscar': (1148, 609),
    'inscrever2': (1148, 581),
    'fechar_msg': (1138, 436),
    'menu': (1000, 211)
}

# ========================================
# FUNÇÕES BÁSICAS
# ========================================

def clicar(coord, espera=0.5):
    pyautogui.click(coord)
    time.sleep(espera)

def escrever(texto):
    pyautogui.typewrite(str(texto), interval=0.02)
    time.sleep(0.2)

    
# ===========================================================
# ROLAGEM GRANDE NECESSÁRIA DEPOIS DE unidade_sel
# ===========================================================
def rolar_com_drag():
    x = 1134
    y_inicio = 610
    y_fim = 478

    pyautogui.moveTo(x, y_inicio, duration=0.3)
    pyautogui.mouseDown()
    pyautogui.moveTo(x, y_fim, duration=0.9)
    pyautogui.mouseUp()
    time.sleep(1.5)

# ========================================
# PROCESSAR LINHAS DO EXCEL
# ========================================

def executar():
    print("⏳ Carregando planilha...")
    df = pd.read_excel(arquivo_excel, skiprows=range(1,17))

    print(f"✔ {len(df)} linhas carregadas!")
    print("Iniciando automação em 5 segundos...\nPressione ESC para cancelar.")
    time.sleep(5)

    for i, linha in df.iterrows():

        if keyboard.is_pressed('esc'):
            print("❌ Automação cancelada pelo usuário (ESC).")
            return

        print(f"➡ Processando linha {i+1}/{len(df)}")

        cpf = linha['CPF']
        nome = linha['Nome']
        email = linha['Email']
        telefone = linha['Telefone']
        nasc = linha['DataNasc']

        # -----------------------------
        # INÍCIO DO PROCESSO NO APP
        # -----------------------------
        clicar(app['inscrever'], 2)

        clicar(app['cpf'])
        escrever(cpf)

        clicar(app['nome'])
        escrever(nome)

        clicar(app['email'])
        escrever(email)

        clicar(app['telefone'])
        escrever(telefone)

        clicar(app['nasc'])
        escrever(nasc)

        clicar(app['continuar_fora'], 3)
        clicar(app['continuar'], 4)

        clicar(app['curso'], 2)
        clicar(app['curso_sel'], 2)

        clicar(app['formato'], 2)
        clicar(app['formato_sel'], 2)

        clicar(app['turno'], 2)
        clicar(app['turno_sel'], 2)

        clicar(app['unidade'], 2)
        clicar(app['unidade_sel'], 2)


        # ===========================================================
        # Rola a tela (FUNCIONANDO)
        rolar_com_drag()

        clicar(app['buscar'], 4)
        clicar(app['inscrever2'], 3)
        clicar(app['fechar_msg'], 2)
        clicar(app['menu'], 2)

        print(f"✔ Linha {i+1} finalizada!\n")

    print("🎉 PROCESSO CONCLUÍDO COM SUCESSO 🎉")

# Executar
executar()
