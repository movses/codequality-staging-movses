import { Request, Response, NextFunction } from 'express'

const request = require('request')

module.exports = function badNormal () {
  return (req: Request, res: Response, next: NextFunction) => {
    const url = "//"+req.body.imageUrl
    const url1 = req.body['imageUrl'] + 123
    // ruleid: AIK_js_ssfr
    request.get(url)
    // ruleid: AIK_js_ssfr
    request.delete(url1+123)
    // ok: AIK_js_ssfr
    request.get(`https://reddit.com/${req.query.url}/fooo`)
    // ok: AIK_js_ssfr
    request.get("https://google.com/"+req.query.url)
    // ok: AIK_js_ssfr
    request.get(config_value.foo+req.query.url)
    // ok: AIK_js_ssfr
    request.get(config_value.foo+req.body.shouldalsonotcatch)
    // ok: AIK_js_ssfr
    request.get(config_value.foo+req)

    // ruleid: AIK_js_ssfr
    request.get(req.body.url)
    // ruleid: AIK_js_ssfr
    request.get(`${req.query.b}/fooo1`)
    // ruleid: AIK_js_ssfr
    request.patch("//"+req.query.f+config_value.url)

    const a = req.body.url
    // ruleid: AIK_js_ssfr
    request.put(a)
    // ruleid: AIK_js_ssfr
    request.del(`${url1}/fooo`)
    // ruleid: AIK_js_ssfr
    request.head(a+config_value.url)

    // ok: AIK_js_ssfr
    request.get(c+a)
    // ok: AIK_js_ssfr
    request.get(`${c}${a}/fooo`)
    // ok: AIK_js_ssfr
    request.get(c+a+config_value.url)

    // ok: AIK_js_ssfr
    request.get(c)
    // ok: AIK_js_ssfr
    request.get(`${c}`)
    // ok: AIK_js_ssfr
    request.get(c+config_value.url)

    // ruleid: AIK_js_ssfr
    request.get(req.body['url'])
    // ruleid: AIK_js_ssfr
    request.get(`${req.body['url']}/fooo`)
    // ruleid: AIK_js_ssfr
    request.get(req.body['url']+config_value.url)

    // ruleid: AIK_js_ssfr
    request.get("https://"+url1)
    // ruleid: AIK_js_ssfr
    request.get(`https://${req.body['url']}/fooo`)
    // ruleid: AIK_js_ssfr
    request.get("https://"+req.body['url']+config_value.url)
    // ruleid: AIK_js_ssfr
    request.get("//"+req.body['url']+config_value.url)
    // ok: AIK_js_ssfr
    request.get("//"+c+req.body['url']+config_value.url)

}
}


module.exports = function badWithTypes () {
  return ({ body }: Request, res: Response, next: NextFunction) => {
    const url = body.url
    // ruleid: AIK_js_ssfr
    request.get(url)
  }

}

module.exports = function goodWithTypes () {
  return ({ params, query, session }: Request, res: Response, next: NextFunction) => {
    const url = session
    // ok: AIK_js_ssfr
     request.get(url)
  }

}


function advanced () {
  return ({ body }: Request, res: Response, next: NextFunction) => {
    const url = body.url

    joinModeOrDeepSemgrep(url, res, next)

  }
  function joinModeOrDeepSemgrep (url: string, res: Response, next: NextFunction) {

    // ruleid: AIK_js_ssfr
    request.post(url)
  }

}
