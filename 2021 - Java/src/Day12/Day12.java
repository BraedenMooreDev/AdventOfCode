package Day12;

import util.Handler;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Day12 {

    public static Node start;
    public static Node end;
    public static ArrayList<String> allNames;
    public static ArrayList<Node> allNodes;

    public static class Node {

        boolean big;
        String name;
        ArrayList<String> connectionNames;
        ArrayList<Node> connections;

        public Node(String name) {

            connections = new ArrayList<>();
            connectionNames = new ArrayList<>();
            this.name = name;

            if(Character.isUpperCase(name.charAt(0)))
                big = true;

            allNodes.add(this);
            allNames.add(name);

            if(name.equals("start"))
                start = this;
            else if(name.equals("end"))
                end = this;
        }

        public String getName() {

            return name;
        }

        public void addConnection(Node other) {

            connections.add(other);
            connectionNames.add(other.getName());
        }

        public Node getConnection(int index) {

            return connections.get(index);
        }

        public Node getConnection(String name) {

            Node foundN = null;

            for(Node n : connections)
                if(n.getName().equals(name))
                    foundN = n;

            return foundN;
        }

        public ArrayList<Node> getAllConnections() {

            return connections;
        }

        public ArrayList<String> getAllConnectionNames() {

            return connectionNames;
        }

        public boolean isBig() { return big; }

        @Override
        public String toString() {

            return "<" + getName() + ">";
        }
    }

    public static void main(String[] args) throws Exception {

        ArrayList<String> in = Handler.fileAsStringArr(Integer.parseInt(Day12.class.getName().substring(3, Day12.class.getName().indexOf('.'))), "input.txt");
        allNodes = new ArrayList<>();
        allNames = new ArrayList<>();

        for (int i = 0; i < in.size(); i++) {
            String[] line = in.get(i).split("-");

            Node first;
            Node second;

            if(!allNames.contains(line[0])) {

                first = new Node(line[0]);
            } else {

                first = allNodes.get(allNames.indexOf(line[0]));
            }

            if(!allNames.contains(line[1])) {

                second = new Node(line[1]);
            } else {

                second = allNodes.get(allNames.indexOf(line[1]));
            }

            if(first != null && second != null) {
                first.addConnection(second);
                second.addConnection(first);
            }
        }

        paths = new ArrayList<>();
        travel(start, new ArrayList<>(), false);

        System.out.println(paths.size());
    }

    public static List<List<Node>> paths;

    public static void travel(Node curr, ArrayList<Node> visited, boolean doubleHit) {

        visited.add(curr);

        if(visited.contains(end)) {
            paths.add(visited);
            return;
        }

        for(Node node : curr.getAllConnections()) {

            if(node.equals(start))
                continue;

            if(node.isBig() || !visited.contains(node)) {

                travel(node, new ArrayList<>(visited), doubleHit);
            } else if(!node.isBig() && !doubleHit && visited.contains(node)) {

                travel(node, new ArrayList<>(visited), true);
            }
        }
    }
}
