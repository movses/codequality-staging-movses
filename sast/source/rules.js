const { Result } = require('./Result');
const { getTrace, buildTraces, forEachPath } = require('./trace');

const SAST_FULL_SNIPPETS = (process.env.SAST_FULL_SNIPPETS === 'true');

function extractLocation(sourceFile, nodes) {
  // SARIF-like location field with snippet
  const firstNode = nodes[0];
  const lastNode = nodes[nodes.length - 1];
  let snippet = '';
  if (nodes.length === 1) {
    snippet = sourceFile.extractSnippet(firstNode);
  } else if (SAST_FULL_SNIPPETS) {
    snippet = sourceFile.extractRawSnippet(firstNode.startPosition.row, lastNode.endPosition.row);
  } else {
    snippet = `${sourceFile.extractSnippet(firstNode, 0)}\n...\n${sourceFile.extractSnippet(lastNode, 0)}`;
  }

  return {
    uri: sourceFile.path,
    region: {
      startLine: firstNode.startPosition.row,
      endLine: lastNode.endPosition.row,
      snippet: {
        text: snippet,
      },
    },
  };
}

function dangerousCallPerFile(sourceFile, dangerousCalls) {
  const results = [];

  sourceFile.extract_calls().forEach((call) => {
    const sourceFileImports = sourceFile.extractImports();
    dangerousCalls.forEach((dangerousCallConfig) => {
      if (call.function !== dangerousCallConfig.function) {
        return;
      }
      if (!sourceFile.isImported(sourceFileImports, dangerousCallConfig.lib)) {
        return;
      }

      results.push({
        node: call.node,
        sourceFile,
        trace: getTrace(sourceFile, call.node),
      });
    });
  });

  return results;
}

function pathToLocations(fullPath) {
  return fullPath.map((part) => {
    if (part.parentFunction) {
      return extractLocation(part.sourceFile, [part.parentFunction.node.parametersNode, part.node]);
    }
    return extractLocation(part.sourceFile, [part.node]);
  });
}

function dangerousCall(sourceFiles, dangerousCalls) {
  // collect dangerous calls
  const calls = [];
  sourceFiles.forEach((sourceFile) => {
    calls.push(...dangerousCallPerFile(sourceFile, dangerousCalls));
  });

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
function runRule(sourceFiles, rule) {
  if (rule.dangerous_calls) {
    return dangerousCall(sourceFiles, rule.dangerous_calls).map(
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
