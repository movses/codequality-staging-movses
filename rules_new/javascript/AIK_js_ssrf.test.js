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

const request = require('request');

function requestCalls(param) {
  // ruleid: AIK_js_ssrf
  request.get(param);
};

const needle = require('needle');

function needleCalls(param) {
  // ruleid: AIK_js_ssrf
  needle('GET', param);
};


import got from 'got';

function gotCalls(param) {
  // ruleid: AIK_js_ssrf
  const {data} = await got.post(param, {
    json: {
      hello: 'world'
    }
  }).json();
};

import fetch from 'node-fetch';

function fetchCalls(param) {
  // ruleid: AIK_js_ssrf
  const response = await fetch(param);
};
