package Day11;

import util.Handler;

import java.util.*;

public class Day11 {

    public static int[][] grid;

    public static void main(String[] args) throws Exception {

        ArrayList<String> in = Handler.fileAsStringArr(Integer.parseInt(Day11.class.getName().substring(3, Day11.class.getName().indexOf('.'))), "input.txt");
        grid = new int[in.size()][in.get(0).length()];

        for(int i = 0; i < in.size(); i++) {
            String line = in.get(i);

            for(int j = 0; j < line.length(); j++) {

                Character c = line.charAt(j);
                grid[i][j] = Integer.parseInt(c + "");
            }
        }

        List<List<Integer>> allFlashes = new ArrayList<>();

        int steps = 0;

        while(true) {

            steps++;

            // Perform Single Step
            for(int y = 0; y < grid.length; y++) {
                for(int x = 0; x < grid[0].length; x++) {

                    grid[y][x]++;
                }
            }

            List<List<Integer>> flashes = new ArrayList<>();

            for(int y = 0; y < grid.length; y++) {
                for(int x = 0; x < grid[0].length; x++) {

                    if(grid[y][x] > 9) {

                        flashPoint(x, y, flashes);
                    }
                }
            }

            for(List<Integer> point : flashes) {

                grid[point.get(1)][point.get(0)] = 0;
                allFlashes.add(point);
            }

            if(flashes.size() == 100) {
                System.out.println(steps);
                break;
            }
        }

//        for(int y = 0; y < grid.length; y++) {
//            for(int x = 0; x < grid[0].length; x++) {
//
//                System.out.print(grid[y][x] + " ");
//            }
//            System.out.print("\n");
//        }
    }

    public static void flashPoint(int x, int y, List<List<Integer>> flashes) {

        if(grid[y][x] <= 9 || flashes.contains(Arrays.asList(x, y)))
            return;

        flashes.add(Arrays.asList(x, y));

        try {
            grid[y - 1][x - 1]++;
            flashPoint(x - 1, y - 1, flashes);
        } catch(IndexOutOfBoundsException e) {}

        try {
            grid[y - 1][x]++;
            flashPoint(x, y - 1, flashes);
        } catch(IndexOutOfBoundsException e) {}

        try {
            grid[y - 1][x + 1]++;
            flashPoint(x + 1, y - 1, flashes);
        } catch(IndexOutOfBoundsException e) {}

        try {
            grid[y][x - 1]++;
            flashPoint(x - 1, y, flashes);
        } catch(IndexOutOfBoundsException e) {}

        try {
            grid[y][x + 1]++;
            flashPoint(x + 1, y, flashes);
        } catch(IndexOutOfBoundsException e) {}

        try {
            grid[y + 1][x - 1]++;
            flashPoint(x - 1, y + 1, flashes);
        } catch(IndexOutOfBoundsException e) {}

        try {
            grid[y + 1][x]++;
            flashPoint(x, y + 1, flashes);
        } catch(IndexOutOfBoundsException e) {}

        try {
            grid[y + 1][x + 1]++;
            flashPoint(x + 1, y + 1, flashes);
        } catch(IndexOutOfBoundsException e) {}
    }
}
