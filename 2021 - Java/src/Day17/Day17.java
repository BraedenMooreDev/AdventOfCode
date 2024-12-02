package Day17;

import util.Handler;

import java.util.ArrayList;

public class Day17 {

    public static void main(String[] args) throws Exception {

        long minXTarget = 277;
        long maxXTarget = 318;
        long minYTarget = -92;
        long maxYTarget = -53;

        long realHighestY = 0;

        long xPos = 0;
        long yPos = 0;
        long xVel = 0;
        long yVel = 0;

        long largestY = 0;

        long count = 0;

        for(int y = -1000; y < 1000; y++) {
            for(int x = -400; x < 400; x++) {

                xPos = 0;
                yPos = 0;
                xVel = x;
                yVel = y;

//                System.out.println(x + ", " + y);

                for(int step = 0; step < Long.MAX_VALUE; step++) {

                    xPos += xVel;

                    if(xVel > 0)
                        xVel--;
                    else if(xVel < 0)
                        xVel++;

                    yPos += yVel;

                    if(yPos > largestY)
                        largestY = yPos;

                    yVel--;

//                    System.out.println("POS: " + xPos + ", " + yPos);

                    if(xPos <= maxXTarget && yPos >= minYTarget) {
                        if(xPos >= minXTarget && yPos <= maxYTarget) {

                            count++;

                            if(largestY > realHighestY)
                                realHighestY = largestY;
                            break;
                        }
                    } else
                        break;
                }
            }
        }

        System.out.println("Largest: " + realHighestY);
        System.out.println("Count: " + count);
    }
}
