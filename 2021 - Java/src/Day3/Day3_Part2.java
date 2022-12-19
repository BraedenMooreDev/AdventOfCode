package Day3;

import util.Handler;

import java.util.ArrayList;

public class Day3_Part2 {

    public static void main(String[] args) throws Exception {

        ArrayList<String> arr = Handler.fileAsStringArr(3, "input.txt");

        ArrayList<String> oxyArr = new ArrayList<>(arr);
        ArrayList<String> co2Arr = new ArrayList<>(arr);

        for(int i = 0; i < 12; i++) {

            ArrayList<String> zeros = new ArrayList<>();
            ArrayList<String> ones = new ArrayList<>();

            for(String s : oxyArr) {

                String c = s.charAt(i) + "";

                if(c.equals("0"))
                    zeros.add(s);
                else
                    ones.add(s);
            }

            if(oxyArr.size() == 1)
                break;

            if(zeros.size() > ones.size()) {

                oxyArr.removeAll(ones);
            } else {

                oxyArr.removeAll(zeros);
            }
        }

        for(int i = 0; i < 12; i++) {

            ArrayList<String> zeros = new ArrayList<>();
            ArrayList<String> ones = new ArrayList<>();

            for(String s : co2Arr) {

                String c = s.charAt(i) + "";

                if(c.equals("0"))
                    zeros.add(s);
                else
                    ones.add(s);
            }

            if(co2Arr.size() == 1)
                break;

            if(zeros.size() > ones.size()) {

                co2Arr.removeAll(zeros);
            } else {

                co2Arr.removeAll(ones);
            }
        }

        System.out.println(oxyArr);
        System.out.println(co2Arr);

        System.out.println(Integer.parseInt(oxyArr.get(0), 2) * Integer.parseInt(co2Arr.get(0), 2));
    }
}
