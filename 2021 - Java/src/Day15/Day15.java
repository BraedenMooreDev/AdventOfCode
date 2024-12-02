package Day15;

import util.Handler;

import java.lang.reflect.Array;
import java.util.*;

public class Day15 {

    public static class Node {

        boolean visited;
        private int x;
        private int y;
        private long value;
        long dist;
        List<Node> neighbors;

        public Node(int x, int y, long value) {

            this.x = x;
            this.y = y;
            this.value = value;
            visited = false;
            dist = Long.MAX_VALUE;
            neighbors = new ArrayList<>();
        }

        public long getValue() { return value; }
    }

    public static Node[][] grid;

    public static void main(String[] args) throws Exception {

        ArrayList<String> in = Handler.fileAsStringArr(Integer.parseInt(Day15.class.getName().substring(3, Day15.class.getName().indexOf('.'))), "input.txt");
        grid = new Node[in.size() * 5][in.get(0).length() * 5];

        for(int largeY = 0; largeY < 5; largeY++) {
            for(int largeX = 0; largeX < 5; largeX++) {
                for(int smallY = 0; smallY < in.size(); smallY++) {
                    String line = in.get(smallY);
                    for (int smallX = 0; smallX < line.length(); smallX++) {

                        int x = smallX + largeX * in.get(0).length();
                        int y = smallY + largeY * in.size();

                        grid[y][x] = new Node(x, y, (Integer.parseInt(line.charAt(smallX) + "") + largeX + largeY - 1) % 9 + 1);

                        if (y > 0) {
                            grid[y][x].neighbors.add(grid[y - 1][x]);
                            grid[y - 1][x].neighbors.add(grid[y][x]);
                        }

                        if (x > 0) {
                            grid[y][x].neighbors.add(grid[y][x - 1]);
                            grid[y][x - 1].neighbors.add(grid[y][x]);
                        }
                    }
                }
            }
        }

        grid[0][0].dist = 0;

        ArrayList<Node> unvisited = new ArrayList<>();
        Node curr = grid[0][0];
        unvisited.add(curr);

        while(true) {

            for(Node neighbor : curr.neighbors) {

                if (!neighbor.visited) {
                    if(neighbor.dist > curr.dist + neighbor.getValue()) {

                        neighbor.dist = curr.dist + neighbor.getValue();

                        if (!unvisited.contains(neighbor))
                            unvisited.add(neighbor);
                    }
                }
            }

            curr.visited = true;
            unvisited.remove(curr);

            if(unvisited.size() == 0)
                break;

            Collections.sort(unvisited, Comparator.comparingInt(a -> (int) a.dist));

            curr = unvisited.get(0);
        }

//        for(int y = 0; y < grid.length; y++) {
//            for(int x = 0; x < grid[0].length; x++) {
//
//                System.out.print(String.format("%01d ", grid[y][x].getValue()));
//            }
//            System.out.print("\n");
//        }

        System.out.println(grid[grid.length - 1][grid[0].length - 1].dist);
    }
}
