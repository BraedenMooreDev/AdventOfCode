package Day18;

import Day16.Day16;
import util.Handler;

import java.util.ArrayList;

public class Day18 {

    public static class Node {

        private int value;
        private Node parent;
        private Node left;
        private Node right;

        public Node leftReference;
        public Node rightReference;

        private int depth = 1;

        public Node() {

            this.value = -1;
        }

        public Node(int value) {

            this.value = value;
        }

        public void setLeft(Node left) {

            this.left = left;

            if(left == null)
                return;

            this.left.setParent(this);
            this.left.depth = this.depth + 1;
        }

        public void setRight(Node right) {

            this.right = right;

            if(right == null)
                return;

            this.right.setParent(this);
            this.right.depth = this.depth + 1;
        }

        public void setParent(Node parent) { this.parent = parent; }

        public Node getLeft() { return left; }
        public Node getRight() { return right; }
        public Node getParent() { return parent; }

        public String toString() {

            if(value == -1) {

                return "[" + getLeft() + "," + getRight() + "]";
            } else {

                return value + "";
            }
        }

        public boolean equals(Node other) {

            return this.toString().equals(other.toString());
        }
    }

    public static void main(String[] args) throws Exception {

        ArrayList<String> in = Handler.fileAsStringArr(Integer.parseInt(Day18.class.getName().substring(3, Day16.class.getName().indexOf('.'))), "input.txt");
        ArrayList<Node> lists = new ArrayList<>();

        for(int i = 0; i < in.size(); i++) {
            String line = in.get(i);
            Node curr = null;

            for(char c : line.toCharArray()) {

                if(c == ' ' || c == ',')
                    continue;

                if(c == '[') {

                    if(curr == null) {

                        curr = new Node();
                    } else if(curr.getLeft() == null) {

                        curr.setLeft(new Node());
                        curr = curr.getLeft();
                    } else {

                        curr.setRight(new Node());
                        curr = curr.getRight();
                    }
                } else if (c == ']') {

                    if(curr.getParent() != null)
                        curr = curr.getParent();
                } else {

                    if(curr.getLeft() == null) {

                        curr.setLeft(new Node(Integer.parseInt(c + "")));
                    } else {

                        curr.setRight(new Node(Integer.parseInt(c + "")));
                    }
                }
            }

            while(curr.getParent() != null) {
                curr = curr.getParent();
            }

            lists.add(curr);
        }

        Node sum = null;

        for(Node root : lists) {

            if(sum == null) {

                sum = root;
                continue;
            }

            Node temp = new Node();
            temp.setLeft(sum);
            temp.setRight(root);
            sum = temp;

            boolean hasExploded = true;
            boolean hasSplit = true;

            do {

                hasExploded = explode(sum);

                if(!hasExploded)
                    hasSplit = split(sum);

                System.out.println(sum);
            } while(hasExploded || hasSplit);
        }
    }

    public static boolean explode(Node node) {

        boolean hasExploded = false;

        if(node.getLeft() != null)
            hasExploded = hasExploded || explode(node.getLeft());

        if(node.getRight() != null)
            hasExploded = hasExploded || explode(node.getRight());

        if(node.getLeft() != null && node.getLeft().value != -1 && node.getRight() != null && node.getRight().value != -1) {
            if(node.depth >= 4) {

                System.out.println("Explode: " + node);
                Node prev = null;
                Node curr = node;
                Node leftNum = null;
                Node rightNum = null;

                while(leftNum == null) {

                    if(curr.getParent() != null) {
                        prev = curr;
                        curr = curr.getParent();
                    } else
                        break;

                    Node left = curr.getLeft();

                    if(left != null && !left.equals(curr) && !left.equals(prev)) {

                        curr = left;
                        if(curr.value != -1)
                            leftNum = curr;
                        else if(curr.getLeft() != null)
                            curr = curr.getLeft();
                    }
                }

                System.out.println("Left: " + leftNum);
                curr = node;

                while(rightNum == null) {

                    if(curr.getParent() != null) {
                        curr = curr.getParent();
                    } else
                        break;

                    System.out.println(curr);

                    if(curr.getRight() != null && curr.getRight() != node) {

                        curr = curr.getRight();
                        if(curr.value != -1)
                            rightNum = curr;
                        else if(curr.getRight() != null)
                            curr = curr.getRight();
                    }
                }

                System.out.println("Right: " + rightNum);

                if(leftNum != null) {
                    leftNum.value += node.getLeft().value;
                    node.setLeft(null);
                }

                if(rightNum != null) {
                    rightNum.value += node.getRight().value;
                    node.setRight(null);
                }

                node.value = 0;
                hasExploded = true;
            }

            return hasExploded;
        } else {

            return hasExploded;
        }
    }

    public static boolean split(Node node) {

        boolean hasSplit = false;

        if(node.getLeft() != null)
            hasSplit = hasSplit || split(node.getLeft());

        if(node.getRight() != null)
            hasSplit = hasSplit || split(node.getRight());

        if(node.value >= 10) {

            System.out.println("Split: " + node);

            node.setLeft(new Node((int) Math.floor(node.value / 2f)));
            node.setRight(new Node((int) Math.ceil(node.value / 2f)));
            node.value = -1;
            hasSplit = true;
        }

        return hasSplit;
    }
}
