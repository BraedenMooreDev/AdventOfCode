package Day22;

import util.Handler;

import java.lang.reflect.Array;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.LinkedList;
import java.util.Queue;

public class Day22_Part2 {

    public static void main(String[] args) throws Exception {

        String str = Handler.fileAsString(22, "input.txt");
        str = str.replace("\n", " ");
        str = str.replace("Player 1: ", "");
        str = str.replace(" Player 2: ", ":");

        String[] split = str.split(":");

        Queue<Integer>[] player = new Queue[] {new LinkedList<>(), new LinkedList<>()};

        for(int i = 0; i < 2; i++) {

            for(String s : split[i].split(" ")) {

                if(s != "" && s != " ")
                    player[i].add(Integer.parseInt(s));
            }
        }

        int winnerId = game(player[0], player[1]);

        int total = 0;

        Queue<Integer> winner = player[winnerId];

        for(int i = winner.size(); i > 0; i--) {

            total += winner.remove() * i;
        }

        System.out.println(total);
    }

    public static int game(Queue<Integer> a, Queue<Integer> b) {

        ArrayList<ArrayList<Queue<Integer>>> history = new ArrayList<>();

        while(a.size() > 0 && b.size() > 0) {

            ArrayList<Queue<Integer>> archive = new ArrayList<>(Arrays.asList(new LinkedList<>(a), new LinkedList<>(b)));

            if(history.contains(archive))
                return 0;

            history.add(archive);

            int one = a.remove();
            int two = b.remove();
            int winner = -1;

            if(one <= a.size() && two <= b.size()) {

                Queue<Integer> aCopy = new LinkedList<>(a);
                Queue<Integer> bCopy = new LinkedList<>(b);
                Queue<Integer> newA = new LinkedList<>();
                Queue<Integer> newB = new LinkedList<>();

                for (int i = 0; i < one; i++)
                    newA.add(aCopy.remove());

                for (int j = 0; j < two; j++)
                    newB.add(bCopy.remove());

                winner = game(newA, newB);
            } else if(one > two)
                winner = 0;
            else
                winner = 1;

            if(winner == 0) {
                a.add(one);
                a.add(two);
            } else {
                b.add(two);
                b.add(one);
            }
        }

        if(a.size() == 0)
            return 1;
        else
            return 0;
    }
}
