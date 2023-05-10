const { Result } = require('./Result');

function dangerousCallPerFile(sourceFile, functions) {
  const results = [];
  const traces = [];

  sourceFile.extract_calls().forEach((call) => {
    if (!functions.includes(call.function)) {
      return;
    }

    const callArguments = sourceFile.extractCallArguments(call.node);

    const topFunction = sourceFile.findTopFunction(call.node);
    if (topFunction) {
      const dangerousParams = [];

      topFunction.params.forEach((param, idx) => {
        if (callArguments.includes(param)) {
          dangerousParams.push({
            name: param,
            idx,
          });
        }
      });

      if (dangerousParams.length > 0) {
        traces.push({
          id: `${sourceFile.path}/${topFunction.name}`,
          path: sourceFile.path,
          functionName: topFunction.name,
          sourceFile,
          dangerousParams,
          traceSnippets: [{
            path: sourceFile.path,
            text: `${sourceFile.extractSnippet(topFunction.node.parametersNode, 0)}\n...\n${sourceFile.extractSnippet(call.node, 0)}`,
          }],
          node: call.node,
        });
        // if we found that one of the parameters is dangerous
        // we report this call lately with full chain of calls
        return;
      }
    }

    results.push({
      node: call.node,
      sourceFile,
      path: sourceFile.path,
      traceSnippets: [{
        path: sourceFile.path,
        text: sourceFile.extractSnippet(call.node),
      }],
    });
  });

  return { results, traces };
}
function dangerousCallTraces(sourceFile, traces) {
  const results = [];
  const nextTraces = [];
  const usedTraces = [];

  sourceFile.extract_calls().forEach((call) => {
    const trace = traces.find((r) => r.functionName === call.function);
    if (!trace) {
      return;
    }

    usedTraces.push(trace.id);

    const callArguments = sourceFile.extractCallArguments(call.node);

    const topFunction = sourceFile.findTopFunction(call.node);
    if (topFunction) {
      const dangerousParams = [];

      topFunction.params.forEach((param, idx) => {
        if (callArguments.includes(param)) {
          dangerousParams.push({
            name: param,
            idx,
          });
        }
      });

      if (dangerousParams.length > 0) {
        nextTraces.push({
          id: `${sourceFile.path}/${topFunction.name}`,
          path: sourceFile.path,
          sourceFile,
          functionName: topFunction.name,
          dangerousParams,
          traceSnippets: [{
            path: sourceFile.path,
            text: `${sourceFile.extractSnippet(topFunction.node.parametersNode, 0)}\n...\n${sourceFile.extractSnippet(call.node, 0)}`,
          }, ...trace.traceSnippets],
          node: call.node,
        });
        // if we found that one of the parameters is dangerous
        // we report this call lately with full chain of calls
        return;
      }
    }

    results.push({
      node: call.node,
      path: sourceFile.path,
      sourceFile,
      traceSnippets: [{
        path: sourceFile.path,
        text: sourceFile.extractSnippet(call.node),
      }, ...trace.traceSnippets],
    });
  });

  return { results, nextTraces, usedTraces };
}

function dangerousCall(sourceFiles, funcionNames) {
  // Find dangerous calls and iterate while we stiil have some call in chain
  const results = [];
  let traces = [];

  sourceFiles.forEach((sourceFile) => {
    const report = dangerousCallPerFile(sourceFile, funcionNames);

    results.push(...report.results);
    traces.push(...report.traces);
  });

  const processedTraces = [];
  // we break loop if no new traces found
  while (traces.length > 0) {
    const usedTraces = [];
    const nextTraces = [];
    // eslint-disable-next-line no-loop-func
    sourceFiles.forEach((sourceFile) => {
      const report = dangerousCallTraces(sourceFile, traces);
      results.push(...report.results);
      nextTraces.push(...report.nextTraces);
      usedTraces.push(...report.usedTraces);
    });

    // we keep track of all dangerous traces,
    // so when we try to find it once again we report
    // to not get in endless loop
    processedTraces.push(...traces.map((trace) => trace.id));
    const nexNextTraces = nextTraces.filter((trace) => {
      if (processedTraces.includes(trace.id)) {
        results.push({
          node: trace.node,
          path: trace.path,
          sourceFile: trace.sourceFile,
          traceSnippets: trace.traceSnippets,
        });
        return false;
      }
      return true;
    });

    // find unused traces and report them as results
    traces.forEach((trace) => {
      if (!usedTraces.includes(trace.id)) {
        results.push({
          node: trace.node,
          path: trace.path,
          sourceFile: trace.sourceFile,
          traceSnippets: trace.traceSnippets,
        });
      }
    });
    traces = nexNextTraces;
  }

  return results;
}
function runRule(sourceFiles, rule) {
  if (rule.dangerous_calls) {
    return dangerousCall(sourceFiles, rule.dangerous_calls).map(
      (result) => new Result(
        result.sourceFile,
        result.node,
        rule,
        { traceSnippets: result.traceSnippets },
      ),
    );
  }

  return [];
}

module.exports = {
  runRule,
};
