const axios = require('axios').default;
// Supported syntax:
// const axios = require('axios');
// import axios from 'axios';

this.exUrl = "https://api.figma.com/"
this.exUrl2 = "https://api.figma.com"

function safeCalls(param) {
  // ok: AIK_js_ssrf
  some.get(param);
}

function domainNameSanitize(param) {
  // ok: AIK_js_ssrf
  axios.get("https://example.com/" + param + ".json");
  // ok: AIK_js_ssrf
  axios.get(`https://example.com/${param}.json`);
  // ok: AIK_js_ssrf
  axios.get(`${config.baseUrl}${param}.json`);
  // ruleid: AIK_js_ssrf
  axios.get("https://example.com" + param);
  // ruleid: AIK_js_ssrf
  axios.get("https://" + param);
  // ruleid: AIK_js_ssrf
  axios.get("//" + param);
  // ok: AIK_js_ssrf
  axios.put(`/api/v2/accounts/${userid}/users/${param}`, {} )
  // ok: AIK_js_ssrf
  axios.put("/api/v2/accounts/"+userid+"/users/"+param, {} )
  // ok: AIK_js_ssrf
  axios.put(`/api/v2/accounts/${userid}/accounts/${userid}/users/${param}`, {} )
  // ok: AIK_js_ssrf
  axios.put(`/api/v2/accounts/${userid}/accounts/${userid}/users/${param}/data`, {} )
  // ok: AIK_js_ssrf
  axios.put("/api/v2/accounts/"+userid+"/accounts/"+userid+"/users/"+param, {} )
  // ok: AIK_js_ssrf
  axios.put("/api/v2/accounts/"+userid+"/accounts/"+userid+"/users/"+param+"/data", {} )
  // ok: AIK_js_ssrf
  axios.put("/api/v2/accounts/users?id="+param, {} )
}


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
}

const request = require('request');

function requestCalls(param) {
  // ruleid: AIK_js_ssrf
  request.get(param);
}

const needle = require('needle');

function needleCalls(param) {
  // ruleid: AIK_js_ssrf
  needle('GET', param);
}


import got from 'got';

async function gotCalls(param) {
  // ruleid: AIK_js_ssrf
  const {data} = await got.post(param, {
    json: {
      hello: 'world'
    }
  }).json();
}

import fetch from 'node-fetch';
const nodeFetch = require('node-fetch');
const nodeFetchDefault = require('node-fetch').default;
import * as nodeFetchNs from 'node-fetch';

async function fetchCalls(param) {
  // ruleid: AIK_js_ssrf
  const response = await fetch(param);
  // ruleid: AIK_js_ssrf
  const response2 = await fetch(param, {});
  // ok: AIK_js_ssrf
  await fetch("https://example.com");
}

function nodeFetchCalls(param) {
  // ruleid: AIK_js_ssrf
  nodeFetch(param);
  // ruleid: AIK_js_ssrf
  nodeFetch.default(param, {});
  // ruleid: AIK_js_ssrf
  nodeFetchDefault(param);
  // ruleid: AIK_js_ssrf
  nodeFetchNs.default(param);
  // ok: AIK_js_ssrf
  nodeFetch("https://example.com");
  // ok: AIK_js_ssrf
  nodeFetch.default("https://example.com", {});
  // ok: AIK_js_ssrf
  nodeFetchNs.default("https://example.com");
}

async function postVariables(fileKey, payload)
{
  const resp = await axios.request({
    // ok: AIK_js_ssrf
    url: `${this.exUrl}v1/files/${fileKey}/variables`
  })
  const resp2 = await axios.request({
    // ok: AIK_js_ssrf
    url: `${this.exUrl2}/v1/files/${fileKey}/variables`
  })
  const url = config.url
  const resp3 = await axios.request({
    // ok: AIK_js_ssrf
    url: `${url}/v1/files/${fileKey}/variables`
  })
  const url2 = PRODconfig.url + fileKey
  const resp4 = await axios.request({
    // ok: AIK_js_ssrf
    url: `${url2}/v1/files/${fileKey}/variables`
  })
}

async function postVariables2(fileKey, payload)
{
  const resp = await axios.request({
    // ruleid: AIK_js_ssrf
    url: `${fileKey}/v1/files/${this.exUrl}/variables`
  })
}


export function profileImageUrlUpload () {
  return async (req: Request, res: Response, next: NextFunction) => {
    if (req.body.imageUrl !== undefined) {
      const url = req.body.imageUrl
      if (url.match(/(.)*solve\/challenges\/server-side(.)*/) != null) req.app.locals.abused_ssrf_bug = true
      const loggedInUser = security.authenticatedUsers.get(req.cookies.token)
      if (loggedInUser) {
        try {
// ruleid: AIK_js_ssrf
          const response = await fetch(url)
          if (!response.ok || !response.body) {
            throw new Error('url returned a non-OK status code or an empty body')
          }
          const ext = ['jpg', 'jpeg', 'png', 'svg', 'gif'].includes(url.split('.').slice(-1)[0].toLowerCase()) ? url.split('.').slice(-1)[0].toLowerCase() : 'jpg'
          const fileStream = fs.createWriteStream(`frontend/dist/frontend/assets/public/images/uploads/${loggedInUser.data.id}.${ext}`, { flags: 'w' })
          await finished(Readable.fromWeb(response.body as any).pipe(fileStream))
          await UserModel.findByPk(loggedInUser.data.id).then(async (user: UserModel | null) => { return await user?.update({ profileImage: `/assets/public/images/uploads/${loggedInUser.data.id}.${ext}` }) }).catch((error: Error) => { next(error) })
        } catch (error) {
          try {
            const user = await UserModel.findByPk(loggedInUser.data.id)
            await user?.update({ profileImage: url })
            logger.warn(`Error retrieving user profile image: ${utils.getErrorMessage(error)}; using image link directly`)
          } catch (error) {
            next(error)
            return
          }
        }
      } else {
        next(new Error('Blocked illegal activity by ' + req.socket.remoteAddress))
        return
      }
    }
    res.location(process.env.BASE_PATH + '/profile')
    res.redirect(process.env.BASE_PATH + '/profile')
  }
}