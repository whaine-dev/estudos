salario = float(input("Digite o valor do seu salário: "))

dez_salario = (salario * 0.10) + salario
quinze_salario = salario * 0.15 + salario

if salario > 1.250:
    print(f"se salário passou a ser R${dez_salario} já com o aumento de 10%")
else:
    print(f"seu salário passou a ser R${quinze_salario} já com o aumento de 15%")