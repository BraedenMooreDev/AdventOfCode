package Day7;

import util.Handler;

import java.util.ArrayList;
import java.util.Arrays;

public class Day7 {

    public static ArrayList<Integer> arr;

    public static void main(String[] args) throws Exception {

        String in = Handler.fileAsString(7, "input.txt");
        in = in.replace("\n", "");
        String[] inSplit = in.split(",");
        arr = new ArrayList<>();

        int min = Integer.MAX_VALUE;
        int max = 0;

        for(int i = 0; i < inSplit.length; i++) {
            int a = Integer.parseInt(inSplit[i]);

            if(a < min)
                min = a;

            if(a > max)
                max = a;

            arr.add(a);
        }

        int best = Integer.MAX_VALUE;

        for(int i = min; i < max; i++) {

            int total = 0;

            for(int pos : arr) {

                int dist = Math.abs(pos - i);

                for(int j = 0; j <= dist; j++) {

                    total += j;
                }

            }

            if(total < best)
                best = total;
        }

        System.out.println(best);
    }
}
