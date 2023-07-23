const { Console } = require('node:console');

// simple logger that writes everything to stdout
const logger = Console({ stdout: process.stderr, stderr: process.stderr });

module.exports = logger;
