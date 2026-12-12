import java.util.Scanner;

public class bin {
    public static void main(String[] args) {
        var entrada = new Scanner(System.in);
        
        var valor = 10;
        var binario = Integer.toBinaryString(valor);
        System.out.printf("Primeiro número da operação %s (representação binária %s)\n", valor, binario);
        
        var valor2 = 10;
        var binario2 = Integer.toBinaryString(valor2);
        System.out.printf("Segundo número da operação %s (representação binária %s)\n", valor2, binario2);
        
        System.out.printf(" %s | %s = %s\n", valor, valor2, valor | valor2);
        
        var result = valor ^ valor2;
        var binarioResult =Integer.toBinaryString(result);
        
        System.out.printf(" %s ^ %s = %s (repesentação binária %s) \n", valor, valor2, result, binarioResult);
        System.out.printf(Integer.toBinaryString(Integer.MAX_VALUE));
    }
}