const fs = require('fs');

// This reads the file as a raw string first
const rawData = fs.readFileSync('students.json', 'utf8');
const students = JSON.parse(rawData);

console.log("--- Student Names ---");
students.forEach(s => console.log(s.name));