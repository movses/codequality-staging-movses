import { NextRequest, NextResponse, userAgent } from "next/server";

function callBrokerClick(res, phoneNumber) {
  if (phoneNumber) {
      // ok: AIK_ts_express_open_redirect
      res.redirect(`tel:${phoneNumber}`);
      // ok: AIK_ts_express_open_redirect
      res.redirect("tel:" + phoneNumber);

      // ok: AIK_ts_express_open_redirect
      res.redirect("mailto:" + phoneNumber);

      // ok: AIK_ts_express_open_redirect
      res.redirect(`mailto:${phoneNumber}`);
  }
}

const getAuthMiddleware = (request: NextRequest) => {
  return authMiddleware(request, {
    handleValidToken: async ({ decodedToken }, headers) => {
      try {
        const searchParams = new URLSearchParams(request.nextUrl.search);
        if (searchParams.get("should-refresh-credentials") === "1") {
          try {
            let redirectUrl: string | null = null;
            if (searchParams.get("redirect")) {
              const redirect = searchParams.get("redirect");
              searchParams.delete("redirect");
              // Create a new URL for the redirect
              redirectUrl = new URL(redirect!, request.url).toString();
            }
            const newUrl = new URL(request.url);
            newUrl.search = searchParams.toString();
            return refreshCredentials(request, commonOptions, ({ headers: refreshedHeaders }) => {
              const finalUrl = redirectUrl || newUrl;
              // ruleid: AIK_ts_express_open_redirect
              return NextResponse.redirect(finalUrl, {
                headers: refreshedHeaders,
              });
            });
          } catch (error) {
          }
        }
        if (
          !request.url.includes("auth/action")
        ) {
          // ok: AIK_ts_express_open_redirect
          return NextResponse.redirect(new URL(`/verify-email`, request.url), {
            headers,
          });
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
          // ok: AIK_ts_express_open_redirect
          return NextResponse.redirect(new URL("/", request.url), {
            headers,
          });
        }
        return NextResponse.next({
          request: {
            headers,
          },
        });
      } catch (error) {
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect(
                `https://erxes-docs.s3-us-west-2.amazonaws.com/templates/${request.url}`);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            const newUrl = "https://erxes-docs.s3-us-west-2.amazonaws.com/templates/";
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect(
                `${newUrl}/${request.url}`);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect(
                "https://erxes-docs.s3-us-west-2.amazonaws.com/templates/" + request.url);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect(
                'https://erxes-docs.s3-us-west-2.amazonaws.com/templates/' + request.url);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect(
                'https://erxes-docs.s3-us-west-2.amazonaws.com/templates/' + request.url + "addition");
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ruleid: AIK_ts_express_open_redirect
            return NextResponse.redirect(`/${request.url}`);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ruleid: AIK_ts_express_open_redirect
            return NextResponse.redirect(`${request.url}`);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect(`/v2${request.url}`);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect(`/v2${not_tainted}${request.url}`);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect(`/v2${not_tainted}/path/${not_tainted2}${request.url}`);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect("/v2" + request.url);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect('/v2' + request.url);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect("/v2" + not_tainted + "path" + request.url);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect("/v2" + not_tainted + "/path/" + not_tainted2 + "path" + request.url);
        }
        if (request.nextUrl.pathname.includes("verify-email")) {
            const defaultRedirectUrl = `${Monoconfig.appBaseUrl}/app/${request.company.id}/company/accounting`;
            // ok: AIK_ts_express_open_redirect
            return NextResponse.redirect(defaultRedirectUrl);
        }
      }
    },
    handleInvalidToken: async () => {
      try {
        if (request.nextUrl.pathname.startsWith(path)) {
          const respUrl = new URL("/login", request.url);
          respUrl.searchParams.set("redirect", request.nextUrl.toString());
          // ok: AIK_ts_express_open_redirect
          return NextResponse.redirect(respUrl);
        }
        if (PRIVATE_PATHS.includes(request.nextUrl.pathname)) {
          // ok: AIK_ts_express_open_redirect
          return NextResponse.redirect(new URL("/login", request.nextUrl.toString()));
        }
        // ruleid: AIK_ts_express_open_redirect
        const response = updatedUrl ? NextResponse.redirect(request.nextUrl) : NextResponse.next();
        return response;
      } catch (error) {
      }
    }
  });
};
export async function middleware(request: NextRequest) {
  try {
    if (request.nextUrl.hostname === "generate.new") {
      const splat = request.nextUrl.pathname.slice(1);
      const redirectUrl = new URL("https://foobar.dev/");
      redirectUrl.search = request.nextUrl.search;
      redirectUrl.searchParams.set("prompt", splat);
      redirectUrl.searchParams.set("autosubmit", "true");
      // ruleid: AIK_ts_express_open_redirect
      return NextResponse.redirect(redirectUrl, { status: 301 });
    }
    return;
  } catch (error) {
  }
}