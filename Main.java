import java.util.Random;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scan = new Scanner(System.in);
        Random rand = new Random();
        System.out.println("Podaj dułgość listy (większę lub równę 50)");
        int amount = scan.nextInt();
        int arr[];
        if (amount < 50){
            System.out.println("Za mała liczba");
            arr = new int[1];
        }
        else{
            arr = new int[amount + 1];
        }
        for(int i = 0; i < amount; i++){
            arr[i] = rand.nextInt(1, 101);
        }
        for(int i = 0; i < amount; i++){
            System.out.println(arr[i]);
        }
        System.out.println("Podaj liczbę do wyszukania");
        int nUser = scan.nextInt();
        int sum = amount+1;
        for(int i = 0; i < amount+1; i++){
            if(arr[i] == nUser){
                System.out.println("index elementu: " + i);
                arr[sum] = nUser;
            }else{
                System.out.println("Nie znaleziono liczby");
            }
        }

    }
}
