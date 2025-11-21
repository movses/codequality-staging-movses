import fs from "fs";
import yaml from "js-yaml"; // how to match this exactly for the sink
import express from "express";

const app = express();

const userArg1 = process.argv[2];
// ruleid: AIK_ts_yaml_deserialize
yaml.load(userArg1);

const dangerous = process.argv[3];
fs.writeFile("tmp.yaml", dangerous, () => {});
const loaded1 = fs.readFileSync("tmp.yaml", "utf8");
// ruleid: AIK_ts_yaml_deserialize
yaml.load(loaded1); // fails

app.post('/upload', upload.single('file'), (req, res) => {
    const file1 = req.file;
    const savePath = "static/location/test.yaml";
    fs.writeFile(savePath, file1.buffer, (err) => {
        if (err) {
            console.error(err);
            return res.status(500).send('Failed to save file.');
        }
        res.send(`File saved to ${savePath}`);
    });
    //ruleid: AIK_ts_yaml_deserialize
    yaml.load(savePath)

   //ruleid: AIK_ts_yaml_deserialize 
    yaml.load("static/location/test.yaml"); // fails
   
    res.send('ok');
});


app.post("/file", (req, res) => {
  const f = req.file.buffer;
  const p = "uploaded.yaml";
  fs.writeFileSync(p, f);
  const content = fs.readFileSync(p, "utf8");
  // ruleid: AIK_ts_yaml_deserialize
  yaml.load(content);
  res.send("done");
});

let temp;
temp = process.argv[4];
// ruleid: AIK_ts_yaml_deserialize
yaml.load(temp);


// ok: AIK_ts_yaml_deserialize
yaml.load("safe: value");

const safeData = "foo: bar";
// ok: AIK_ts_yaml_deserialize
yaml.load(safeData);

const safeFile = fs.readFileSync("config.yaml", "utf8");
// ok: AIK_ts_yaml_deserialize
yaml.load(safeFile);
 

let pathVar = "safe.yaml";
// ok: AIK_ts_yaml_deserialize
fs.writeFileSync(pathVar, "good: true");