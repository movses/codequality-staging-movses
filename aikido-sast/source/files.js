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
  const { ext, dir, base } = path.parse(fileName);
  // filter out extensions
  if (location.extensions && (!location.extensions.includes(ext.slice(1)))) {
    return false;
  }

  // filter dirs
  const dirs = dir.split(path.sep);
  if (location.excludeFolders) {
    const exclude = dirs.some((d) => location.excludeFolders.includes(d));
    if (exclude) {
      return false;
    }
  }

  if (location.excludeFiles) {
    if (location.excludeFiles.some((excludeFile) => base.includes(excludeFile))) {
      return false;
    }
  }

  return true;
}

function loadFiles(root) {
  const files = listFiles(root);
  return files.map((fileName) => ({
    absolutePath: fileName,
    path: path.relative(root, fileName),
  }));
}

module.exports = {
  listFiles,
  filterLocation,
  loadFiles,
};
