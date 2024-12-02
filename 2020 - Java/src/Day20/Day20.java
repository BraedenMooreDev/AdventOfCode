package Day20;

import util.Handler;

import java.lang.reflect.Array;
import java.util.*;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class Day20 {

    public static ArrayList<Tile> allTiles;

    public static class Tile implements Comparable {

        @Override
        public int compareTo(Object o) {

            Tile other = (Tile) o;

            if(getNumber() < other.getNumber())
                return -1;
            else if(getNumber() > other.getNumber())
                return 1;
            else
                return 0;
        }

        public static class Side {

            int val;
            Side(int val) { this.val = val; }

            @Override
            public String toString() {

                String str = "";
                switch(getVal()) {

                    case 0:
                        str = "NORTH";
                        break;
                    case 1:
                        str = "SOUTH";
                        break;
                    case 2:
                        str = "WEST";
                        break;
                    case 3:
                        str = "EAST";
                        break;
                }

                return str;
            }

            public int rotate() {

                int v = getVal();

                switch(v) {
                    case 0:
                        v = 3;
                        break;
                    case 1:
                        v = 2;
                        break;
                    case 2:
                        v = 0;
                        break;
                    case 3:
                        v = 1;
                        break;
                }

                return v;
            }

            public int flip() {

                int v = getVal();

                switch(v) {
                    case 0:
                        v = 1;
                        break;
                    case 1:
                        v = 0;
                        break;
                    case 2:
                        v = 2;
                        break;
                    case 3:
                        v = 3;
                        break;
                }

                return v;
            }

            public boolean isOpposite(Side other) {

                if(val == 0 && other.getVal() == 1)
                    return true;
                else if(val == 1 && other.getVal() == 0)
                    return true;
                else if(val == 2 && other.getVal() == 3)
                    return true;
                else if(val == 3 && other.getVal() == 2)
                    return true;
                else
                    return false;
            }

            public void setVal(int val) { this.val = val; }
            public int getVal() { return val; }
        }

        char[][] grid;
        int number = 0;

        public Tile[] sideTile = new Tile[4];

        public Tile(int number, char[][] grid) {

            this.number = number;
            this.grid = grid;
        }

        public void print() {

            System.out.println("Tile " + number + ":");

            int rowNum = 0;


            for(char[] row : grid) {

                System.out.print(rowNum + "| ");

                for(char cell : row) {
                    System.out.print(cell + "");
                }
                rowNum++;
                System.out.print("\n");
            }
        }

        public void rotateGrid() { // Clockwise

            ArrayList<ArrayList<Character>> newGrid = new ArrayList<>();

            for(int i = 0; i < grid.length; i++) {
                ArrayList<Character> newRow = new ArrayList<>();
                for(int j = grid[0].length - 1; j >= 0; j--) {

                    newRow.add(grid[j][i]);
                }
                newGrid.add(newRow);
            }

            for(int y = 0; y < newGrid.size(); y++) {
                ArrayList<Character> row = newGrid.get(y);

                for(int x = 0; x < newGrid.size(); x++) {

                    grid[y][x] = row.get(x);
                }
            }
        }

        public void flipGrid() { // Flip On x-axis

            char[][] newGrid = new char[grid.length][grid.length];

            for(int i = 0; i < grid.length; i++) {

                newGrid[i] = grid[grid.length - i - 1];
            }

            grid = newGrid;
        }

        public int getNumber() { return number; }

        public char[][] getGrid() { return grid; }

        public String getEdge(Side side, boolean reverse) {

            String edge = "";

            if(side.getVal() > 1) {

                for(char[] row : grid) {

                    if(reverse)
                        edge = row[side.getVal() % 2 * (grid.length - 1)] + edge;
                    else
                        edge = edge + row[side.getVal() % 2 * (grid.length - 1)];
                }
            } else {

                for (char c : grid[side.getVal() * (grid.length - 1)]) {

                    if (reverse)
                        edge = c + edge;
                    else
                        edge = edge + c;
                }
            }

            return edge;
        }

        public Tile getNorth() { return sideTile[0]; }
        public Tile getSouth() { return sideTile[1]; }
        public Tile getWest() { return sideTile[2]; }
        public Tile getEast() { return sideTile[3]; }

        public void rotate(int turns) {

            for(int i = 0; i < turns; i++) {

                rotateGrid();
                Tile temp = sideTile[0];
                sideTile[0] = sideTile[2];
                sideTile[2] = sideTile[1];
                sideTile[1] = sideTile[3];
                sideTile[3] = temp;
            }
        }

        public void flip() {

            flipGrid();
            Tile temp = sideTile[0];
            sideTile[0] = sideTile[1];
            sideTile[1] = temp;
        }

        @Override
        public String toString() { return getNumber() + ""; }
    }

    public static void main(String[] args) {

        allTiles = new ArrayList<>();

        String in = Handler.fileAsString(20, "input.txt");
        in = in.replace("\n", "");
        String[] tileSplit = in.split("Tile ");

        for(String tile : tileSplit) {

            if(tile == "")
                continue;

            String[] split = tile.split(":");
            int num = Integer.parseInt(split[0]);
            char[][] newGrid = new char[10][10];

            for(int i = 0; i < newGrid.length * newGrid[0].length; i++)
                newGrid[i / newGrid.length][i % newGrid.length] = split[1].charAt(i);

            new Tile(num, newGrid);
            allTiles.add(new Tile(num, newGrid));
        }

        Map<Tile, ArrayList<ArrayList<Object>>> connections = new HashMap<>();

        ArrayList<Tile> corners = new ArrayList<>();

        for(Tile a : allTiles) {

            for(int i = 0; i < 4; i++) {
                Tile.Side aSide = new Tile.Side(i);
                for(boolean aReversed = false;; aReversed = !aReversed) {

                    String aEdge = a.getEdge(aSide, aReversed);

                    for(Tile b : allTiles) {

                        if(a.getNumber() == b.getNumber())
                            continue;

                        for(int j = 0; j < 4; j++) {
                            Tile.Side bSide = new Tile.Side(j);

                            if(aSide == bSide)
                                continue;

                            String bEdge = b.getEdge(bSide, false);

                            if(aEdge.equals(bEdge)) {

                                if(connections.containsKey(a))
                                    connections.get(a).add(new ArrayList<>(Arrays.asList(b, aSide, bSide)));
                                else
                                    connections.put(a, new ArrayList<>(Arrays.asList(new ArrayList<>(Arrays.asList(b, aSide, bSide)))));

                                break;
                            }
                        }
                    }

                    if(aReversed)
                        break;
                }
            }
        }

        for(Tile a : connections.keySet()) {

            ArrayList<ArrayList<Object>> valueList = connections.get(a);

            if(valueList.size() == 2)
                corners.add(a);

            for(ArrayList<Object> value : valueList) {

                Tile b = (Tile) value.get(0);
                Tile.Side aSide = (Tile.Side) value.get(1);
                Tile.Side bSide = (Tile.Side) value.get(2);

                a.sideTile[aSide.getVal()] = b;
                b.sideTile[bSide.getVal()] = a;
            }
        }

        int size = (int) Math.sqrt(connections.size());
        Tile[][] map = new Tile[size][size];
        map[0][0] = corners.get(0);

        while(map[0][0].getEast() == null || map[0][0].getSouth() == null)
            map[0][0].rotate(3);

        for(int y = 0; y < map.length; y++) {

            if(y > 0) {
                map[y][0] = map[y - 1][0].getSouth();

                int rotations = 0;
                while(map[y][0].getWest() != null || map[y][0].getNorth() != map[y - 1][0]) {
                    rotations++;
                    map[y][0].rotate(1);
                    if(rotations == 4) {
                        rotations = 0;
                        map[y][0].flip();
                    }
                }
            }

            for(int x = 1; x < map[0].length; x++) {

                map[y][x] = map[y][x - 1].getEast();

                int rotations = 0;

                if(y > 0) {

                    while(map[y][x].getNorth() != map[y - 1][x] || map[y][x].getWest() != map[y][x - 1]) {
                        rotations++;
                        map[y][x].rotate(1);
                        if(rotations == 4) {
                            rotations = 0;
                            map[y][x].flip();
                        }
                    }
                } else {

                    while(map[y][x].getNorth() != null || map[y][x].getWest() != map[y][x - 1]) {
                        rotations++;
                        map[y][x].rotate(1);
                        if(rotations == 4) {
                            rotations = 0;
                            map[y][x].flip();
                        }
                    }
                }
            }
        }

        int tileSize = map[0][0].getGrid().length;
        int largeSize = size * (tileSize - 2);
        char[][] largeGrid = new char[largeSize][largeSize];
        int gridX = 0;
        int gridY = 0;

        for(Tile[] row : map) {
            for(int y = 1; y < tileSize - 1; y++) {
                for(Tile t : row) {
                    for(int x = 1; x < tileSize - 1; x++) {
                        largeGrid[gridY][gridX] = t.getGrid()[y][x];
                        gridX++;
                    }
                }
                gridX = 0;
                gridY++;
            }
        }

        Tile ocean = new Tile(0, largeGrid);
        ocean.flip();
        ocean.rotate(3);
        ocean.print();

        List<Integer> startsFound = new ArrayList<>();
        List<Integer> startsWrong = new ArrayList<>();
        int rotations = 0;

        while(startsFound.size() == 0) {

            for(int i = 1; i < ocean.getGrid().length - 1; i++) {

                char[] row = ocean.getGrid()[i];

                String line = new String(row);

                Matcher matcher = Pattern.compile("#....##....##....###").matcher(line);

                if(matcher.find()) {

                    int groupNum = 0;
                    int start = matcher.start(groupNum);

                    System.out.printf("\n%s| %sI%s\nStarting: %s, Wrong Starts: %s ", i, line.substring(0, start), line.substring(start), start, startsWrong);

                    while(startsWrong.contains(start) && groupNum < matcher.groupCount() && matcher.find(groupNum)) {
                        start = matcher.start(groupNum);
                    }

                    if(startsWrong.contains(start))
                        continue;

                    char[] last = ocean.getGrid()[i - 1];
                    char[] next = ocean.getGrid()[i + 1];

                    String nextStr = new String(next);

                    if(last[start + 18] != '#') {

                        System.out.print("No Top Part");
                        if(!startsWrong.contains(start))
                            startsWrong.add(start);
                        i--;
                        continue;
                    }

                    matcher = Pattern.compile("#..#..#..#..#..#").matcher(nextStr.substring(start));

                    if(!matcher.find() || matcher.start() == 0) {

                        System.out.print("No Bottom Part");
                        if(!startsWrong.contains(start))
                            startsWrong.add(start);
                        i--;
                        continue;
                    }

                    startsFound.add(start);
                    ocean.grid[i][start] = 'O';
                    ocean.grid[i][start + 5] = 'O';
                    ocean.grid[i][start + 6] = 'O';
                    ocean.grid[i][start + 11] = 'O';
                    ocean.grid[i][start + 12] = 'O';
                    ocean.grid[i][start + 17] = 'O';
                    ocean.grid[i][start + 18] = 'O';
                    ocean.grid[i][start + 19] = 'O';
                    ocean.grid[i - 1][start + 18] = 'O';
                    ocean.grid[i + 1][start + 1] = 'O';
                    ocean.grid[i + 1][start + 4] = 'O';
                    ocean.grid[i + 1][start + 7] = 'O';
                    ocean.grid[i + 1][start + 10] = 'O';
                    ocean.grid[i + 1][start + 13] = 'O';
                    ocean.grid[i + 1][start + 16] = 'O';

                    i--;
                }

                startsWrong = new ArrayList<>();
            }

            if(startsFound.size() == 0) {

                startsFound = new ArrayList<>();
                startsWrong = new ArrayList<>();
                ocean.rotate(1);
                rotations++;

                if (rotations == 4) {
                    rotations = 0;
                    ocean.flip();
                }
            }

            System.out.println();
        }

        ocean.print();

        int tagCount = 0;

        for(char[] row : ocean.getGrid()) {
            for(char c : row) {

                if(c == '#')
                    tagCount++;
            }
        }

        System.out.println();
        System.out.println(startsFound.size());
        System.out.println(tagCount);
    }
}