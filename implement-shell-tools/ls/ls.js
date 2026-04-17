const fs = require("fs");
const path = require("path");

// reading command line arguments
const args = process.argv.slice(2);
const flags = { one: false, all: false };
const dirs = [];

args.forEach(arg => {
  if (arg.startsWith("-")) {
    arg.slice(1).split("").forEach(ch => {
      if (ch === "1") flags.one = true;
      if (ch === "a") flags.all = true;
    });
  } else {
    dirs.push(arg);
  }
});

// default to current directory if no dirs provided
if (dirs.length === 0) {
  dirs.push(".");
}

// read directory and filter files
function listDir(dir) {
  let files = fs.readdirSync(dir);

  // hide hidden files unless -a specified
  if (!flags.all) {
    files = files.filter(f => !f.startsWith("."));
  }

  return files;
}

// output formatting
function printFiles(files, dirLabel = "") {
  if (flags.one) {
    // one file per line
    files.forEach(f => console.log(f));
  } else {
    // default: space separated
    console.log(files.join(" "));
  }
}

// main logic
dirs.forEach((dir, index) => {
  const files = listDir(dir);

  // multiple dirs show dir label
  if (dirs.length > 1) {
    console.log(`${dir}:`);
  }

  printFiles(files);
// space between multiple dirs
  if (index < dirs.length - 1) {
    console.log(""); 
  }
});