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
    const locations = [];
    if (this.sourceFile) {
      locations.push({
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
      });
    } else {
      // we assume this is a glocal location
      locations.push({
        physicalLocation: {
          artifactLocation: {
            uri: 'GLOBAL',
          },
          region: {
            startLine: 1,
            endLine: 1,
            snippet: {
              text: '',
            },
          },
        },
      });
    }
    return {
      message: this.rule.message,
      ruleId: this.rule.id,
      info: this.info,
      locations,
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
