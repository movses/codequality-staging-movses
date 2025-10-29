function callBrokerClick(res, phoneNumber) {
  if (phoneNumber) {
      // ok: express_open_redirect
      res.redirect(`tel:${phoneNumber}`);
      // ok: express_open_redirect
      res.redirect("tel:" + phoneNumber);

      // ok: AIK_ts_express_open_redirect
      res.redirect("mailto:" + phoneNumber);

      // ok: AIK_ts_express_open_redirect
      res.redirect(`mailto:${phoneNumber}`);
  }
}

function some(request, res, any) {
    const finalUrl = new URL(redirect, request.url).toString();
    // ruleid: express_open_redirect
    res.redirect(finalUrl, {
        headers: refreshedHeaders,
    });
    // ok: express_open_redirect
    res.redirect(new URL(`/verify-email`, request.url), {
        headers,
    });
    // ok: express_open_redirect
    res.redirect(new URL("/", request.url), {
        headers,
    });
    // ok: express_open_redirect
    res.redirect(
        `https://erxes-docs.s3-us-west-2.amazonaws.com/templates/${request.url}`);
    const newUrl = "https://erxes-docs.s3-us-west-2.amazonaws.com/templates/";
    // ok: express_open_redirect
    res.redirect(
        `${newUrl}/${request.url}`);
    // ok: express_open_redirect
    res.redirect(
        "https://erxes-docs.s3-us-west-2.amazonaws.com/templates/" + request.url);
    // ok: express_open_redirect
    res.redirect(
        'https://erxes-docs.s3-us-west-2.amazonaws.com/templates/' + request.url);
    // ok: express_open_redirect
    res.redirect(
        'https://erxes-docs.s3-us-west-2.amazonaws.com/templates/' + request.url + "addition");
    // ruleid: express_open_redirect
    res.redirect(`/${request.url}`);
    // ruleid: express_open_redirect
    res.redirect(`${request.url}`);
    // ok: express_open_redirect
    res.redirect(`/v2${request.url}`);
    // ok: express_open_redirect
    res.redirect(`/v2${not_tainted}${request.url}`);
    // ok: express_open_redirect
    res.redirect(`/v2${not_tainted}/path/${not_tainted2}${request.url}`);
    // ok: express_open_redirect
    res.redirect("/v2" + request.url);
    // ok: express_open_redirect
    res.redirect('/v2' + request.url);
    // ok: express_open_redirect
    res.redirect("/v2" + not_tainted + "path" + request.url);
    // ok: express_open_redirect
    res.redirect("/v2" + not_tainted + "/path/" + not_tainted2 + "path" + request.url);
    const defaultRedirectUrl = `${Monoconfig.appBaseUrl}/app/${request.company.id}/company/accounting`;
    // ok: express_open_redirect
    res.redirect(defaultRedirectUrl);

    const respUrl = new URL("/login", request.url);
    // ok: express_open_redirect
    res.redirect(respUrl);
    // ok: express_open_redirect
    res.redirect(new URL("/login", request.nextUrl.toString()));
    // ruleid: express_open_redirect
    const response = updatedUrl ? res.redirect(request.nextUrl) : res.next();
    const redirectUrl = new URL("https://foobar.dev/");
    redirectUrl.search = request.nextUrl.search;
    redirectUrl.searchParams.set("prompt", splat);
    redirectUrl.searchParams.set("autosubmit", "true");
    // ruleid: express_open_redirect
    return res.redirect(redirectUrl, {status: 301});
}