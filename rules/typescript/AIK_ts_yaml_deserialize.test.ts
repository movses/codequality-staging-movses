const yaml = require('js-yaml');

function Main()
{  let user_input = process.argv[1];
   //ruleid: AIK_ts_yaml_deserialize
   yaml.load(user_input);

   //ok: AIK_ts_yaml_deserialize
    yaml.load("abccc");

}

Main();

const express = require('express');
const multer = require('multer');
const upload = multer();

const app = express();

app.post('/upload', upload.single('file'), (req, res) => {
    const file1 = req.file;
    const buffer1 = req.file.buffer;
    const savePath = "static/location/test.yaml";
    fs.writeFile(savePath, file1.buffer, (err) => {
        if (err) {
            console.error(err);
            return res.status(500).send('Failed to save file.');
        }
        res.send(`File saved to ${savePath}`);
    });
    //ruleid: AIK_ts_yaml_deserialize
    yaml.load("static/location/test.yaml");

    //ruleid: AIK_ts_yaml_deserialize
    yaml.load(savePath);
    res.send('ok');
});

app.listen(3000);
