package Day19;

import util.Handler;

import java.util.*;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class Day19 {

    public static Map<Integer, String> rules = new HashMap<>();
    public static ArrayList<String> validMsg = new ArrayList<>();
    public static ArrayList<String> allMsg = new ArrayList<>();

    public static void main(String[] args) throws Exception {

        String str = Handler.fileAsString(19, "input.txt");
        str = str.replace("\"", "");
        String[] strSplit = str.split("\n\n");

        for(String ruleLine : strSplit[0].split("\n")) {
            String[] split = ruleLine.split(": ");
            rules.put(Integer.parseInt(split[0]), split[1]);
        }

        Map<Integer, String> tempRules = new HashMap<>(rules);
        SortedSet<Integer> sortedKeys = new TreeSet<>(rules.keySet());
        rules = new HashMap<>();

        for(Integer key : sortedKeys) {

            rules.put(key, tempRules.get(key));
        }

        System.out.println(rules);

        rules.replace(8, "42 _+");
        rules.replace(11, "42 _*? 31 _+");

        String regex = "^" + regexify("0") + "$";

        Pattern pattern = Pattern.compile(regex);

        String regex42 = "^" + regexify("42");
        String regex31 = "^" + regexify("31");

        Pattern pattern42 = Pattern.compile(regex42);
        Pattern pattern31 = Pattern.compile(regex31);

        for(String msgLine : strSplit[1].split("\n")) {

            String line = new String(msgLine);
            allMsg.add(msgLine);

            int count42 = 0;
            int count31 = 0;
            boolean finished42 = false;

            Matcher matcher42 = pattern42.matcher(line);

            while(!finished42) {

                if(!finished42 && matcher42.find()) {
                    count42++;
                    line = line.substring(matcher42.end());
                    matcher42 = pattern42.matcher(line);
                } else if(count42 > 0) {
                    finished42 = true;
                }

                if(count42 == 0)
                    break;
            }

            if(finished42) {

                Matcher matcher31 = pattern31.matcher(line);

                while(line.length() > 0) {

                    if(matcher31.find()) {
                        count31++;
                        line = line.substring(matcher31.end());
                        matcher31 = pattern31.matcher(line);
                    } else {
                        break;
                    }

                    if(count31 == 0)
                        break;
                }

                if(line.length() == 0 && count31 > 0 && count42 > count31)
                    validMsg.add(msgLine);
            }

        }

        System.out.println(regexify("42"));
        System.out.println(regexify("31"));

        System.out.println();
        System.out.println(allMsg.size());
        System.out.println("Ans: " + validMsg.size());
    }

    public static String regexify(String ruleKey) {

        if(ruleKey.equals("a") || ruleKey.equals("b")) {
            return ruleKey;
        }

        if(ruleKey.contains("_"))
            return ruleKey.substring(1);

        String rule = rules.get(Integer.parseInt(ruleKey));
        String regexRule = "";

        boolean hasOr = false;

        for(String arg : rule.split(" ")) {

            if(arg.equals("|")) {
                regexRule += "|";
                hasOr = true;
            } else {
                regexRule += regexify(arg);
            }
        }

        if(hasOr)
            regexRule = "(" + regexRule + ")";

        return regexRule;
    }
}
