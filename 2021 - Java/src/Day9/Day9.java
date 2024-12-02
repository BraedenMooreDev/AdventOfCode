package Day9;

import util.Handler;

import java.lang.reflect.Array;
import java.util.*;

public class Day9 {

    public static int[][] heightMap;
    public static ArrayList<Integer[]> lowPoints;
    public static ArrayList<Integer> basins;

    public static void main(String[] args) throws Exception {

        ArrayList<String> in = Handler.fileAsStringArr(9, "input.txt");
        heightMap = new int[in.size()][in.get(0).length()];
        lowPoints = new ArrayList<>();
        basins = new ArrayList<>();

        for(int y = 0; y < in.size(); y++) {
            String line = in.get(y);
            for(int x = 0; x < line.length(); x++) {

                int curr = Integer.parseInt(line.charAt(x) + "");
                heightMap[y][x] = curr;

                try {
                    if(Integer.parseInt(in.get(y - 1).charAt(x) + "") <= curr)
                        continue;
                } catch(IndexOutOfBoundsException e) {}

                try {
                    if(Integer.parseInt(in.get(y + 1).charAt(x) + "") <= curr)
                        continue;
                } catch(IndexOutOfBoundsException e) {}

                try {
                    if(Integer.parseInt(line.charAt(x - 1) + "") <= curr)
                        continue;
                } catch(IndexOutOfBoundsException e) {}

                try {
                    if(Integer.parseInt(line.charAt(x + 1) + "") <= curr)
                        continue;
                } catch(IndexOutOfBoundsException e) {}

                lowPoints.add(new Integer[]{x, y});
            }
        }



        for(Integer[] point : lowPoints) {

            scannedPoints = new ArrayList<>();
            basins.add(scanBasin(point));
        }

        System.out.println(basins);
        Collections.sort(basins, Collections.reverseOrder());
        System.out.println(basins);

        System.out.println(basins.get(0) * basins.get(1) * basins.get(2));
    }

    public static List<List<Integer>> scannedPoints;

    public static int scanBasin(Integer[] point) {

        int count = 1;

        int x = point[0];
        int y = point[1];
        scannedPoints.add(Arrays.asList(x, y));

        if(y > 0 && heightMap[y - 1][x] != 9 && !scannedPoints.contains(Arrays.asList(x, y - 1))) {
            count += scanBasin(new Integer[]{x, y - 1});
        }

        if(y < heightMap.length - 1 && heightMap[y + 1][x] != 9 && !scannedPoints.contains(Arrays.asList(x, y + 1))) {
            count += scanBasin(new Integer[]{x, y + 1});
        }

        if(x > 0 && heightMap[y][x - 1] != 9 && !scannedPoints.contains(Arrays.asList(x - 1, y))) {
            count += scanBasin(new Integer[]{x - 1, y});
        }

        if(x < heightMap[0].length - 1 && heightMap[y][x + 1] != 9 && !scannedPoints.contains(Arrays.asList(x + 1, y))) {
            count += scanBasin(new Integer[]{x + 1, y});
        }

        return count;
    }
}
