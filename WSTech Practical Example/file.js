const fs = require('fs');
fs.readFile('test.txt','utf8',(err,data) => {
    if (data) {
        console.log(data);
    }
    else{
        console.log(err);
    }
});
console.log("File reading Started");
