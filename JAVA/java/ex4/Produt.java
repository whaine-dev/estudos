import java.util.Scanner;

public class Produt{
    public static void main(String[] args) {
        var entrada = new Scanner(System.in);
        Criar pdt = new Criar();
        int opcao, notEstoque;
        float notNegativo, novoValor;
        do{
            do{
                System.out.printf("=== Sistema de Gerenciamenro de Produto ===\n\n");

                System.out.printf("1 - Cadastrar um Produto\n");
                System.out.printf("2 - Consultar os dados do produto\n");
                System.out.printf("3 - Consultar a quantidade disponivel em estoque\n");
                System.out.printf("4 - Adicionar unidades ao estoque\n");
                System.out.printf("5 - Remover unidade do estoque\n");
                System.out.printf("6 - Atualizar o preço do produto\n");
                System.out.printf("7 - Verificar se existe estoque disponível\n");
                System.out.printf("0 - sair\n\n");
                System.out.printf("Escolha uma opção: ");
                opcao = entrada.nextInt();

                if(opcao < 0 || opcao > 7) {
                    System.out.printf("Opção invalida, tente novamente!");
                }

            }while(opcao < 0 || opcao > 7);

            if(opcao == 1) {
                System.out.printf("=== Cadastro de Produto ===\n\n");

                entrada.nextLine();
                System.out.printf("Digite nome do Produto: ");
                pdt.setNome(entrada.nextLine());

                System.out.printf("Digite o código: ");
                pdt.setCodigo(entrada.nextInt());
                do {
                    System.out.printf("Digite o preço: R$");
                    notNegativo = entrada.nextFloat();
                    if(notNegativo < 1) {
                        System.out.printf("O preço não pode ser Negativo!");
                    }
                    if(notNegativo == 0){
                        System.out.printf("O preço não pode ser R$0");
                    }
                }while(notNegativo < 1);
                pdt.setPreco(notNegativo);

                do {
                    System.out.printf("Digite a Quantidade de Estoque: ");
                    notEstoque = entrada.nextInt();
                    if(notEstoque < 0) {
                        System.out.printf("O estoque não pode ser Negativo!");
                    }
                }while(notEstoque < 0);
                pdt.setQuantidadEstoque(notEstoque);
            } else if(opcao == 2) {
                System.out.printf("=== Consultar dados do Produto ===\n\n");
                System.out.printf("Nome: %s\n", pdt.getNome());
                System.out.printf("Código: %s\n", pdt.getCodigo());
                System.out.printf("Preço: %.2f\n", pdt.getPreco());
                System.out.printf("Estoque: %d\n\n", pdt.getQuantidadEstoque());
            } else if(opcao == 3) {
                System.out.printf("=== Consultar quantidade disponivel em estoque ===\n\n");
                System.out.printf("Qunatidade disponivel no Estoque: %d\n", pdt.getQuantidadEstoque());
            } else if(opcao == 4) {
                System.out.printf("=== Adicionar unidade ao Estoque ===\n\n");
                System.out.printf("Digite a quantidade que deseja adinionar: ");
                pdt.setAdicionarEstoque(entrada.nextInt());
            } else if(opcao == 5) {
                System.out.printf("=== Remover unidade do Estoque ===\n\n");
                System.out.printf("Digite a quantidade a remover: ");
                pdt.setRemoverrEstoque(entrada.nextInt());
            }else if(opcao == 6) {
                do{System.out.printf("=== Atualizar o preço do Estoque ===\n\n");
                    System.out.printf("Digite a novo Valor: ");
                    novoValor = entrada.nextFloat();

                    if (novoValor < 1) {
                        System.out.printf("O valor não pode ser 0 e nem menor que 0");
                    }
                }while(novoValor < 1);
                pdt.setPreco(novoValor);

            }else if(opcao == 7) {
                System.out.printf("=== Verificar se existe Estoque Disponivel ===\n");
                System.out.println(pdt.getVerificar());
            } else{
                System.out.printf("NUM");
            }
        }while (opcao != 0);
    }
}
