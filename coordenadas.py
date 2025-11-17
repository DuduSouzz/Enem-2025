import pyautogui

print("Passe o mouse no lugar desejado e aperte ENTER para capturar a coordenada.")
print("CTRL+C para sair.\n")

while True:
    input("Aperte ENTER para capturar: ")
    x, y = pyautogui.position()
    print(f"Coordenada capturada: ({x}, {y})\n")
