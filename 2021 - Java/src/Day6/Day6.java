package Day6;

import util.Handler;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Day6 {

    public static ArrayList<Integer> fishList;
    public static ArrayList<Long> counts;

    public static void main(String[] args) throws Exception {

        String in = Handler.fileAsString(6, "input.txt");
        in = in.replace("\n", "");
        String[] inSplit = in.split(",");
        fishList = new ArrayList<>();
        counts = new ArrayList<>(Arrays.asList(0l, 0l, 0l, 0l, 0l, 0l, 0l, 0l, 0l));

        for(int i = 0; i < inSplit.length; i++) {

            String a = inSplit[i];
            if(a != "") {
                int fish = Integer.parseInt(inSplit[i]);
                fishList.add(fish);
            }
        }

        for(int i = 0; i < fishList.size(); i++) {

            int val = fishList.get(i);
            counts.set(val, counts.get(val) + 1);
        }

        System.out.println(counts);

        ArrayList<Long> newCounts;

        for(int i = 0; i < 256; i++) {

            newCounts = new ArrayList<>(Arrays.asList(0l, 0l, 0l, 0l, 0l, 0l, 0l, 0l, 0l));
            for(int j = 8; j >= 0; j--) {

                if(j != 0) {

                    newCounts.set(j - 1, counts.get(j));
                } else {

                    newCounts.set(6, counts.get(0) + newCounts.get(6));
                    newCounts.set(8, counts.get(0));
                }
            }

            counts = newCounts;
        }

        Long ans = 0l;

        System.out.println(counts);

        for(Long a : counts) {

            ans += a;
        }

        System.out.println(ans);
    }
}
