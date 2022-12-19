package Day4;

import util.Handler;

import java.util.ArrayList;
import java.util.LinkedList;
import java.util.List;
import java.util.Queue;

public class Day4 {

    public static List<Board> allBoards;

    public static class Board {

        List<Integer> board;
        List<Integer> marks;

        public Board(List<Integer> board) {

            this.board = board;
            marks = new ArrayList<>();
        }

        @Override
        public String toString() { return board.toString(); }

        public void addMark(int value) { marks.add(value); }

        public boolean hasBingo() {

            boolean bingo = false;
            int size = (int) Math.sqrt(board.size());

            for(int y = 0; y < size; y++) {

                int correct = 0;

                for(int x = 0; x < size; x++) {

                    if(marks.contains(board.get(y * size + x)))
                        correct++;
                }

                if(correct == size)
                    bingo = true;
            }

            for(int x = 0; x < size; x++) {

                int correct = 0;

                for(int y = 0; y < size; y++) {

                    if(marks.contains(board.get(y * size + x)))
                        correct++;
                }

                if(correct == size)
                    bingo = true;
            }

            return bingo;
        }

        public int sumUnmarked() {

            int total = 0;

            for(int i = 0; i < board.size(); i++) {

                int val = board.get(i);

                if(!marks.contains(val))
                    total += val;
            }

            return total;
        }
    }

    public static void main(String[] args) throws Exception {

        String in = Handler.fileAsString(4, "input.txt");
        String[] inSplit = in.split("\n\n");
        Queue<Integer> balls = new LinkedList<>();
        allBoards = new ArrayList<>();

        for(String s : inSplit[0].split(","))
            balls.add(Integer.parseInt(s));

        for(int i = 1; i < inSplit.length; i++) {

            String boardString = inSplit[i];
            boardString = boardString.replace("\n", " ");
            boardString = boardString.replace("  ", " ");

            if(boardString.charAt(0) == ' ')
                boardString = boardString.substring(1);

            List<Integer> newBoard = new ArrayList<>();

            for(String num : boardString.split(" ")) {

                newBoard.add(Integer.parseInt(num));
            }

            allBoards.add(new Board(newBoard));
        }

        List<Board> winningBoards = new ArrayList<>();
        Board last = null;
        int lastBall = -1;
        int currBall = -1;

        while(!balls.isEmpty()) {

            currBall = balls.remove();

            for(Board board : allBoards) {

                if(!winningBoards.contains(board)) {
                    board.addMark(currBall);

                    if (board.hasBingo()) {

                        last = board;
                        lastBall = currBall;
                        winningBoards.add(board);
                    }
                }
            }
        }

        System.out.println(last);

        System.out.println(last.sumUnmarked() * lastBall);
    }
}
