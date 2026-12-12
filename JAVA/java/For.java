import java.util.Scanner;

public class For{
  public static void main(String[] args) {
    var entrada = new Scanner(System.in);

    for(int i = 0; i <10; i++) {
      System.out.printf("\n%d Digite seu nome: ", i+1);
      var nome = entrada.nextLine();

      if(nome.equalsIgnoreCase("Exit")) break;

      if(i == 9) {
        System.out.printf("\n\nFim da execução");
      }
    }


  }
}