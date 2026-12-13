import java.util.Scanner;
import java.util.Arrays;

public class exe01{
  public static void main(String[] args) {
    var entrada = new Scanner(System.in);

    String mes[] = {"jan", "fev", "mar", "abr", "mai", "jun", "jul", 
    "ago", "set", "out", "nov", "dez"};

    int tot[] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};

    for(int i = 0; i <=mes.length; i++) {
      System.out.printf("O mês de %s tem %d dias\n", mes[i], tot[i]);
    }

    int num[] = {17, 4, 7, 10, 13};

    Arrays.sort(num);

    int bus = Arrays.binarySearch(num, 10);

    for(int valor: num) {
      System.out.printf("%d\n", bus);
    }
  }
}