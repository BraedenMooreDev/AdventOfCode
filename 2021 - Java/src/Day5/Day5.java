package Day5;

import util.Handler;

import java.util.*;

public class Day5 {

    public static int[][] ventMap;

    public static void main(String[] args) throws Exception {

        String in = Handler.fileAsString(5, "input.txt");
        String[] inSplit = in.split("\n");

        List<List<Integer[]>> ventConnections = new ArrayList<>();

        int largestX = 0;
        int largestY = 0;

        for(int i = 0; i < inSplit.length; i++) {

            String[] lineSplit = inSplit[i].split(" -> ");

            String[] start = lineSplit[0].split(",");
            String[] end = lineSplit[1].split(",");

            Integer[] a = new Integer[2];
            Integer[] b = new Integer[2];

            a[0] = Integer.parseInt(start[0]);
            a[1] = Integer.parseInt(start[1]);
            b[0] = Integer.parseInt(end[0]);
            b[1] = Integer.parseInt(end[1]);

            if(a[0] > largestX)
                largestX = a[0];
            if(b[0] > largestX)
                largestX = b[0];

            if(a[1] > largestY)
                largestY = a[1];
            if(b[1] > largestY)
                largestY = b[1];

            ventConnections.add(new ArrayList(Arrays.asList(a, b)));
        }

        ventMap = new int[largestY + 1][largestX + 1];

        for(List<Integer[]> connection : ventConnections) {

            int x0 = connection.get(0)[0];
            int y0 = connection.get(0)[1];
            int x1 = connection.get(1)[0];
            int y1 = connection.get(1)[1];

            int xFactor = 0;
            int yFactor = 0;

            if(x1 > x0)
                xFactor = 1;
            else if(x1 < x0)
                xFactor = -1;

            if(y1 > y0)
                yFactor = 1;
            else if(y1 < y0)
                yFactor = -1;

            int dist = Math.abs(x1 - x0);

            if(xFactor == 0)
                dist = Math.abs(y1 - y0);


            System.out.printf("%d %d -> %d %d : %d, %d %d\n", x0, y0, x1, y1, dist, xFactor, yFactor);

            for(int i = 0; i <= dist; i++) {

                ventMap[y0 + i * yFactor][x0 + i * xFactor]++;
            }
        }

        int danger = 0;

        System.out.println();
        for(int[] row : ventMap) {
            for(int cell : row) {
                if(cell >= 2)
                    danger++;
                if(cell == 0)
                    System.out.print(".");
                else
                    System.out.print(cell + "");
            }
            System.out.print("\n");
        }

        System.out.println(danger);
    }
}
