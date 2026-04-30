const fs = require("fs");

// reading command line arguments
const args = process.argv.slice(2);
const flags = { l: false, w: false, c: false };
const files = [];

args.forEach(arg => {
  if (arg.startsWith("-")) {
    arg.slice(1).split("").forEach(ch => {
      if (flags.hasOwnProperty(ch)) flags[ch] = true;
    });
  } else {
    files.push(arg);
  }
});

// default to all if no flags provided
if (!flags.l && !flags.w && !flags.c) {
  flags.l = flags.w = flags.c = true;
}

// file statistics
function wcFile(file) {
  const buffer = fs.readFileSync(file);
  const text = buffer.toString("utf-8");

  return {
    lines: (text.match(/\n/g) || []).length,
    words: text.trim() ? text.trim().split(/\s+/).length : 0,
    bytes: buffer.length
  };
}

// output formatting
function format(counts, name) {
  const out = [];
  if (flags.l) out.push(counts.lines);
  if (flags.w) out.push(counts.words);
  if (flags.c) out.push(counts.bytes);
  out.push(name);
  return out.join(" ");
}

// each file statistics
let total = { lines: 0, words: 0, bytes: 0 };

files.forEach(file => {
  const res = wcFile(file);

  total.lines += res.lines;
  total.words += res.words;
  total.bytes += res.bytes;

  console.log(format(res, file));
});

// multiple files demonstrate total
if (files.length > 1) {
  console.log(format(total, "total"));
}