package Day1;

import util.Handler;

import java.util.ArrayList;

public class Day1 {

    public static void main(String[] args) throws Exception {

        ArrayList<Integer> arr = Handler.fileAsIntegerArr(1, "input.txt");

        int increaseCount = 0;

        for(int i = 1; i < arr.size() - 2; i++) {

            int curr = arr.get(i) + arr.get(i + 1) + arr.get(i + 2);
            int last = arr.get(i - 1) + arr.get(i) + arr.get(i + 1);

            if(curr - last > 0)
                increaseCount++;
        }

        System.out.println(increaseCount);
    }
}
