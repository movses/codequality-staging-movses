const fs = require('fs');
const path = require('path');

function listFilesInFolder(folder) {
  const files = [];
  fs.readdirSync(folder).forEach((file) => {
    const fileName = path.join(folder, file);
    if (fs.statSync(fileName).isDirectory()) {
      files.push(...listFilesInFolder(fileName));
    } else {
      files.push(fileName);
    }
  });
  return files;
}

function listFiles(relativePath) {
  const resolvedPath = path.resolve(relativePath);
  let pathes;
  if (fs.statSync(resolvedPath).isDirectory()) {
    pathes = listFilesInFolder(resolvedPath);
  } else {
    pathes = [resolvedPath];
  }

  return pathes;
}

function filterLocation(location, fileName) {
  const { ext, dir } = path.parse(fileName);
  // filter out extensions
  if (location.extensions && (!location.extensions.includes(ext.slice(1)))) {
    return false;
  }

  // filter dirs
  const dirs = dir.split(path.sep);
  if (location.exclude) {
    const exclude = dirs.some((d) => location.exclude.includes(d));
    if (exclude) {
      return false;
    }
  }

  return true;
}

module.exports = {
  listFiles,
  filterLocation,
};
