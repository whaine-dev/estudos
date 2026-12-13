import java.util.Scanner;

public class desafio2{
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        
        String codigoInformado = scanner.nextLine();
        String codigoEsperado = scanner.nextLine();
        
        if(codigoInformado.equals(codigoEsperado)) {
          System.out.printf("ACESSO LIBERADO");
        } else {
          System.out.printf("ACESSO NEGADO");
        }

        // Compare os dois textos exatamente como foram lidos.
        // Se forem identicos, exiba "ACESSO LIBERADO"; caso contrario, "ACESSO NEGADO".
        // TODO: imprima o resultado da validacao em uma unica linha.

        scanner.close();
    }
}