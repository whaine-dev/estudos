import java.util.Scanner;

public class operadores{
    
    public static void main(String[] args) {
        var entrada = new Scanner(System.in);
        
        System.out.print("Informe o primeiro número: ");
        var num1 = entrada.nextInt();
        
        System.out.print("Informe o segundo valor: ");
        var num2 = entrada.nextInt();
        
        System.out.printf("%d + %d = %d\n", num1++, num2, num1 + num2); //adição
        System.out.printf("%d - %d = %d\n", num1, num2, num1 - num2); //subtração
        System.out.printf("%d x %d = %d\n", num1, num2, num1 * num2); //multiplicação
        System.out.printf("%d / %d = %d\n", num1, num2, num1 / num2); //divisão
        System.out.printf("%d %% %d = %d\n", num1++, num2, num1 % num2); //resto da divisão
    }
    
}