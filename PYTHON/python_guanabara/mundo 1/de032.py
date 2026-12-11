from datetime import date

ano = int(input("Descubra o ano bissexto: "))

if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 !=0 or ano % 400 == 0:
    print(f"O {ano} é bissexto: ")
else: 
    print(f"O ano não é bissexto")