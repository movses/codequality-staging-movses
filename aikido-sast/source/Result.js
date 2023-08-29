class Result {
  sourceFile;

  node;

  rule;

  info;

  constructor(sourceFile, node, rule, info) {
    this.sourceFile = sourceFile;
    this.node = node;
    this.rule = rule;
    this.info = info;
  }

  toJSON() {
    let location = {};
    if (this.sourceFile) {
      // do not set location for project wide rules (no source file)
      location = {
        physicalLocation: {
          artifactLocation: {
            uri: this.sourceFile.path,
          },
          region: {
            startLine: this.node.startPosition.row,
            endLine: this.node.endPosition.row,
            snippet: {
              text: this.sourceFile.extractSnippet(this.node),
            },
          },
        },
      };
    }
    return {
      message: this.rule.message,
      ruleId: this.rule.id,
      info: this.info,
      locations: [location],
    };
  }
}

function safirReport(results) {
  return {
    runs: [
      {
        results,
        tool: {
          driver: {
            name: 'aikido_sast',
          },
        },
      },
    ],
  };
}

module.exports = { safirReport, Result };
