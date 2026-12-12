import java.util.Scanner;

public class Exercicio {

  public static void main(String[] args) {
    var entrada = new Scanner(System.in);
      System.out.printf("==========================\n");
      fulano();
      System.out.printf("==========================\n\n");

      System.out.printf("==========================\n");
      System.out.printf("\nDigite o valor de um lado: ");
      var lado1 = entrada.nextInt();

      System.out.printf("Digite o valor do outro lado: ");
      var lado2 = entrada.nextInt();

      area(lado1, lado2);
      System.out.printf("==========================\n\n");

      System.out.printf("==========================\n");
      System.out.printf("Digite a base do retângulo: ");
      var base = entrada.nextInt();

      System.out.printf("Digite a Altura do retângulo: ");
      var altura = entrada.nextInt();

      retangulo(base, altura);
      System.out.printf("==========================\n\n");


      System.out.printf("==========================\n");
      System.out.printf("Digite a idade da primeira pessoa: ");
      var id1 = entrada.nextInt();

      System.out.printf("Digite o nome da segunda pessoa: ");
      var id2 = entrada.nextInt();

      idade(id1, id2);
      System.out.printf("==========================");

  }

  public static void idade(int a, int b) {

    if(a > b) {
      int diferencia = a - b;

      System.out.printf("A diferendia de idade da primeira pessoa é: %d\n", diferencia);

    } else {
      int diferencia2 = b - a; 

      System.out.printf("A diferencia de idade da segunda pessoa é: %d\n", diferencia2);
    }


  }

  public static void retangulo(int b, int a) {
    float area = (b * a) / 2;

    System.out.printf("ALtura: %.2f\n", area);
  }

  public static void area(int l1, int l2) {
    int area = l1 * l2;

      System.out.printf("Valor da área é %d\n", area);

  }

  public static void fulano() {
    var entrada = new Scanner(System.in);

    System.out.printf("Digite seu nome: ");
    var nome = entrada.nextLine();

    System.out.printf("Digite sua idade: ");
    var idade = entrada.nextInt();

    System.out.printf("Olá, %s, você tem %d anos\n", nome, idade);

  }
}