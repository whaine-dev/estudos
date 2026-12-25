import java.util.Scanner;

public class exClass{
    public static void main(String[] args) {
        var entrada = new Scanner(System.in);

        var ponto = new Person();



        /*System.out.printf("=== Digite os campos a baixo ===\n");
        System.out.printf("Nome de sua rua: ");
        ponto.setEndereco(entrada.nextLine());
        System.out.printf("Número: ");
        ponto.setNumero(entrada.nextInt());
        entrada.nextLine();
        System.out.printf("CEP: ");
        ponto.setCep(entrada.nextLine());
        System.out.printf("Bairro: ");
        ponto.setBairro(entrada.nextLine());
        System.out.printf("Cidade: ");
        ponto.setCidade(entrada.nextLine());
        System.out.printf("Estado: ");
        ponto.setEstado(entrada.nextLine());

        System.out.printf("=== Suas Informçãos ===");
        System.out.printf("Rua: %s\n", ponto.getEndereco());
        System.out.printf("Número: %s\n", ponto.getNumero());
        System.out.printf("CEP: %s\n", ponto.getCep());
        System.out.printf("Bairro: %s\n", ponto.getBairro());
        System.out.printf("Cidade: %s\n", ponto.getCidade());
        System.out.printf("Estada: %s\n", ponto.getEstado());*/

        var male = new Person();
        var famale = new Person();

        male.setName("whaine");
        male.setIdade(24);

        famale.setName("aurora");
        famale.setIdade(21);

        System.out.printf("nome do homem: %s\n", male.getName());
        System.out.printf("idade do homem: %d\n", male.getIdade());
        System.out.printf("nome da mulher: %s\n", famale.getName());
        System.out.printf("idade da mulher: %d\n", famale.getIdade());






    }
}