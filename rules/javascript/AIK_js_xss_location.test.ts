export function redirectUser(menuActionRedirectLinks: any) {
  // ruleid: AIK_js_xss_location
  window.location.href = menuActionRedirectLinks.proxyAsUserPage;
}

const redirectUri = searchParams.get('redirectUri');
const visitRedirect = useCallback(() => {
  // ruleid: AIK_js_xss_location
  globalThis.location.href = redirectUri ?? '/';
}, [redirectUri]);

export function redirectUserSafe(menuActionRedirectLinks: any) {
  // ok: AIK_js_xss_location
  window.location.href = "https://aikido.dev";
}

import { useEffect, useRef } from 'react';
import logo from './logo.svg';
import { Spinner } from "./Spinner";

function getSardineUrl() {
  switch (document.location.host) {
    case 'link.sardine.ai':
      return 'api.sardine.ai';
    case 'link.sandbox.sardine.ai':
      return 'api.sandbox.sardine.ai';
    case 'link.dev.sardine.ai':
      return 'api.dev.sardine.ai';
  }
  return 'api.dev.sardine.ai';
}

function getEnvironment() {
  switch (document.location.host) {
    case 'link.sardine.ai':
      return 'production';
    case 'link.sandbox.sardine.ai':
      return 'sandbox';
    case 'link.dev.sardine.ai':
      return 'development';
  }
  return 'development';
}

function App() {
  const hasRedirected = useRef(false);
  const waitingForCameraPermission = useRef(true);
  const sdkLoaded = useRef(false);
  const params = new URLSearchParams(window.location.search);
  const customerId = params.get('cuid') || "";
  const clientId = params.get('clid') || "";
  const flow = params.get('t') || "";
  const sessionKey = params.get('sk') || `meet-${Date.now()}`;
  const linkId = params.get('id') || "";

  // 
  const interviewId = params.get('interview_id') || "";
  const pwd = params.get('pwd') || "";
  const software = params.get('sw') || "meet";
  const newTab = params.get('nt') || "";
  let redirectURL = params.get('r') || "";
  if (!redirectURL) {
    switch (software) {
      case "zoom":
        redirectURL = `https://us02web.zoom.us/j/${interviewId}?pwd=${pwd}`;
        break;
      case "meet":
        redirectURL = `https://meet.google.com/${interviewId}`;
        break;
    }
  }
  // 

  let loadingText = "";
  if (flow.includes("meeting") || flow.includes("interview") || flow.includes("video")) {
    loadingText = "Your meeting link is being loaded...";
    navigator.mediaDevices.getUserMedia({audio:true,video:true}).then(() => {
      waitingForCameraPermission.current = false;
      initSDKIfNeeded();
    }).catch((err) => {
      console.error('Error accessing media devices.', err);
      waitingForCameraPermission.current = false;
      initSDKIfNeeded();
    });
  } else {
    loadingText = "Your link is being loaded...";
    waitingForCameraPermission.current = false;
  }

  // 
  // 
  // 
  //
  // 
  const scriptLoaded = useRef(false);

  //
  const riskCheckURL = new URL(`https://risk-api-proxy-605708050422.us-central1.run.app`);
  const searchParams = new URLSearchParams({
    skey: sessionKey,
    flow: flow,
    clientId: clientId,
    customerId: customerId,
  });
  riskCheckURL.search = searchParams.toString();

  const initSDKIfNeeded = () => {
    if (!sdkLoaded.current || waitingForCameraPermission.current) {
      return;
    }
    console.log('Initializing Sardine SDK...');
    (window as any)._Sardine.createContext({
      clientId: clientId,
      sessionKey,
      userIdHash: customerId,
      flow,
      environment: getEnvironment(),
      parentElement: document.body,
      // called when sardine generates/restores deviceID for given device.
      onDeviceResponse: function () {
        if (linkId) {
          const body = JSON.stringify({
            linkId,
            clientId,
            customerId,
            sessionKey,
          });
          const options = {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
            },
            body,
          };
          console.log(body);
          fetch(`https://${getSardineUrl()}/v1/tracking-links/open`, options)
            .then(response => response.json())
            .then(result => {
              console.log(result);
// ruleid: AIK_js_xss_location
              window.location.href = redirectURL;
            })
            .catch(error => {
              console.error('Error:', error);
            });
        } else {
          fetch(riskCheckURL.toString())
            .then(response => response.json())
            .then(result => {
              // redirect only after all is done
              if (newTab === "true") {
                if (!hasRedirected.current) {
                  hasRedirected.current = true;
// ruleid: AIK_js_xss_location
                  window.open(redirectURL, '_blank');
// ok: AIK_js_xss_location
                  window.open('safe_url', redirectURL);
                }
              } else {
// ruleid: AIK_js_xss_location
                window.location.href = redirectURL;
              }
              console.log('Success:', result);
            })
            .catch(error => {
              console.error('Error:', error);
            });
          }
      }
    });
  };

  const onload = () =>  {
    sdkLoaded.current = true;
    initSDKIfNeeded();
  };

  useEffect(() => {
    if (scriptLoaded.current) return;
    const script = document.createElement('script');
    script.type = 'text/javascript';
    script.src = `https://${getSardineUrl()}/assets/loader.min.js`;
    script.async = true;
    scriptLoaded.current = true;
    script.onload = () => onload();
    script.onerror = () => {
      scriptLoaded.current = false;
      console.error('Error loading external script');
    };
    document.body.appendChild(script);
  }, []);

  return
}

export default App;