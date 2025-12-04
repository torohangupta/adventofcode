// requires ######################
import fs from "fs";

const input = fs.readFileSync(`./adventofcode/input/1.txt`, `utf8`);

// start
console.clear();
(async () => {
    const starttime = Date.now();

    // list processing
    const vsplit = input.split(`\n`);

    let list1 = [];
    let list2 = [];
    vsplit.map((elem) => {
        const split = elem.split(`   `);
        list1.push(Number(split[0]))
        list2.push(Number(split[1]))
    });

    list1.sort();
    list2.sort();

    // part 1 processing
    let result_pt1 = 0;
    for (let i = 0; i < list1.length; i++) {
        result_pt1 += Math.abs(list1[i] - list2[i])
    };

    // output
    console.log(`Part 1: ${result_pt1}`);


    // part 2 processing
    let result_pt2 = 0;
    for (let i = 0; i < list1.length; i++) {
        const listsearch = list2.filter(l1v => l1v == list1[i]);
        result_pt2 += listsearch.length == 0 ? null : list1[i] * listsearch.length;
    };

    // output
    console.log(`Part 2: ${result_pt2}`);

    console.log(`✔ Finished in ${Date.now() - starttime} ms`);
})();