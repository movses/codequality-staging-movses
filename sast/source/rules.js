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
    snippet = sourceFile.extractSnippetFromNodes(nodes);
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

function pathToLocations(fullPath) {
  return fullPath.map((part) => {
    if (part.parentFunction) {
      return extractLocation(part.sourceFile, [
        // add import nodes to snippet
        ...part.importNodes,
        // add parent function name params to snippet
        part.parentFunction.nameNode, part.parentFunction.parametersNode,
        part.node]);
    }

    return extractLocation(part.sourceFile, [
      // add import nodes to snippet
      ...part.importNodes,
      part.node]);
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

  return fillCallTraces(sourceFiles, calls);
}

function runRule(sourceFiles, rule) {
  if (rule.dangerous_calls) {
    return extractDangarousCalls(sourceFiles, rule.dangerous_calls).map(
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
