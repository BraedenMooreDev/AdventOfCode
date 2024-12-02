use std::fs::File;
use std::io::{BufReader, BufRead};
use std::cmp;

#[allow(unused)]

pub fn solve1() -> i32 {

    let input = File::open("input/day2.txt");
    let read = BufReader::new(input.unwrap());

    let mut paper = 0;

    for buf_line in read.lines() {

        let dim: Vec<i32> = buf_line.unwrap().split('x').map(|s| -> i32 {
            s.trim().parse::<i32>().unwrap()
        }).collect();

        let (l,w,h) = (dim[0], dim[1], dim[2]);

        let smallest_side = cmp::min(l*w, cmp::min(w*h, h*l));
        let area = (2*l*w) + (2*w*h) + (2*h*l);

        println!("{}x{}x{} = {} - {}", l, w, h, area, smallest_side);

        paper += area + smallest_side;
    }

    paper
}

pub fn solve2() -> i32 {

    let input = File::open("input/day2.txt");
    let read = BufReader::new(input.unwrap());

    let mut ribbon = 0;

    for buf_line in read.lines() {

        let mut dim: Vec<i32> = buf_line.unwrap().split('x').map(|s| -> i32 {
            s.trim().parse::<i32>().unwrap()
        }).collect();

        dim.sort();

        let (a,b,c) = (dim[0], dim[1], dim[2]);

        let ribbon_wrap = 2*a + 2*b;
        let ribbon_bow = a*b*c;

        ribbon += ribbon_wrap + ribbon_bow;
    }

    ribbon
}