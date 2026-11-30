import "./util.ts";
import { p } from "./util.ts";

const isFresh = (ingredient: number, freshRanges: number[][]): boolean => {
    return !!freshRanges.find((range) => {
        const [from, to] = range;
        return ingredient.between(from, to);
    });
};
export const part1 = (lines: string[]): number => {
    console.log("Part 1: Number of available fresh ingredients");
    const mylines = lines.map((l) => l); // make a copy since we are going to shift it
    // p(lines)
    const freshIngredientRanges: number[][] = [];
    let line = "\o/";
    while (line != "") {
        line = mylines.shift() || "";
        // p(line)
        if (line) {
            const from_to = line.split("-").map((s) => Number(s));
            freshIngredientRanges.push(from_to);
        }
    }
    p("freshranges", freshIngredientRanges);
    p("ingredients", mylines);
    //rest of mylines contain the ingredients
    return mylines.map((line) => isFresh(Number(line), freshIngredientRanges))
        .count(
            true,
        );
};
const totalSizeOfRangesTryEveryThing = (freshRanges: number[][]): number => {
    // Too slow:
    let tot = 0;
    for (let i = 1e6; i <= 1e7; i++) {
        tot += Number(isFresh(i, freshRanges));
    }
    return tot;
};
const totalSizeOfRangesSet = (freshRanges: number[][]): number => {
    // Works with testinput but not with real input
    const t: Set<number> = new Set();
    return freshRanges.reduce((total: Set<number>, range: number[]) => {
        const [from, to] = range;
        for (let i = from; i <= to; i++) total.add(i);
        p(total);
        return total;
    }, t).size;
};
const totalSizeOfRangesSubtract = (freshRanges: number[][]): number => {
    //Does not handle duplicates
    return freshRanges.reduce((total: number, range: number[]) => {
        const [from, to] = range;
        total += to - from;
        p(total);
        return total;
    }, 0);
};
const totalSizeOfRanges = (freshRanges: number[][]): number => {
    // return totalSizeOfRangesSet(freshRanges)
    return totalSizeOfRangesSubtract(freshRanges);
};
const compactRanges = (freshRanges: number[][]) => {
    p("compacting", freshRanges);
    freshRanges.sort((a, b) => a[0] - b[0]);
};
export const part2 = (lines: string[]): number => {
    console.log("Part 2: Maximum number of fresh ingredients");
    const freshIngredientRanges: number[][] = [];
    let line = "\o/"; //initialize with something
    while (line != "") {
        line = lines.shift() || "";
        // p(line)
        if (line) {
            const from_to = line.split("-").map((s) => Number(s));
            freshIngredientRanges.push(from_to);
            compactRanges(freshIngredientRanges);
        }
    }
    p("freshranges", freshIngredientRanges);
    // Get total size of ranges
    return totalSizeOfRanges(freshIngredientRanges);
};

function* d05(input: string): Generator<number> {
    console.log("Day 5: Cafetaria");
    const lines = input.trim().split("\n");
    yield part1(lines);
    yield part2(lines);
}

export default d05;
