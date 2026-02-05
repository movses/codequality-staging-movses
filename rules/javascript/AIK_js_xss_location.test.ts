export function redirectUser(menuActionRedirectLinks: any) {
  // ruleid: AIK_js_xss_location
  window.location.href = menuActionRedirectLinks.proxyAsUserPage;
}