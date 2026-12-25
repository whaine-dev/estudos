import java.util.Scanner;

public class classonjeto {
    public static void main(String[] args) {
        var entrada = new Scanner(System.in);

        Celular[] cel = new Celular[10];

        for(int x = 0; x < 10; x++) {
            cel[x] = new Celular();
            System.out.printf("\n\n=== Informe o %d° celular ===\n", x + 1);
            System.out.printf("Digite o nome do Celular: ");
            cel[x].nome = entrada.nextLine();
            System.out.printf("Digite o tamanho da tela: ");
            cel[x].tamanhoTela = entrada.nextFloat();
            entrada.nextLine();
            System.out.printf("Digite o armazenamento: ");
            cel[x].amarzenamento = entrada.nextInt();
            entrada.nextLine();
            System.out.printf("Digite o sistema operacional: ");
            cel[x].sistemaOperacional = entrada.nextLine();
        }

        for(int y = 0; y < 10; y++) {
            System.out.printf("Celular %s com tela de %.2f come %dgb de armazenamento e Sistema Operacional %s\n",
                    cel[y].nome, cel[y].tamanhoTela, cel[y].amarzenamento, cel[y].sistemaOperacional);
        }

    }
}
