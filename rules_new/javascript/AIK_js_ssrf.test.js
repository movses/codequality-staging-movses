const axios = require('axios').default;
// Supported syntax:
// const axios = require('axios');
// import axios from 'axios';


function safeCalls(param) {
  // ok: AIK_js_ssrf
  some.get(param);
};

function domainNameSanitize(param) {
  // ok: AIK_js_ssrf
  axios.get("https://example.com/" + param + ".json");
  // ok: AIK_js_ssrf
  axios.get(`https://example.com/${param}.json` + );
  // ruleid: AIK_js_ssrf
  axios.get("https://example.com" + param);
};


function axiosCalls(param) {
  // ruleid: AIK_js_ssrf
  axios.get(param);
  // ok: AIK_js_ssrf
  axios.get("http://example.com", param);

  axios({
    // ruleid: AIK_js_ssrf
    url: param,
    data: { user: 1 }
  });
  // ok: AIK_js_ssrf
  axios({
    url: "http://example.com",
    data: param
  });

  
  const config = {
    // todoruleid tainted config not supported yet
    url: param,
    data: { user: 1 }
  };
  axios(config);
};

/**
 * ORIGINAL TEST FILE
 */
import { Request, Response, NextFunction } from 'express'

const request = require('request')

module.exports = function badNormal () {
  return (req: Request, res: Response, next: NextFunction) => {
    const url = "//"+req.body.imageUrl
    const url1 = req.body['imageUrl'] + 123
    // ruleid: AIK_js_ssrf
    request.get(url)
    // ruleid: AIK_js_ssrf
    request.delete(url1+123)
    // ok: AIK_js_ssrf
    request.get(`https://reddit.com/${req.query.url}/fooo`)
    // ok: AIK_js_ssrf
    request.get("https://google.com/"+req.query.url)
    // ok: AIK_js_ssrf
    request.get(config_value.foo+req.query.url)
    // ok: AIK_js_ssrf
    request.get(config_value.foo+req.body.shouldalsonotcatch)
    // ok: AIK_js_ssrf
    request.get(config_value.foo+req)

    // ruleid: AIK_js_ssrf
    request.get(req.body.url)
    // ruleid: AIK_js_ssrf
    request.get(`${req.query.b}/fooo1`)
    // ruleid: AIK_js_ssrf
    request.patch("//"+req.query.f+config_value.url)

    const a = req.body.url
    // ruleid: AIK_js_ssrf
    request.put(a)
    // ruleid: AIK_js_ssrf
    request.del(`${url1}/fooo`)
    // ruleid: AIK_js_ssrf
    request.head(a+config_value.url)

    // ok: AIK_js_ssrf
    request.get(c+a)
    // ok: AIK_js_ssrf
    request.get(`${c}${a}/fooo`)
    // ok: AIK_js_ssrf
    request.get(c+a+config_value.url)

    // ok: AIK_js_ssrf
    request.get(c)
    // ok: AIK_js_ssrf
    request.get(`${c}`)
    // ok: AIK_js_ssrf
    request.get(c+config_value.url)

    // ruleid: AIK_js_ssrf
    request.get(req.body['url'])
    // ruleid: AIK_js_ssrf
    request.get(`${req.body['url']}/fooo`)
    // ruleid: AIK_js_ssrf
    request.get(req.body['url']+config_value.url)

    // ruleid: AIK_js_ssrf
    request.get("https://"+url1)
    // ruleid: AIK_js_ssrf
    request.get(`https://${req.body['url']}/fooo`)
    // ruleid: AIK_js_ssrf
    request.get("https://"+req.body['url']+config_value.url)
    // ruleid: AIK_js_ssrf
    request.get("//"+req.body['url']+config_value.url)
    // ok: AIK_js_ssrf
    request.get("//"+c+req.body['url']+config_value.url)

    // no other methods with get or post or ...
    // ok: AIK_js_ssrf
    request.getTranslation("https://"+url1)
    // ok: AIK_js_ssrf
    request.deleteTranslation("https://"+url1)

    // avoid false positives where there is a param not at the start of the string
    // ok: AIK_js_ssrf
    request.get(`repos/getethos/ethos/pulls/${url}/reviews`)
    // ok: AIK_js_ssrf
    request.get(`/api/v1/policy/${req.body['url']}/document?pageSize=100`, { headers })
    // ruleid: AIK_js_ssrf
    request.get(`${url}/reviews`)
    // ruleid: AIK_js_ssrf
    request.get(`${req.body['url']}/document?pageSize=100`, { headers })

    // ok: AIK_js_ssrf
    this.client.get(`v1/basisprofielen/${url}`)
  }
}


module.exports = function badWithTypes () {
  return ({ body }: Request, res: Response, next: NextFunction) => {
    const url = body.url
    // ruleid: AIK_js_ssrf
    request.get(url)
  }

}

module.exports = function goodWithTypes () {
  return ({ params, query, session }: Request, res: Response, next: NextFunction) => {
    const url = session
    // ok: AIK_js_ssrf
     request.get(url)
  }

}


function advanced () {
  return ({ body }: Request, res: Response, next: NextFunction) => {
    const url = body.url

    joinModeOrDeepSemgrep(url, res, next)

  }
  function joinModeOrDeepSemgrep (url: string, res: Response, next: NextFunction) {

    // ruleid: AIK_js_ssrf
    request.post(url)
  }

}
