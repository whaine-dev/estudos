import java.util.Scanner;

public class log{
    
    public static void linha() {
        System.out.print("==============================\n");
    }
    
    public static void main(String[] args) {
       var entrada = new Scanner(System.in);
        
        linha();
        System.out.printf("true && true = %s\n", true && true);
        System.out.printf("false && false = %s\n", false && false);
        System.out.printf("true && false = %s\n", true && false);
        System.out.printf("false && true = %s\n", false && true);
        linha();
        System.out.printf("true || true = %s\n", true || true);
        System.out.printf("false || false = %s\n", false || false);
        System.out.printf("true || false = %s\n", true || false);
        System.out.printf("false || true = %s\n", false || true);
        linha();
        System.out.printf("true = %s\n", !true);
        System.out.printf("false = %s\n", !false);
        linha();
        
        /*System.out.print("Digite sua idade: ");
        var idade = entrada.nextInt();
        
        if(idade = 18) {
            System.out.print("Você é maior de idade!");
        } else {
            System.out.print("Você é menor de idade!");
        }*/
    }
}