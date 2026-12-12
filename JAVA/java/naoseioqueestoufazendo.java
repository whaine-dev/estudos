import java.util.Scanner;

public class naoseioqueestoufazendo{
  public static void main(String[] args) {
    var entrada = new Scanner(System.in);

    System.out.printf("Digite um número para a tabuada: ");
    var num = entrada.nextInt();

    tabuada(num);

    System.out.printf("Digite sua altura: ");
    var altura = entrada.nextFloat();

    System.out.printf("Digite seu peso: ");
    var peso = entrada.nextFloat();

    imc(altura, peso);

    System.out.printf("Digite um número: ");
    var n1 = entrada.nextInt();

    int n2;

    do{
      System.out.printf("Digite outro número maior que o primeiro: ");
      n2 = entrada.nextInt();

      if(n1 > n2) {
        System.out.printf("\nO segundo número tem que ser maior que o primeiro sua anta\n\n");
      }
    }while(n1 > n2);

    int escolha;

    do {
      System.out.printf("Escolha 1 para impar e 2 para par: \n\n");
      escolha = entrada.nextInt();

      if(escolha == 1 || escolha == 2) {
      
      } else {
        System.out.printf("A escolha tem que ser 1 ou 2: \n\n");
      }

    }while(escolha != 1 && escolha != 2);
    

    System.out.printf("Resultado: %d", impapar(n1, n2, escolha));
  
    System.out.printf("Infomre um número: ");
    var num1 = entrada.nextInt();
    while(true) {
      System.out.printf("Informe outro número: ");
      var num2 = entrada.nextInt();

      if(num2 < num1) {
        System.out.printf("Número menor que o inicial. Ignorado!zn");
        continue;
      }

      if(num2 % num1 != 0) {
        System.out.printf(num2 + " dividido por " + num1 + " tem resto diferente de 0. Encerrando...");
        break;
      }
      System.out.println(num2 + " é múltiplo de " + num1 + ". Continue!");
    }
  
  }

  public static int impapar(int i, int p, int e) {

    int impar = 0, par = 0, somaimpar = 0, somapar = 0;

    if(e == i) {
      for(int x = i; x <= p; x++) {
        if(x % 2 == 1) {
          impar++;
          somaimpar = somaimpar + x;
        }
      }
      return somaimpar;
    } else {
      for(int y = i; y <= p; y++) {
        if(y % 2 == 0) {
          par++;
          somapar = somapar + y;
        }
      }
      return somapar;
    }
  }

  public static void tabuada(int n) {
    for(int x = 1; x <= 10; x++) {
      System.out.printf("%d x %d = %d\n", n, x, n * x);
    }
  } 

  public static void imc(float a, float p) {
    var cal = p / (a * a);

    if( cal <= 18.50) {
      System.out.printf("Abaixo do peso");
    } else if(cal <= 24.99) {
      System.out.printf("Peso adequado");
    } else if(cal <= 29.99) {
      System.out.printf("Sobrepeso");
    } else if (cal <= 34.99) {
      System.out.printf("Obesidade grau I");
    } else if (cal < 39.99) {
      System.out.printf("Obesidade grau II");
    } else {
      System.out.printf("Obesidade grau III");
    }
  }

}

