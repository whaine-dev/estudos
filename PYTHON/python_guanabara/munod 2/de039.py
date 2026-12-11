ano = int(input("Digite o seu ano de nascimento: "))

alistar = 2026 - ano

if alistar < 18:
    ainda = 18 - alistar
    print(f"\033[0;33mainda faltam {ainda} ano/s para o se alistar ao serviço militar\033[m")

elif alistar == 18:
    print("\033[0;32mJá chrgou a hora de se alistar no serviço militar\033[m")
else:
    passou = alistar - 18
    print(f"\033[0;31mRefratario, já se passou {passou} ano/s procure o serviço militar mais próximo de sua casa\033[m")