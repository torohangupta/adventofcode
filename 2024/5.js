// requires ######################
import fs from "fs";

const input = fs.readFileSync(`./adventofcode/input/5.txt`, `utf8`);

// start
(async () => {
    console.clear();
    const starttime = Date.now();

    // list processing
    const processedList = input.split(`\n\n`).map(i => i.split(`\n`));
    // const ordering = processedList[0].map(ov => ov.split(`|`));
    const ordering = processedList[0].sort((a, b) => b[1] - a[1]).sort((a, b) => b[0] - a[0]);
    const production = processedList[1];

    console.log(`Part 1: ${pt1(ordering, production)}`);
    console.log(`Part 2: ${pt2(ordering, production)}`);

    console.log(`✔ Finished in ${Date.now() - starttime} ms`);
})();

function pt1(ordering, production) {
    let result_pt1 = 0;

    for (let i = 0; i < production.length; i++) {
        const pageSet = production[i].split(`,`);

        let relArr = [];
        for (let j = 0; j < pageSet.length - 1; j++) {
            const currentPage = pageSet[j];
            const nextPage = pageSet[j + 1];

            for (let k = 0; k < ordering.length; k++) {
                if (ordering[k].includes(`${currentPage}|${nextPage}`)) relArr.push(ordering[k])
            }
        }
        if (relArr.length == pageSet.length - 1) {
            result_pt1 += Number(pageSet[((pageSet.length - 1) / 2)]);
        }
    }

    return result_pt1;
}

function pt2(ordering, production) {

    // DOES NOT WORK/NOT DONE
    let result_pt2 = 0;

    let incorrectArray = []

    for (let i = 0; i < production.length; i++) {
        const pageSet = production[i].split(`,`);

        let relArr = [];
        for (let j = 0; j < pageSet.length - 1; j++) {
            const currentPage = pageSet[j];
            const nextPage = pageSet[j + 1];

            for (let k = 0; k < ordering.length; k++) {
                if (ordering[k].includes(`${currentPage}|${nextPage}`)) relArr.push(ordering[k])
            }
        }
        if (relArr.length != pageSet.length - 1) {
            incorrectArray.push(pageSet)
        }
    }



    console.log(ordering)

    // for (let i = 0; i < incorrectArray.length; i++) {
    for (let i = 24; i < 25; i++) {
        // console.log(i)
        // const element = array[i]
        // console.log(incorrectArray[i])
        let freshArrray = JSON.parse(JSON.stringify(incorrectArray[i]))

        console.log(freshArrray)
        sorter(freshArrray, ordering)

        // while (freshArrray.length !== 0) {
        //     delete freshArrray[0]
        //     freshArrray = freshArrray.filter(av => typeof av !== String)
        //     // console.log(freshArrray)
        // }


    }

    return result_pt2;
};

function sorter(arr, ordering) {
    console.log(`----------------------`)
    console.log(arr.length)

    let newArray = [];
    for (let m = 1; m < arr.length - 1; m++) {
        const startPage = String(Number(arr[0]));
        const nextPage = String(Number(arr[m]));

        // console.log(`${startPage}|${nextPage}`)
        // console.log(ordering.includes(`${startPage}|${nextPage}`))
        if (ordering.includes(`${startPage}|${nextPage}`)) {
            newArray.push(startPage, nextPage)
            delete arr[arr.indexOf(startPage)];
            delete arr[arr.indexOf(nextPage)];

            arr = arr.filter(av => typeof av !== String)
            // continue
        } else {
            delete arr[arr.indexOf(startPage)];
            delete arr[arr.indexOf(nextPage)];
            arr = arr.filter(av => typeof av !== String)
            newArray = [nextPage, ...arr, startPage];
        }
    }

    let relArr = [];
    for (let j = 0; j < newArray.length - 1; j++) {
        const currentPage = newArray[j];
        const nextPage = newArray[j + 1];

        for (let k = 0; k < ordering.length; k++) {
            if (ordering[k].includes(`${currentPage}|${nextPage}`)) relArr.push(ordering[k])
        }
    }
    if (relArr.length == newArray.length - 1) {
        console.log(newArray)
        console.log(`array has been fixed`)

    } else {
        sorter(newArray, ordering)
    }


    console.log(newArray)
    console.log(`----------------------`)
}