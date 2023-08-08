const { Result } = require('./Result');
const { getTrace, buildTraces, forEachPath } = require('./trace');
const { nodesLineNumbers, range } = require('./SourceFile');

// flag to add full snippets to output (default: true)
const SAST_FULL_SNIPPETS = (process.env.SAST_FULL_SNIPPETS !== 'false');

function extractLocation(sourceFile, lines, additionalLines) {
  // SARIF-like location field with snippet
  const snippet = {
    text: sourceFile.extractSnippetFromLines(lines),
  };
  if (SAST_FULL_SNIPPETS) {
    snippet.fullText = sourceFile.extractSnippetFromLines(lines.concat(additionalLines));
  }

  return {
    uri: sourceFile.path,
    region: {
      startLine: Math.min(...lines),
      endLine: Math.max(...lines),
      snippet,
    },
  };
}

function pathToLocations(fullPath) {
  return fullPath.map((trace) => {
    let lines = [];
    let additionalLines = [];

    // lines with call node
    lines = lines.concat(nodesLineNumbers([trace.node]));

    // lines with import statement
    lines = lines.concat(nodesLineNumbers(trace.importNodes));

    // parent function lines
    if (trace.parentFunction) {
      lines = lines.concat(nodesLineNumbers(
        [trace.parentFunction.nameNode, trace.parentFunction.parametersNode],
      ));
      // all lines between parent fuunction declarationb and call
      additionalLines = range(
        trace.parentFunction.nameNode.startPosition.row,
        trace.node.startPosition.row);
    } else {
      // no parent function, we add 10 previous lines
      additionalLines = range(trace.node.startPosition.row - 10, trace.node.startPosition.row);
    }

    return extractLocation(trace.sourceFile, lines, additionalLines);
  });
}

// inplace fill the traces for each call
function fillCallTraces(sourceFiles, calls) {
  // collect traces
  const traces = [];
  calls.forEach((call) => {
    if (call.trace.parentFunction) {
      traces.push(call.trace);
    }
  });

  const allTraces = buildTraces(sourceFiles, traces);

  calls.forEach((call) => {
    // we update call.pathes inplace
    // eslint-disable-next-line no-param-reassign
    call.pathes = [];
    if (call.trace.parentFunction) {
      forEachPath(allTraces.get(call.trace.id), [], (fullPath) => {
        call.pathes.push(pathToLocations(fullPath));
      });
    }
  });

  return calls;
}

function extractDangarousCalls(sourceFiles, dangerousCalls) {
  // collect dangerous calls
  const calls = [];
  const dangerousFunctionNames = new Set(dangerousCalls.map((d) => d.function));
  sourceFiles.queryCallsTo(dangerousFunctionNames, (call) => {
    dangerousCalls.forEach((dangerousCallConfig) => {
      if (call.function !== dangerousCallConfig.function) {
        return;
      }
      const imports = call.sourceFile.queryImports(dangerousCallConfig.lib);
      if (imports.length === 0) {
        return;
      }
      calls.push({
        node: call.node,
        sourceFile: call.sourceFile,
        trace: getTrace(call.sourceFile, call.node),
      });
    });
  });

  return calls;
}

function runRule(sourceFiles, rule) {
  if (rule.dangerous_calls) {
    const calls = extractDangarousCalls(sourceFiles, rule.dangerous_calls);
    const callWithTraces = fillCallTraces(sourceFiles, calls);
    return callWithTraces.map(
      (result) => new Result(
        result.sourceFile,
        result.node,
        rule,
        { traceSnippets: result.pathes },
      ),
    );
  }

  return [];
}

module.exports = {
  runRule,
};
