package Day13;

import util.Handler;

import java.util.ArrayList;
import java.util.List;

public class Day13 {

    public static ArrayList<Integer[]> dots;
    public static ArrayList<String> folds;
    public static boolean[][] paper;

    public static void main(String[] args) throws Exception {

        String in = Handler.fileAsString(Integer.parseInt(Day13.class.getName().substring(3, Day13.class.getName().indexOf('.'))), "input.txt");
        dots = new ArrayList<>();
        folds = new ArrayList<>();

        String[] dotsIn = in.split("\n\n")[0].split("\n");
        String[] foldsIn = in.split("\n\n")[1].split("\n");

        int sizeX = -1;
        int sizeY = -1;

        for(String dot : dotsIn) {

            String[] splitDot = dot.split(",");
            int x = Integer.parseInt(splitDot[0]);
            int y = Integer.parseInt(splitDot[1]);

            dots.add(new Integer[] {x, y});
        }

        for(String fold : foldsIn) {

            fold = fold.replace("fold along ", "");

            if(sizeX == -1 && fold.startsWith("x"))
                sizeX = Integer.parseInt(fold.split("=")[1]) * 2 + 1;

            if(sizeY == -1 && fold.startsWith("y"))
                sizeY = Integer.parseInt(fold.split("=")[1]) * 2 + 1;

            folds.add(fold);
        }

        paper = new boolean[sizeY][sizeX];

        for(Integer[] dot : dots) {

            paper[dot[1]][dot[0]] = true;
        }

        for(String fold : folds) {

            int val = Integer.parseInt(fold.split("=")[1]);
            int newSize = val;

            boolean[][] newPaper = null;

            if(fold.startsWith("y")) {

                for(int i = 0; i < paper[0].length; i++) {

                    if(paper[val][i]) {
                        System.out.println("ERROR: " + paper[0].length + ", " + paper.length + " @ " + fold);
                        break;
                    }
                }

                newPaper = new boolean[newSize][paper[0].length];

                for(int y = 0; y < newPaper.length; y++) {
                    for(int x = 0; x < newPaper[0].length; x++) {

                        newPaper[y][x] = paper[y][x] || paper[paper.length - 1 - y][x];
                    }
                }

            } else if(fold.startsWith("x")) {

                for(int i = 0; i < paper.length; i++) {

                    if(paper[i][val]) {
                        System.out.println("ERROR: " + paper[0].length + ", " + paper.length + " @ " + fold);
                        break;
                    }
                }

                newPaper = new boolean[paper.length][newSize];
                for(int y = 0; y < newPaper.length; y++) {
                    for(int x = 0; x < newPaper[0].length; x++) {

                        newPaper[y][x] = paper[y][x] || paper[y][paper[0].length - 1 - x];
                    }
                }
            }

            paper = newPaper;
        }

        System.out.println();
        System.out.println();

        //░

        for(int y = 0; y < paper.length; y++) {
            for(int x = 0; x < paper[0].length; x++) {
                System.out.print(paper[y][x] ? "█ " : "  ");
            }
            System.out.print("\n");
        }
    }
}
