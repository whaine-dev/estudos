v_casa = float(input("Qual o valor da casa: "))
v_salario = float(input("Digite o valor do seu salário: "))
v_ano = int(input("Quantos anos pretende pagar? "))

d_ano = v_casa / (v_ano * 12)

mensal = v_salario * 0.30

if d_ano > mensal:
    print("\033[0;31memprestimo negado, as parcelas da casa são maior que 30% do seu salário\033[m")
else:
    print("\033[0;32mParabêns, o seu emprestimo foi aprovado!\033[m")
