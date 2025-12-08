await Promise.race([
  job.getCallback(),
  new Promise((_, reject) =>
    // ok: AIK_ts_eval_nodejs
    setTimeout(() => reject(new Error(`Job timed out after ${timeout}ms`)), timeout)
  ),
]);

function timeout(request, next) {
    var timeout;
    if (request.timeout) {
    // ok: AIK_ts_eval_nodejs
    timeout = setTimeout(function () {
        request.abort();
        }, request.timeout);
    }

    next(function (response) {
        clearTimeout(timeout);
    });
}

function dummy(req, res, next) {
  // ruleid: AIK_ts_eval_nodejs
  eval(req.dummy.test);
}