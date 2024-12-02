package Day2;

import util.Handler;

import java.util.ArrayList;
import java.util.Locale;

public class Day2 {

    public static void main(String[] args) throws Exception {

        ArrayList<String> arr = Handler.fileAsStringArr(2, "input.txt");

        int pos = 0;
        int depth = 0;
        int aim = 0;

        for(int i = 0; i < arr.size(); i++) {

            String[] split = arr.get(i).split(" ");
            String cmd = split[0];
            int val = Integer.parseInt(split[1]);

            switch (cmd.toLowerCase()) {

                case "forward":
                    pos += val;
                    depth += aim * val;
                    break;
                case "down":
                    aim += val;
                    break;
                case "up":
                    aim -= val;
                    break;
            }
        }

        System.out.println(pos * depth);
    }
}
