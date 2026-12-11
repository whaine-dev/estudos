'''Lista 3: Exercícios de inputs
Programas que interagem com usuários precisam receber e validar informações.
 Os exercícios de input ensinam como captar dados e tratá-los adequadamente.

Exercício 1: Calculadora de Imposto sobre Vendas (Setor Fiscal): uma empresa de serviços 
precisa calcular o imposto de 15% sobre o valor bruto de uma nota fiscal. Como o valor
 muitas vezes vem copiado de planilhas com “R$” e vírgula, seu programa deve:

1. Pedir para o usuário digitar o valor bruto (Ex: R$ 5.000,00).

2. Limpar o texto removendo o “R$” e trocando a vírgula por ponto.

3. Converter para número decimal (float).

4. Calcular o valor do imposto (15% do valor bruto).

5. Exibir uma mensagem formatada com f-string mostrando o valor do imposto com duas casas decimais.'''

#valor bbruto
valor_bruto = float(input('digite o valor do faturamento: ')
                    .replace('R$', '') 
                    .replace('.', '')
                    .replace(',', '.'))


imposto = valor_bruto * 0.15

print(f'o valor do imposto é R${imposto:,.2f}'
      .replace(',', 'x')
      .replace('.', ',')
      .replace('x','.'))
    