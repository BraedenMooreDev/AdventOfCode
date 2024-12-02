package Day14;

import util.Handler;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;

public class Day14 {

    public static Map<String, Character> pairs;

    public static void main(String[] args) throws Exception {

        pairs = new HashMap<>();
        String in = Handler.fileAsString(Integer.parseInt(Day14.class.getName().substring(3, Day14.class.getName().indexOf('.'))), "input.txt");
        String template = in.split("\n\n")[0];
        String[] inPairs = in.split("\n\n")[1].split("\n");

        Map<String, Long> pairCount = new HashMap<>();
        Map<Character, Long> letterCount = new HashMap<>();

        for(int i = 0; i < template.length() - 1; i++) {

            Character letter = template.charAt(i);
            String pair = template.substring(i, i + 2);

            if(pairCount.containsKey(pair))
                pairCount.replace(pair, pairCount.get(pair) + 1l);
            else
                pairCount.put(pair, 1l);

            if(letterCount.containsKey(letter))
                letterCount.replace(letter, letterCount.get(letter) + 1l);
            else
                letterCount.put(letter, 1l);
        }

        char lastChar = template.charAt(template.length() - 1);
        long currLetterCountOfLast = letterCount.containsKey(lastChar) ? letterCount.get(lastChar) : 0;
        letterCount.put(lastChar, currLetterCountOfLast + 1l);

        for(int i = 0; i < inPairs.length; i++) {

            String[] pairString = inPairs[i].split(" -> ");
            pairs.put(pairString[0], pairString[1].charAt(0));
        }

        Map<String, Long> newPairCount;

        for(int steps = 0; steps < 40; steps++) {

            newPairCount = new HashMap<>(pairCount);

            for(Map.Entry<String, Long> entry : pairCount.entrySet()) {

                if(entry.getValue() == 0)
                    continue;

                Character letter = pairs.get(entry.getKey());
                String pairA = entry.getKey().charAt(0) + "" + letter;
                String pairB = letter + "" + entry.getKey().charAt(1);

                long currPairVal = newPairCount.containsKey(entry.getKey()) ? newPairCount.get(entry.getKey()) : 0;
                newPairCount.put(entry.getKey(), currPairVal - entry.getValue());

                long currPairAVal = newPairCount.containsKey(pairA) ? newPairCount.get(pairA) : 0;
                newPairCount.put(pairA, currPairAVal + entry.getValue());

                long currPairBVal = newPairCount.containsKey(pairB) ? newPairCount.get(pairB) : 0;
                newPairCount.put(pairB, currPairBVal + entry.getValue());

                long currLetterVal = letterCount.containsKey(letter) ? letterCount.get(letter) : 0;
                letterCount.put(letter, currLetterVal + entry.getValue());
            }

            System.out.println(newPairCount);
            pairCount = newPairCount;
        }

        long max = Long.MIN_VALUE;
        long min = Long.MAX_VALUE;

        for(Long val : letterCount.values()) {

            if(val > max)
                max = val;

            if(val < min)
                min = val;
        }

        System.out.println(max - min);
    }
}
