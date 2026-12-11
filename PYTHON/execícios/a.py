import time
import pyautogui



print('MENAGEM PARA MARMOTA OU RABISCO')

print('1 - MARMOTA')
print('2 - RABISCO')        

opcao = int(input('digite a opção desejada: '))

if opcao == 1:
    M_mensagem = input('digite a mensagem para a marmota:')
    pyautogui.PAUSE = 1
    pyautogui.press('win')
    pyautogui.write('whatsapp')
    pyautogui.press('enter')
    time.sleep(2)
    pyautogui.click(x=196, y=149) 
    pyautogui.write('marmota')
    pyautogui.press('enter')
    pyautogui.write(M_mensagem)
    pyautogui.press('enter')
elif opcao == 2:
    R_mensagem = input('digite a mensagem para o rabisco:')
    pyautogui.PAUSE = 1
    pyautogui.press('win')
    pyautogui.write('whatsapp')
    pyautogui.press('enter')
    time.sleep(2)
    pyautogui.click(x=196, y=149) 
    pyautogui.write('rabisco')
    pyautogui.press('enter')
    pyautogui.write(R_mensagem)
    pyautogui.press('enter')
    




