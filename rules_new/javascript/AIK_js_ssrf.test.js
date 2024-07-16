const axios = require('axios').default;
// Supported syntax:
// const axios = require('axios');
// import axios from 'axios';

this.baseUrl = "https://api.figma.com/"
this.baseUrl2 = "https://api.figma.com"

function safeCalls(param) {
  // ok: AIK_js_ssrf
  some.get(param);
}

function domainNameSanitize(param) {
  // ok: AIK_js_ssrf
  axios.get("https://example.com/" + param + ".json");
  // ok: AIK_js_ssrf
  axios.get(`https://example.com/${param}.json`);
  // ruleid: AIK_js_ssrf
  axios.get("https://example.com" + param);
  // ruleid: AIK_js_ssrf
  axios.get("https://" + param);
  // ruleid: AIK_js_ssrf
  axios.get("//" + param);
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

async function fetchCalls(param) {
  // ruleid: AIK_js_ssrf
  const response = await fetch(param);
}

async function postVariables(fileKey, payload)
{
  const resp = await axios.request({
    // ok: AIK_js_ssrf
    url: `${this.baseUrl}v1/files/${fileKey}/variables`
  })
  const resp2 = await axios.request({
    // ok: AIK_js_ssrf
    url: `${this.baseUrl2}/v1/files/${fileKey}/variables`
  })
}

async function postVariables2(fileKey, payload)
{
  const resp = await axios.request({
    // ruleid: AIK_js_ssrf
    url: `${fileKey}/v1/files/${this.baseUrl}/variables`
  })
}
