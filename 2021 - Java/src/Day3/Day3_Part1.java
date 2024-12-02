package Day3;

import util.Handler;

import java.util.ArrayList;

public class Day3_Part1 {

    public static void main(String[] args) throws Exception {

        ArrayList<String> arr = Handler.fileAsStringArr(3, "input.txt");

        String gamma = "";
        String epsilon = "";

        for(int i = 0; i < 12; i++) {

            int zeros = 0;
            int ones = 0;

            for(String s : arr) {

                String c = s.charAt(i) + "";

                if(c.equals("0"))
                    zeros++;
                else
                    ones++;
            }

            if(zeros > ones) {
                gamma += "0";
                epsilon += "1";
            } else {
                gamma += "1";
                epsilon += "0";
            }
        }

        System.out.println(Integer.parseInt(gamma, 2) * Integer.parseInt(epsilon, 2));
    }
}
