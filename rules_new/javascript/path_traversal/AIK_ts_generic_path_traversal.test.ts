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
    // ok: AIK_ts_generic_path_traversal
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
const data = fs.readFileSync("./input.txt", { encoding: "utf8", flag: "r" });

app.get("/vuln", (req, res) => {
  let filePath = req.query.file;
  // ok: AIK_ts_generic_path_traversal
  filePath = path.resolve(__dirname, filePath);
  // ruleid: AIK_ts_generic_path_traversal
  fs.readFile(filePath, "utf8", (err, data) => {
    if (err) {
      res.send("Error reading file.");
    } else {
      res.send(data);
    }
  });

  if (!filename) {
    res.status(400).send("You need a parameter called file.");
    return;
  }
  if (filePath.includes("../")) {
    res.send("Hacker caught!");
    return;
  }
  // ok: AIK_ts_generic_path_traversal
  filePath = path.resolve(__dirname, filePath);
  // ok: AIK_ts_generic_path_traversal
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
  // ok: AIK_ts_generic_path_traversal
  return path.resolve("/src", url);
}

function getFilenameFromUrlRegex(url) {
  // ok: AIK_ts_generic_path_traversal
  return path.resolve("/src", url.replace("..", ""));
}

function prepareDestinationDirectory(value) {
  // ok: AIK_ts_generic_path_traversal
  const normalized = path.resolve(path.normalize(value).replace("..", ""));
  if (!fs.existsSync(normalized)) {
    fs.mkdirSync(normalized);
    fs.readdirSync("./node_modules/esqlate-server/example_definition").forEach(
      (filename) => {
        fs.copyFileSync(
          // ok: AIK_ts_generic_path_traversal
          path.join("./node_modules/esqlate-server/example_definition", filename),
          // ok: AIK_ts_generic_path_traversal
          path.basename(path.join(normalized, filename))
        );
      }
    );
  }

  if (fs.existsSync(normalized) && fs.statSync(normalized).isDirectory()) {
    return normalized;
  }

  throw new Error(
    "The definition directory (-f) either does not exist or is not a directory"
  );
}

app.on("ready", () => {
  startServer();

  protocol.registerFileProtocol("images", (req, cb) => {
    const url = req.url.substr(9);

    cb({
      // ok: AIK_ts_generic_path_traversal
      path: path.normalize(`${__dirname}/client/dist/${url}`),
    });
  });
  protocol.registerFileProtocol("icon", (req, cb) => {
    const url = req.url.substr(7);

    cb({
      // ok: AIK_ts_generic_path_traversal
      path: path.normalize(`${__dirname}/client/dist/${url}`),
    });
  });

  globalShortcut.register("CmdOrCtrl+R", () => {});

  createWindow();
});

function write_file(filename, data) {
  // ruleid: AIK_ts_generic_path_traversal
  let stream = fs.open("/" + filename, "w+");
  fs.write(stream, data, 0, data.length, 0);
  fs.close(stream);
}

const chokidarDev = () => {
  // ok: AIK_ts_generic_path_traversal
  fs.open(".hmr_pid.txt", "w", (err, fd) => {
    if (!err) {
      fs.close(fd, (err) => {
        if (err) {
          throw console.error(err);
        }
      });
    } else {
      throw console.error(err);
    }
  });

  console.log("HMR is active");

  chokidar
    .watch(chokidarPaths, { ignored: chokidarPathsIgnore })
    .on("all", (event, path) => {
      if (event === "change" && path !== null && path !== undefined) {
        console.log("File changed: " + path);

        console.log("Rebuilding files...");

        try {
          exec("npm run build").on("exit", () => {
            fs.readFile(".hmr_pid.txt", { encoding: "utf-8" }, (err, data) => {
              if (!err) {
                process.kill(data);
              } else {
                throw console.error(err);
              }
            });

            console.log("Restarting Electron process...");
            exec("npm run electron");
          });
        } catch (e) {
          throw console.error(e);
        }
      }
    });
};

function handleZipFileUpload(
  { file }: Request,
  res: Response,
  next: NextFunction
) {
  if (utils.endsWith(file?.originalname.toLowerCase(), ".zip")) {
    if (
      file?.buffer != null &&
      utils.isChallengeEnabled(challenges.fileWriteChallenge)
    ) {
      const buffer = file.buffer;
      const filename = file.originalname.toLowerCase();
      // ok: AIK_ts_generic_path_traversal
      const tempFile = path.join(os.tmpdir(), filename);
      // ruleid: AIK_ts_generic_path_traversal
      fs.open(tempFile, "w", function (err, fd) {
        if (err != null) {
          next(err);
        }
        fs.write(fd, buffer, 0, buffer.length, null, function (err) {
          if (err != null) {
            next(err);
          }
          fs.close(fd, function () {
            // ruleid: AIK_ts_generic_path_traversal
            fs.createReadStream(tempFile)
              .pipe(unzipper.Parse())
              .on("entry", function (entry: any) {
                const fileName = entry.path;
                // ok: AIK_ts_generic_path_traversal
                const absolutePath = path.resolve("uploads/complaints/" + fileName);
                challengeUtils.solveIf(challenges.fileWriteChallenge, () => {
                  return absolutePath === path.resolve("ftp/legal.md");
                });
                if (absolutePath.includes(path.resolve("."))) {
                  entry.pipe(
                    fs
                      // ruleid: AIK_ts_generic_path_traversal
                      .createWriteStream("uploads/complaints/" + fileName)
                      .on("error", function (err) {
                        next(err);
                      })
                  );
                } else {
                  entry.autodrain();
                }
              })
              .on("error", function (err: unknown) {
                next(err);
              });
          });
        });
      });
    }
    res.status(204).end();
  } else {
    next();
  }
}

// Samples from: https://github.com/aikido-internal-tests/autofix-sast/blob/main/js-path-traversal/sample-1/y.js

function function1(userId) {
  // ok: AIK_ts_generic_path_traversal
  const filePath = path.join(__dirname, userId);
  return safeRead(filePath);
}

/**
 * Reads a file using path.resolve with current directory
 * @param {string} userId - The user ID to construct the path
 * @returns {string} The file contents
 */
function function2(userId) {
  // ok: AIK_ts_generic_path_traversal
  const filePath = path.resolve(__dirname, userId);
  return safeRead(filePath);
}

function function3(userId) {
  if (!userId.startsWith('./') || !userId.startsWith('../')) {
    // ok: AIK_ts_generic_path_traversal
    const filePath = path.resolve(__dirname, userId);
    return safeRead(filePath);
  }
}

function function4(userId) {
  if (userId.startsWith('./') || userId.startsWith('../')) {
    return false;
  }
    // ok: AIK_ts_generic_path_traversal
    const filePath = path.resolve(__dirname, userId);
    return safeRead(filePath);
}

function function5(userId) {
  if (!userId.startsWith('./') && !userId.startsWith('../')) {
    return false;
  }
    // ok: AIK_ts_generic_path_traversal
    const filePath = path.resolve(__dirname, userId);
    return safeRead(filePath);
}

function function6(userId) {
  if (!userId.includes('./') || !userId.includes('../')) {
    // ok: AIK_ts_generic_path_traversal
    const filePath = path.resolve(__dirname, userId);
    return safeRead(filePath);
  }
}

function function7(userId) {
  if (userId.includes('./') || userId.includes('../')) {
    return false;
  }
    // ok: AIK_ts_generic_path_traversal
    const filePath = path.resolve(__dirname, userId);
    return safeRead(filePath);
}

function function8(userId) {
  if (!userId.includes('./') && !userId.includes('../')) {
    return false;
  }
    // ok: AIK_ts_generic_path_traversal
    const filePath = path.resolve(__dirname, userId);
    return safeRead(filePath);
}

function function9(userId) {
  const normalized = path.normalize(userId);
  const resolved = path.join(baseDir, normalized);

  if (!resolved.startsWith(path.resolve(baseDir))) {
    return false;
  }
    // ok: AIK_ts_generic_path_traversal
    const filePath = path.resolve(__dirname, userId);
    return safeRead(filePath);
}

function function12(zipEntries) {
    zipEntries.forEach(function (zipEntry) {
        if (!zipEntry.isDirectory) {
          // console.log(zipEntry.toString()); // outputs zip entries information
          zip.extractEntryTo(zipEntry.entryName, translationsPath, false, true, zipEntry.name)
          if (zipEntry.name && zipEntry.name.includes('..')) {
            throw new Error('Invalid filename detected')
          }
        // ok: AIK_ts_generic_path_traversal
          console.log('Extracted:', path.resolve(translationsPath, zipEntry.name))
        }
      })
}

function function10(userId) {
  const normalized = path.normalize(userId);
  const resolved = path.join(baseDir, normalized);

  if (resolved.startsWith(path.resolve(baseDir))) {
    // ok: AIK_ts_generic_path_traversal
    const filePath = path.resolve(__dirname, userId);
    return safeRead(filePath);
  }
}

function function11(userId) {
    if (userId.includes('..')) {
        throw new Error('Path traversal is not allowed');
    }

    let dir = path.resolve(userId);
    const root = path.parse(dir).root;

    while (true) {
    // ok: AIK_ts_generic_path_traversal
        const globalJsonPath = path.join(dir, 'global.json');
        if (fs.existsSync(globalJsonPath)) {
            fs.unlinkSync(globalJsonPath);
            console.log(`Removed global.json at ${globalJsonPath}`);
        }
        if (dir === root) break;
        dir = path.dirname(dir);
    }
}

function function12(param) {
  // ok: AIK_ts_generic_path_traversal
  const myPromise = Promise.resolve({
      status: true,
      message: "Instant success!",
      result: param,
  });

  myPromise.then(data => {
      console.log(data.message); // Outputs: "Instant success!"
  });
}

function function13(param) {
  return new Promise((resolve, reject) => {
      let result = { user: "Alice" };
      // ok: AIK_ts_generic_path_traversal
      const filePath = path.resolve(__dirname, param);
      // ok: AIK_ts_generic_path_traversal
      resolve({
          status: true,
          message: "Message",
          result: param
      });
  });
}

import { resolve } from 'path'; 

function function14(userInput) {
  // ok: AIK_ts_generic_path_traversal
  const lodash_join = _.join(userInput, '\n');
  
  // ok: AIK_ts_generic_path_traversal
  return resolve(__dirname, userInput); 
}

function function15({ query }: Request, res: Response){
  // ruleid: AIK_ts_generic_path_traversal
  const fileContent = fs.readFileSync(query.filename, 'utf8');
  res.send(fileContent);
};

function function16() {
  return ({ query }: Request, res: Response) => {
      // ruleid: AIK_ts_generic_path_traversal
      const fileContent = fs.readFileSync(query.filename, 'utf8');
      res.send(fileContent);
  }
}

function function17(name) {
  // ok: AIK_ts_generic_path_traversal
  const p = path.join(__dirname, "uploads", name);
  // ruleid: AIK_ts_generic_path_traversal
  return fs.readFileSync(p, "utf8");
}

function function18(name, body) {
  // ruleid: AIK_ts_generic_path_traversal
  fs.writeFileSync(path.join("/var/data", name), body);
  // ruleid: AIK_ts_generic_path_traversal
  fs.writeFile("uploads/" + name, body, () => {});
  // ruleid: AIK_ts_generic_path_traversal
  fs.promises.writeFile(name, body);
  // ok: AIK_ts_generic_path_traversal
  fs.writeFileSync("/var/data/static.txt", body);
  // ok: AIK_ts_generic_path_traversal
  fs.writeFileSync(path.join("/var/data", path.basename(name)), body);
  // ok: AIK_ts_generic_path_traversal
  fs.writeFileSync(path.join("/var/data", name.replace(/\.\./g, "")), body);
}

function function19(name) {
  // ruleid: AIK_ts_generic_path_traversal
  const out = fs.createWriteStream(`uploads/${name}`);
  // ok: AIK_ts_generic_path_traversal
  const log = fs.createWriteStream("/var/log/app.log");
}

function function20(name, body) {
  if (name.includes("..")) {
    throw new Error("Path traversal is not allowed");
  }
  // ok: AIK_ts_generic_path_traversal
  fs.writeFileSync(path.join("/var/data", name), body);
  // ok: AIK_ts_generic_path_traversal
  fs.createWriteStream(path.join("/var/data", name));
}
