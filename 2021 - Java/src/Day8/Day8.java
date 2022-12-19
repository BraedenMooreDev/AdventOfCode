package Day8;

import util.Handler;

import java.util.*;

public class Day8 {

    public static ArrayList<String> input;
    public static ArrayList<String> output;
    public static Map<Character, String> poss;
    public static Map<String, Integer> segmentDef;
    public static Map<Integer, String> inverseSegmentDef;
    public static String knownCharacters;

    public static void main(String[] args) throws Exception {

        ArrayList<String> in = Handler.fileAsStringArr(8, "input.txt");

        segmentDef = new HashMap<>();
        segmentDef.put("abcefg", 0);
        segmentDef.put("cf", 1);
        segmentDef.put("acdeg", 2);
        segmentDef.put("acdfg", 3);
        segmentDef.put("bcdf", 4);
        segmentDef.put("abdfg", 5);
        segmentDef.put("abdefg", 6);
        segmentDef.put("acf", 7);
        segmentDef.put("abcdefg", 8);
        segmentDef.put("abcdfg", 9);

        inverseSegmentDef = new HashMap<>();
        for(Map.Entry<String, Integer> set : segmentDef.entrySet()) {

            inverseSegmentDef.put(set.getValue(), set.getKey());
        }

        int total = 0;

        for(int i = 0; i < in.size(); i++) {

            knownCharacters = "";

            input = new ArrayList<>();
            output = new ArrayList<>();

            String[] split = in.get(i).split(" \\| ");
            for(String s : split[0].split(" "))
                input.add(s);

            for(String s : split[1].split(" "))
                output.add(s);

            poss = new HashMap<>();
            poss.put('a', "");
            poss.put('b', "");
            poss.put('c', "");
            poss.put('d', "");
            poss.put('e', "");
            poss.put('f', "");
            poss.put('g', "");

            for(String val : input) {

                if(val.length() == 2) { // Display 1
                    changeMap('c', val);
                    changeMap('f', val);
                } else if(val.length() == 4) { // Display 4
                    changeMap('b', val);
                    changeMap('c', val);
                    changeMap('d', val);
                    changeMap('f', val);
                } else if(val.length() == 3) { // Display 7
                    changeMap('a', val);
                    changeMap('c', val);
                    changeMap('f', val);
                } else if(val.length() == 7) { // Display 8
                    changeMap('a', val);
                    changeMap('b', val);
                    changeMap('c', val);
                    changeMap('d', val);
                    changeMap('e', val);
                    changeMap('f', val);
                    changeMap('g', val);
                }
            }

            for(char c : poss.get('a').toCharArray()) {

                if(!poss.get('c').contains(c + "")) {
                    poss.replace('a', c + "");
                    knownCharacters += c;
                    break;
                }
            }

            for(String val : input) {

                if(val.length() == 6) {

                    for(char c : poss.get('c').toCharArray()) {

                        if (!val.contains(c + "")) {
                            poss.replace('c', (c + ""));
                            poss.replace('f', poss.get('f').replace(poss.get('c'), ""));
                            knownCharacters += poss.get('c');
                            knownCharacters += poss.get('f');
                            break;
                        }
                    }
                }
            }

            collapseMap();

            for(String val : input) {

                if(val.length() == 6) {

                    for(char c : poss.get('d').toCharArray()) {

                        if (!val.contains(c + "")) {
                            poss.replace('d', (c + ""));
                            knownCharacters += c;
                            break;
                        }
                    }
                }
            }

            collapseMap();

            for(String val : input) {

                if(val.length() == 6) {

                    for(char c : poss.get('e').toCharArray()) {

                        if (!val.contains(c + "")) {
                            poss.replace('e', (c + ""));
                            knownCharacters += c;
                            break;
                        }
                    }
                }
            }

            collapseMap();
            collapseMap();

            Map<String, String> inversePoss = new HashMap<>();

            for(Map.Entry<Character, String> set : poss.entrySet()) {

                inversePoss.put(set.getValue(), set.getKey() + "");
            }

            String outputVal = "";

            for(String val : output) {

                String newStr = "";

                for(char c : val.toCharArray()) {
                    newStr += inversePoss.get("" + c);
                }

                newStr = sortString(newStr);
                outputVal += segmentDef.get(newStr).toString();
            }

            total += Integer.parseInt(outputVal);
        }

        printSegment(total);
    }

    public static void printSegment(String val) {

        val = sortString(val);
        printSegment(segmentDef.get(val));
    }

    public static void printSegment(int val) {

        for(char character : (val + "").toCharArray()) {
            String i = inverseSegmentDef.get(Integer.parseInt(character + ""));
            System.out.print(" " + (i.contains("a") ? "0000" : "....") + "  ");
        }

        System.out.print("\n");

        for(char character : (val + "").toCharArray()) {
            String i = inverseSegmentDef.get(Integer.parseInt(character + ""));
            System.out.print((i.contains("b") ? "0" : ".") + "    " + (i.contains("c") ? "0" : ".") + " ");
        }

        System.out.print("\n");

        for(char character : (val + "").toCharArray()) {
            String i = inverseSegmentDef.get(Integer.parseInt(character + ""));
            System.out.print((i.contains("b") ? "0" : ".") + "    " + (i.contains("c") ? "0" : ".") + " ");
        }

        System.out.print("\n");

        for(char character : (val + "").toCharArray()) {
            String i = inverseSegmentDef.get(Integer.parseInt(character + ""));
            System.out.print(" " + (i.contains("d") ? "0000" : "....") + "  ");
        }

        System.out.print("\n");

        for(char character : (val + "").toCharArray()) {
            String i = inverseSegmentDef.get(Integer.parseInt(character + ""));
            System.out.print((i.contains("e") ? "0" : ".") + "    " + (i.contains("f") ? "0" : ".") + " ");
        }

        System.out.print("\n");

        for(char character : (val + "").toCharArray()) {
            String i = inverseSegmentDef.get(Integer.parseInt(character + ""));
            System.out.print((i.contains("e") ? "0" : ".") + "    " + (i.contains("f") ? "0" : ".") + " ");
        }

        System.out.print("\n");

        for(char character : (val + "").toCharArray()) {
            String i = inverseSegmentDef.get(Integer.parseInt(character + ""));
            System.out.print(" " + (i.contains("g") ? "0000" : "....") + "  ");
        }

        System.out.print("\n");
    }

    public static String sortString(String str) {

        char[] s = str.toCharArray();
        Arrays.sort(s);
        return new String(s);
    }

    public static void collapseMap() {

        String known = knownCharacters;
        knownCharacters = "";

        for(Map.Entry<Character, String> set : poss.entrySet()) {

            if(set.getValue().length() == 1) {
                knownCharacters += set.getValue();
                continue;
            }

            String altered = "";

            for(char c : set.getValue().toCharArray()) {

                if(!known.contains(c + "")) {
                    altered += c;
                }
            }

            poss.replace(set.getKey(), altered);
        }
    }

    public static void changeMap(Character character, String possible) {

        String curr = poss.get(character);
        String next = "";

        if(curr.length() == 0)
            next = possible;
        else {

            for(char c : curr.toCharArray()) {

                if(possible.contains("" + c))
                    next += c;
            }
        }

        poss.replace(character, next);
    }
}
