const service = require("../services/service1");


exports.someRoute = async (request, response) => {
    try {
        const result = service(request.files.file);
        res.status(200).send(result);
    } catch (err) {
        response.send(err);
    };
};


exports.otherRoute = async (request, response) => {
    try {
        const result = service(request.files.file);
        res.status(200).send(result);
    } catch (err) {
        console.log(err);
        Sentry.captureException(err);
        response.status(500).send(err);
    };
};
