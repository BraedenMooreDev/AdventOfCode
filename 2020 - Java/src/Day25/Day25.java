package Day25;

import util.Handler;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Day25 {

    public static void main(String[] args) {

        List<Integer> in = Handler.fileAsIntegerArr(25, "input.txt");

        int sizeA = generateLoopSize(in.get(0));
        int sizeB = generateLoopSize(in.get(1));

        System.out.println(sizeA + ", " + sizeB);

        long valueA = 1;

        for(int i = 0; i < sizeA; i++) {

            valueA = valueA * in.get(1) % 20201227;
        }

        long valueB = 1;

        for(int i = 0; i < sizeB; i++) {

            valueB = valueB * in.get(0) % 20201227;
        }

        System.out.println(valueA + ", " + valueB);
    }

    public static int generateLoopSize(int target) {

        int loopSize = 0;
        int value = 1;

        while(value != target) {

            loopSize++;
            value = value * 7 % 20201227;
        }

        return loopSize;
    }
}