import java.util.Scanner;

public class While{
  public static void main(String[] args) {
    var entrada = new Scanner(System.in);

    var nome = "";
    var sobre = "";

    while (true) {
      System.out.printf("Informe um nome: ");
      nome = entrada.nextLine();

      System.out.printf("\n%s\n",nome);

      if (nome.equalsIgnoreCase("Exit")) {
        break;
      }
    }

    do {
      System.out.printf("Informe um nome: ");
      sobre = entrada.nextLine();

      System.out.printf("\n%s\n",sobre);

    }while(!sobre.equalsIgnoreCase("Exit"));


  }
}