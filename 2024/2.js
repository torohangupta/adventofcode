// requires ######################
import fs from "fs";

const input = fs.readFileSync(`./adventofcode/input/2.txt`, `utf8`);

const debug = true;
const debugfull = true;

// start
console.clear();
(async () => {
    const starttime = Date.now();

    // list processing
    const processedList = input.split(`\n`).map((pi) => pi.split(` `).map((pis) => Number(pis)));

    // console.log(`Part 1: ${pt1(processedList)}`);
    console.log(`Part 2: ${pt2(processedList)}`);

    console.log(`✔ Finished in ${Date.now() - starttime} ms`);
})();

function pt1(processedList) {
    let result_pt1 = 0;
    for (let i = 0; i < processedList.length; i++) {
        let good = false;
        if (debug) console.log(`\n${``.padStart(50, `#`)}\n${``.padStart(50, `#`)}`);

        // set active list
        const activeList = processedList[i];
        if (debug) console.log(activeList);


        // CHECK ASCENDING ##########################################
        let acheck = null;
        activeList.reduce((a, c) => {
            if (acheck === false) return;
            if (!(c > a)) acheck = false;
            else acheck = true;
            if (debug && debugfull) console.log(a, c, c > a);
            return c;
        });
        if (debug) console.log(`\nAll ascending?`, acheck);
        // ##########################################################



        // CHECK DESCENDING #########################################
        let dcheck = null;
        activeList.reduce((a, c) => {
            if (dcheck === false) return;
            if (!(c < a)) dcheck = false;
            else dcheck = true;
            if (debug && debugfull) console.log(a, c, c < a);
            return c;
        });
        if (debug) console.log(`\nAll descending?`, dcheck)
        // ##########################################################



        // CHECK DELTA ##############################################
        let deltaGood = null;
        activeList.reduce((a, c) => {
            if (deltaGood == false) return;
            const delta = a - c;

            // delta of greater than 0 & less than 4 (0 > d > 4)
            if (Math.abs(delta) >= 1 && Math.abs(delta) <= 3) deltaGood = true;
            else deltaGood = false;
            if (debug && debugfull) console.log(a, c, deltaGood);
            return c
        });
        if (debug) console.log(`\nDelta good?`, deltaGood);
        // ##########################################################


        if ((acheck || dcheck) && deltaGood) (good = true, result_pt1++);
        if (debug) console.log(`\nAll Good?`, good);
    }

    return result_pt1;
}

function pt2(processedList) {
    let result_pt2 = 0;
    for (let i = 0; i < processedList.length; i++) {
        let good = false;
        if (debug) console.log(`\n${``.padStart(50, `#`)}\n${``.padStart(50, `#`)}`);

        // set active list
        const activeList = processedList[i];
        if (debug) console.log(`\n${``.padEnd(30, `-`)}\n`, ...activeList, `\n`);


        // let nasc = [];
        // activeList.reduce((a, c) => {
        //     const delta = a - c;
        //     const asc = c < a;
        //     const dec = c > a;

        //     const deltaCheck = !(Math.abs(delta) >= 1 && Math.abs(delta) <= 3);
        //     // CHECK ASCENDING
        //     if (asc && deltaCheck || dec && deltaCheck) {
        //         nasc.push(true)
        //     } else nasc.push(false);
        //     if (debug && debugfull) console.log(a, c, `Δ`, Math.abs(delta), deltaCheck, `asc?`, asc, `dec?`, dec);
        //     return c;
        // });
        // const nascCt = nasc.filter(c => c == true).length;
        // console.log(nascCt, nasc)



        // CHECK ASCENDING ##########################################
        let aCheckArr = [];
        activeList.reduce((a, c) => {
            if (c < a) aCheckArr.push(true);
            if (debug && debugfull) console.log(a, c, c < a);
            return c;
        });
        const ascErrCt = aCheckArr.filter(c => c == true).length;
        if (debug) console.log(`\nAscending error count: `, ascErrCt, `\n${``.padEnd(30, `-`)}\n`);
        const ascending = 1 - ascErrCt / activeList.length > 0.3
        console.log(`\nAscending? `,ascending);
        // ##########################################################



        // CHECK DESCENDING #########################################
        let dCheckArr = [];
        activeList.reduce((a, c) => {
            if (c > a) dCheckArr.push(true);
            if (debug && debugfull) console.log(a, c, c > a);
            return c;
        });
        const decErrCt = dCheckArr.filter(c => c == true).length;
        if (debug) console.log(`\nDescending error count: `, decErrCt, `\n${``.padEnd(30, `-`)}\n`);
        // ##########################################################



        // CHECK DELTA ##############################################
        let deltaCheckArr = [];
        activeList.reduce((a, c) => {
            const delta = a - c;

            // delta of greater than 0 & less than 4 (0 > d > 4)
            const deltaCheck = !(Math.abs(delta) >= 1 && Math.abs(delta) <= 3);
            if (deltaCheck) deltaCheckArr.push(true);
            else deltaCheckArr.push(false);
            if (debug && debugfull) console.log(a, c, `Δ`, Math.abs(delta), deltaCheck);
            return c;
        });
        const deltaErrCt = deltaCheckArr.filter(c => c == true).length;
        if (debug) console.log(`\nDelta error count: `, deltaErrCt, `\n${``.padEnd(30, `-`)}\n`);
        // ##########################################################


        console.log(`AC: `, ascErrCt + deltaErrCt);
        console.log(`DC: `, decErrCt + deltaErrCt);
        if (ascErrCt < 2 || decErrCt < 2) (good = true, result_pt2++);
        if (debug) console.log(`\nAll Good?`, good);
    }

    return result_pt2;
}