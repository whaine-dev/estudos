import java.util.Scanner;

public class cond1 {
  public static void main(String[] args) {
    var entrada = new Scanner(System.in);

    System.out.printf("Informe seu nome: ");
    var nome = entrada.nextLine();

    System.out.printf("Informe sua idade: ");
    var idade = entrada.nextInt();

    boolean emancipado = false; 
    if (idade >= 16) {
      System.out.printf("Você é emancipado: (s/n) ");
      emancipado = entrada.next().equalsIgnoreCase("s");
    }

    var candrive = ((idade >= 18) || (idade >= 16 && emancipado));

    if(candrive) {
      System.out.printf("\n\nBem vindo\n");
      System.out.printf("%s tem %d anos e é maior de idade\n", nome, idade);
      System.out.printf("%s, apesar de você ter %s anos você é emancipado e pode digirir\n", nome, idade);
    } else {
      System.out.printf("\n\nBem vindo\n");
      System.out.printf("%s tem %d anos e é menor de idade", nome, idade);
    }
  }
}