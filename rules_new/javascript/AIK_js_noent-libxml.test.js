function handleXmlUpload({ file }, res, next) {
    if (utils.endsWith(file?.originalname.toLowerCase(), '.xml')) {
        challengeUtils.solveIf(datacache_1.challenges.deprecatedInterfaceChallenge, () => { return true; });
        if (((file?.buffer) != null) && utils.isChallengeEnabled(datacache_1.challenges.deprecatedInterfaceChallenge)) { // XXE attacks in Docker/Heroku containers regularly cause "segfault" crashes
            const data = file.buffer.toString();
            try {
                const sandbox = { libxml, data };
                vm.createContext(sandbox);
                // ruleid: AIK_js_noent-libxml
                const xmlDoc = vm.runInContext('libxml.parseXml(data, { noblanks: true, noent: true, nocdata: true })', sandbox, { timeout: 2000 });
                // ruleid: AIK_js_noent-libxml
                libxml.parseXml(data, { noblanks: true, noent: true, nocdata: true })
                let opts = { noblanks: true, noent: true, nocdata: true };
                // ruleid: AIK_js_noent-libxml
                libxml.parseXml(data, opts)
                const xmlString = xmlDoc.toString(false);
                challengeUtils.solveIf(datacache_1.challenges.xxeFileDisclosureChallenge, () => { return (utils.matchesEtcPasswdFile(xmlString) || utils.matchesSystemIniFile(xmlString)); });
                res.status(410);
                next(new Error('B2B customer complaints via file upload have been deprecated for security reasons: ' + utils.trunc(xmlString, 400) + ' (' + file.originalname + ')'));
            }
            catch (err) {
                if (utils.contains(err.message, 'Script execution timed out')) {
                    if (challengeUtils.notSolved(datacache_1.challenges.xxeDosChallenge)) {
                        challengeUtils.solve(datacache_1.challenges.xxeDosChallenge);
                    }
                    res.status(503);
                    next(new Error('Sorry, we are temporarily not available! Please try again later.'));
                }
                else {
                    res.status(410);
                    next(new Error('B2B customer complaints via file upload have been deprecated for security reasons: ' + err.message + ' (' + file.originalname + ')'));
                }
            }
        }
        else {
            res.status(410);
            next(new Error('B2B customer complaints via file upload have been deprecated for security reasons (' + file?.originalname + ')'));
        }
    }
    res.status(204).end();
}

function parseProducts(req, res) {
    // ruleid: AIK_js_noent-libxml
    var products = libxmljs.parseXmlString(req.files.products.data.toString('utf8'), {noent:true,noblanks:true})
    let opts = {noent:true,noblanks:true};
    // ruleid: AIK_js_noent-libxml
    libxmljs.parseXmlString(req.files.products.data.toString('utf8'), opts)
    const sandbox = { libxmljs, data: req.files.products.data };
    // ruleid: AIK_js_noent-libxml
    vm.runInContext('libxmljs.parseXmlString(data, {noent:true,noblanks:true})', sandbox, { timeout: 2000 });
    // ok: AIK_js_noent-libxml
    libxmljs.parseXmlString(req.files.products.data.toString('utf8'), {noblanks:true})
    // ok: AIK_js_noent-libxml
    libxmljs.parseXmlString('<catalog/>', {noent:true,noblanks:true})
}