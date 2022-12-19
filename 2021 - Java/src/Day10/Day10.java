package Day10;

import util.Handler;

import java.util.*;

public class Day10 {

    public static void main(String[] args) throws Exception {

        String dayName = Day10.class.getName();
        ArrayList<String> in = Handler.fileAsStringArr(Integer.parseInt(dayName.substring(3, dayName.indexOf('.'))), "input.txt");
        Map<String, Stack<Integer>> legal = new HashMap<>();
        Map<String, Integer> illegal = new HashMap<>();

        ArrayList<String> openers = new ArrayList<>(Arrays.asList("(", "[", "{", "<"));
        ArrayList<String> closers = new ArrayList<>(Arrays.asList(")", "]", "}", ">"));
        Stack<Integer> chunks;

        for(int i = 0; i < in.size(); i++) {
            String line = in.get(i);

            boolean valid = true;
            chunks = new Stack<>();

            for(int j = 0; j < line.length(); j++) {
                String c = line.charAt(j) + "";

                if(openers.contains(c)) {
                    chunks.push(openers.indexOf(c));
                } else if(closers.contains(c)) {
                    if(chunks.peek() == closers.indexOf(c))
                        chunks.pop();
                    else {
                        illegal.put(line, j);
                        valid = false;
                        break;
                    }
                }
            }

            if(valid)
                legal.put(line, chunks);
        }

        ArrayList<Long> scores = new ArrayList<>();

        for(Map.Entry<String, Stack<Integer>> entry : legal.entrySet()) {

            String newStr = "";
            Stack<Integer> needed = entry.getValue();

            if(needed.isEmpty())
                continue;

            long score = 0;

            while(!needed.isEmpty()) {

                int neededIndex = needed.pop();
                score *= 5;
                score += (neededIndex + 1);
                newStr += closers.get(neededIndex);
            }

            if(score != 0)
                scores.add(score);
        }

        Collections.sort(scores);
        System.out.println(scores.get(scores.size() / 2));
    }
}
