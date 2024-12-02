package Day24;

import util.Handler;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.regex.MatchResult;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

public class Day24 {

    public static List<List<Integer>> flipped;
    private static List<List<Integer>> toFlip;
    private static List<List<Integer>> checked;
    private static int recursionDepth = 0;

    public static void main(String[] args) {

        List<String> str = Handler.fileAsStringArr(24, "input.txt");
        flipped = new ArrayList<>();

        for(String line : str) {

            List<String> dirArr = Handler.applyRegex(line, "([s|n].|.)");

            int posX = 0;
            int posY = 0;

            for(String dir : dirArr) {

                switch(dir) {

                    case "ne":
                        posX += 1;
                        posY += 1;
                        break;
                    case "e":
                        posX += 2;
                        break;
                    case "se":
                        posX += 1;
                        posY -= 1;
                        break;
                    case "sw":
                        posX -= 1;
                        posY -= 1;
                        break;
                    case "w":
                        posX -= 2;
                        break;
                    case "nw":
                        posX -= 1;
                        posY += 1;
                        break;
                    default:
                        System.err.println("INCORRECT COMMAND");
                }
            }

            ArrayList<Integer> pos = new ArrayList<>(Arrays.asList(posX, posY));

            if(flipped.contains(pos))
                flipped.remove(pos);
            else
                flipped.add(pos);
        }

        for(int days = 0; days < 100; days++) {

            toFlip = new ArrayList<>();
            checked = new ArrayList<>();

            for(List<Integer> pos : flipped) {

                int x = pos.get(0);
                int y = pos.get(1);

                List<List<Integer>> neighborsList = new ArrayList<>();
                neighborsList.add(Arrays.asList(x + 1, y + 1));
                neighborsList.add(Arrays.asList(x + 2, y));
                neighborsList.add(Arrays.asList(x + 1, y - 1));
                neighborsList.add(Arrays.asList(x - 1, y - 1));
                neighborsList.add(Arrays.asList(x - 2, y));
                neighborsList.add(Arrays.asList(x - 1, y + 1));

                checkTile(pos);

                for(List<Integer> neighbor : neighborsList)
                    if(!flipped.contains(neighbor))
                        checkTile(neighbor);
            }

            System.out.println(days);

            for(List<Integer> pos : toFlip) {

                if(flipped.contains(pos))
                    flipped.remove(pos);
                else
                    flipped.add(pos);
            }
        }

        System.out.println(flipped.size());
    }

    public static void checkTile(List<Integer> pos) {

        int blackNeighbors = 0;
        int x = pos.get(0);
        int y = pos.get(1);

        if(checked.contains(pos))
            return;

        checked.add(pos);

        List<List<Integer>> neighborsList = new ArrayList<>();
        neighborsList.add(Arrays.asList(x + 1, y + 1));
        neighborsList.add(Arrays.asList(x + 2, y));
        neighborsList.add(Arrays.asList(x + 1, y - 1));
        neighborsList.add(Arrays.asList(x - 1, y - 1));
        neighborsList.add(Arrays.asList(x - 2, y));
        neighborsList.add(Arrays.asList(x - 1, y + 1));

        for(List<Integer> neighbor : neighborsList)
            if(flipped.contains(neighbor))
                blackNeighbors++;

        if(flipped.contains(pos)) { // Black Rule

            if(blackNeighbors == 0 || blackNeighbors > 2)
                toFlip.add(pos);

        } else { // White Rule

            if (blackNeighbors == 2)
                toFlip.add(pos);
        }
    }
}