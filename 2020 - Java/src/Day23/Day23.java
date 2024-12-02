package Day23;

import util.Handler;

import java.util.ArrayList;

public class Day23 {

    public static class Node {
        Integer value = null;
        Node next = null;

        public Node ( Integer value ) {
            this.value = value;
        }

        public Integer getValue ( ) {
            return value;
        }

        public void setValue ( Integer value ) {
            this.value = value;
        }

        public Node getNext ( ) {
            return next;
        }

        public void setNext ( Node next ) {
            this.next = next;
        }
    }

    public static ArrayList<Node> cups;
    public static ArrayList<Integer> values;

    public static void main(String[] args) {

        String str = Handler.fileAsString(23, "input.txt");
        cups = new ArrayList<>();
        values = new ArrayList<>();

        for(int i = 0; i < 1_000_000; i++) {
            if(i < str.length() - 1)
                cups.add(new Node(Integer.parseInt(str.charAt(i) + "")));
            else
                cups.add(new Node(i + 1));
        }

        Node curr = cups.get(0);
        Node tempCurr = curr;

        for(int i = 1; i < cups.size(); i++) {
            Node next = cups.get(i);
            tempCurr.setNext(next);
            tempCurr = next;

            if(i == cups.size() - 1)
                tempCurr.setNext(cups.get(0));
        }

        //Sort first 9 elements

        boolean swapping = true;

        while(swapping) {

            swapping = false;

            for(int i = 1; i < 9; i++) {

                if(cups.get(i - 1).getValue() > cups.get(i).getValue()) {
                    Node temp = cups.get(i - 1);
                    cups.set(i - 1, cups.get(i));
                    cups.set(i, temp);
                    swapping = true;
                }
            }
        }

//        System.out.print("[");
        for(Node n : cups) {
            values.add(n.getValue());
//            System.out.print(n.getValue() + ", ");
        }
//        System.out.print("]\n");
//
//        System.out.println(values);
//        printCups();

        int[] held = new int[3];

        for(int iteration = 0; iteration < 10_000_000; iteration++) {

            if(iteration % 10000 == 0)
                System.out.println(iteration + " iterations");

            Node dest = null;

//            System.out.print("Before: ");
//            printCups();

            held[0] = curr.getNext().getValue();
            held[1] = curr.getNext().getNext().getValue();
            held[2] = curr.getNext().getNext().getNext().getValue();

//            System.out.println("Held: " + held[0] + ", " + held[1] + ", " + held[2]);

            for(int i = 1; i < cups.size(); i++) {

                int a = Math.floorMod(curr.getValue() - i - 1, cups.size()) + 1;

                if(a == held[0] || a == held[1] || a == held[2])
                    continue;

                dest = cups.get(a - 1);

                if(dest != null)
                    break;
            }

            Node group = curr.getNext();

            curr.setNext(curr.getNext().getNext().getNext().getNext());
            group.getNext().getNext().setNext(dest.getNext());
            dest.setNext(group);

//            System.out.print("Curr: " + curr.getValue() + "  | Dest: " + dest.getValue() + "\nFinal: ");
//            printCups();
            curr = curr.getNext();

        }

        Node root = cups.get(0);

        System.out.println(root.getValue());
        System.out.println(root.getNext().getValue());
        System.out.println(root.getNext().getNext().getValue());
        System.out.println("Ans: " + (long)root.getNext().getValue() * (long)root.getNext().getNext().getValue());
    }

    private static void printCups() {

        Node curr = cups.get(0);

        for (int i = 0; i < cups.size(); i++) {

            System.out.print(curr.getValue() + " ");
            curr = curr.getNext();
        }

        System.out.print("\n");
    }
}