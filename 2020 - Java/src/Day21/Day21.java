package Day21;

import util.Handler;

import java.sql.Array;
import java.util.*;

public class Day21 {

    public static Map<String, ArrayList<String>> alergenDef;
    public static ArrayList<String> ingredientList;

    public static void main(String[] args) throws Exception {

        String str = Handler.fileAsString(21, "input.txt");
        str = str.replace("\n", "");

        String[] splitStr = str.split("\\)");

        alergenDef = new HashMap<>();
        ingredientList = new ArrayList<>();

        for(String line : splitStr) {

            String[] split = line.split("\\(contains");

            String al = split[1];
            String[] alArr = al.split(",");

            String ing = split[0];
            String[] ingArr = ing.split(" ");

            for(String a : ingArr)
                ingredientList.add(a);

            for(String alerg : alArr) {

                alerg = alerg.trim();
                combineListToMap(alerg, ingArr);
            }

        }

        boolean done = false;
        ArrayList<String> assigned = new ArrayList<>();

        while(!done) {

            done = true;

            for (String key : alergenDef.keySet()) {

                ArrayList<String> val = alergenDef.get(key);

                if(val.size() == 1) {

                    assigned.add(val.get(0));
                } else {

                    for(String a : assigned) {

                        if(val.contains(a))
                            val.remove(a);
                    }
                    done = false;
                }

                alergenDef.put(key, val);
            }
        }

        ArrayList<String> unassigned = new ArrayList<>(ingredientList);

        for(String ingredient : ingredientList) {

            if(assigned.contains(ingredient))
                unassigned.remove(ingredient);
        }

        Map<String, ArrayList<String>> sortedList = new TreeMap<String, ArrayList<String>>(alergenDef);

        String canonical = "";

        for(String key : sortedList.keySet()) {

            canonical += sortedList.get(key).get(0) + ",";
        }

        System.out.println(canonical);
    }

    public static void combineListToMap(String key, String[] arr) {

        ArrayList<String> list = new ArrayList<>();

        for(String a : arr) {
            list.add(a);
        }

        ArrayList<String> newList = new ArrayList<>();
        ArrayList<String> currList = new ArrayList<>();

        if(alergenDef.containsKey(key))
            currList = alergenDef.get(key);
        else
            newList = new ArrayList<>(list);

        for(String curr : list) {

            if(currList.contains(curr))
                newList.add(curr);
        }

        alergenDef.put(key, newList);
    }
}
