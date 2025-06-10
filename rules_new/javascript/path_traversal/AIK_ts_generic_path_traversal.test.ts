const express = require("express");
const fs = require("fs");
const path = require("path");
const app = express();

app.get(
  "/download-report",
  asyncHandler(async (req, res) => {
    const filename = req.query.filename as string;

    if (!filename) {
      res.status(400).json({ message: "Filename query parameter is required" });
      return;
    }
    // ruleid: AIK_ts_generic_path_traversal
    const filePath = path.join(__dirname, filename);
    console.log(`Downloading file from ${filePath}`);
    // ruleid: AIK_ts_generic_path_traversal
    fs.access(filename, fs.constants.F_OK, (err) => {
      if (err) {
        res.status(404).json({ message: "File not found" });
        return;
      }

      res.download(filePath, (err) => {
        if (err) {
          console.error("Error downloading file:", err);
          res.status(500).json({ message: "Error downloading file" });
        }
      });
    });
  })
);

// ok: AIK_ts_generic_path_traversal
const data = fs.readFileSync('./input.txt', { encoding: 'utf8', flag: 'r' });


app.get("/vuln", (req, res) => {
  let filePath = req.query.file;

  if (!filename) {
    res.status(400).send("You need a parameter called file.");
    return;
  }
  if (filePath.includes("../")) {
    res.send("Hacker caught!");
    return;
  }
  // ruleid: AIK_ts_generic_path_traversal
  filePath = path.resolve(__dirname, filePath);
  // ruleid: AIK_ts_generic_path_traversal
  fs.readFile(filePath, "utf8", (err, data) => {
    if (err) {
      res.send("Error reading file.");
    } else {
      res.send(data);
    }
  });
});
app.get("/", (req, res) => {
  res.send("Hi to 2nd Lab Path Traversal, the /vuln endpoint is what you want");
});
app.listen(3000, () => {
  console.log("Server is running on port 3000");
});

function getFilenameFromUrl(url) {
  // ruleid: AIK_ts_generic_path_traversal
  return path.resolve("/src", url);
}

function getFilenameFromUrlRegex(url) {
  // ok: AIK_ts_generic_path_traversal
  return path.resolve("/src", url.replace("..", ""));
}
