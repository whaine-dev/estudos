
import java.util.Scanner;

public class desafio1 {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        String operacao = scanner.nextLine();

        if (operacao.equals("DEPOSITO") ||
            operacao.equals("SAQUE") ||
            operacao.equals("TRANSFERENCIA")) {

            System.out.println("VALID");

        } else {
            System.out.println("INVALID");
        }

        scanner.close();
    }
}
