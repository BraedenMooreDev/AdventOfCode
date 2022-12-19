package Day22;

import util.Handler;

import java.util.*;

public class Day22_Part1 {

    public static void main(String[] args) throws Exception {

        String str = Handler.fileAsString(22, "input.txt");
        str = str.replace("\n", " ");
        str = str.replace("Player 1: ", "");
        str = str.replace(" Player 2: ", ":");

        String[] split = str.split(":");

        Queue<Integer> player[] = new Queue[] {new LinkedList<>(), new LinkedList<>()};

        for(int i = 0; i < 2; i++) {

            for(String s : split[i].split(" ")) {

                if(s != "" && s != " ")
                    player[i].add(Integer.parseInt(s));
            }
        }

        while(player[0].size() > 0 && player[1].size() > 0) {

            int one = player[0].remove();
            int two = player[1].remove();

            if(one > two) {
                player[0].add(one);
                player[0].add(two);
            } else {
                player[1].add(two);
                player[1].add(one);
            }
        }

        int total = 0;

        Queue<Integer> winner = player[0].size() > player[1].size() ? player[0] : player[1];

        for(int i = winner.size(); i > 0; i--) {

            total += winner.remove() * i;
        }

        System.out.println(total);
    }
}
