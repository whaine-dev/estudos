import java.util.Scanner;

public class Switch{

  public static void main(String[] args){
    var entrada = new Scanner(System.in);

    IO.print("Infome um número de 1 até 7: ");
    var num = entrada.nextInt();

    var retorna = switch(num) {
        case 1, 7 -> {
          var dia = num == 1 ? "Domingo" : "Sábado";
          yield String.format("Hoje é %s, fim de semana uhuull \\o/", dia);
        }
        
        case 2 -> "Segunda-feira";
   
        case 3 -> "Terça-feira";
        
        case 4 -> "Quarta-feira";
        
        case 5 -> "Quinta-feira";

        case 6 -> "Sexta-feira";

        default -> "nenhum das opção";
    };

      System.out.printf(retorna);

  }



}