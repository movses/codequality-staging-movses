import { NextRequest, NextResponse, userAgent } from "next/server";
import { authMiddleware } from "next-firebase-auth-edge";
import { refreshCredentials } from "next-firebase-auth-edge/lib/next/cookies";
import { AuthMiddlewareOptions } from "next-firebase-auth-edge/lib/next/middleware";
import "server-only";
import { Metadata } from "next";
import { safeEdgeLogging } from "./lib/observability/edge-logging";
import { serverConfig } from "./middlewareConfig";
import { emailVerified } from "./utils/emailVerified";
import { detectLocaleFromRequest } from "./utils/localeUtils";
import { trace } from "@opentelemetry/api";
const PRIVATE_PATHS_TO_REDIRECT: string[] = [
  "/sso/featurebase",
  "/sso/foobar-launched",
  "/settings",
  "/internal",
  "/dashboard",
];
const PRIVATE_PATHS: string[] = ["/getting-started", "/verify-email", "/sso/reauth", "/auth/post-login"];
const ONLY_PUBLIC_PATHS: string[] = ["/signup", "/login", "/password-reset"];
const getAuthMiddleware = (request: NextRequest) => {
  return authMiddleware(request, {
    handleValidToken: async ({ decodedToken }, headers) => {
      try {
        // Handle credential refresh FIRST, before any auth checks
        const searchParams = new URLSearchParams(request.nextUrl.search);
        if (searchParams.get("should-refresh-credentials") === "1") {
          try {
            searchParams.delete("should-refresh-credentials");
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
              // Use the redirect URL if available, otherwise use the new URL
              const finalUrl = redirectUrl || newUrl;
              // ruleid: AIK_ts_express_open_redirect
              return NextResponse.redirect(finalUrl, {
                headers: refreshedHeaders,
              });
            });
          } catch (error) {
            safeEdgeLogging.error("MIDDLEWARE: Error refreshing credentials for user. Returning quietly to the user.", {
              error,
            });
            return NextResponse.next({
              request: {
                headers,
              },
            });
          }
        }
        if (
          !emailVerified(decodedToken) &&
          !request.url.includes("verify-email") &&
          !request.url.includes("auth/action")
        ) {
              // ruleid: AIK_ts_express_open_redirect
          return NextResponse.redirect(new URL("/verify-email", request.url), {
            headers,
          });
        }
        if (request.nextUrl.pathname.includes("verify-email") && emailVerified(decodedToken)) {
              // ruleid: AIK_ts_express_open_redirect
          return NextResponse.redirect(new URL("/", request.url), {
            headers,
          });
        }
        if (ONLY_PUBLIC_PATHS.includes(request.nextUrl.pathname)) {
              // ruleid: AIK_ts_express_open_redirect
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
        safeEdgeLogging.error("MIDDLEWARE: Error in handleValidToken. We are returning quietly to the user.", {
          error,
        });
        return NextResponse.next({
          request: {
            headers,
          },
        });
      }
    },
    handleInvalidToken: async () => {
      try {
        let updatedUrl = false;
        if (request.nextUrl.searchParams.has("should-refresh-credentials")) {
          request.nextUrl.searchParams.delete("should-refresh-credentials");
          updatedUrl = true;
        }
        if (PRIVATE_PATHS_TO_REDIRECT.some((path) => request.nextUrl.pathname.startsWith(path))) {
          const respUrl = new URL("/login", request.url);
          respUrl.searchParams.set("redirect", request.nextUrl.toString());
              // ruleid: AIK_ts_express_open_redirect
          return NextResponse.redirect(respUrl);
        }
        if (PRIVATE_PATHS.includes(request.nextUrl.pathname)) {
              // ruleid: AIK_ts_express_open_redirect
          return NextResponse.redirect(new URL("/login", request.nextUrl.toString()));
        }
        if (
          request.nextUrl.pathname === "/" &&
          request.nextUrl.searchParams.has("promptKey") &&
          request.nextUrl.searchParams.get("autosubmit") === "true"
        ) {
          const signupUrl = new URL("/signup", request.url);
          signupUrl.searchParams.set("redirect", request.nextUrl.toString());
              // ruleid: AIK_ts_express_open_redirect
          return NextResponse.redirect(signupUrl);
        }
              // ruleid: AIK_ts_express_open_redirect
        const response = updatedUrl ? NextResponse.redirect(request.nextUrl) : NextResponse.next();
        return response;
      } catch (error) {
        safeEdgeLogging.error("MIDDLEWARE: Error in handleInvalidToken. We are returning quietly to the user.", {
          error,
        });
        return NextResponse.next();
      }
    },
    handleError: async (error) => {
      safeEdgeLogging.warn(
        "MIDDLEWARE: Error when handling token request. This could happen for a legitimate reason, like invalid token, however warning for now.",
        { error },
      );
      return NextResponse.next();
    },
    ...commonOptions,
  });
};
export async function middleware(request: NextRequest) {
  if (!serverConfig.serviceAccount?.privateKey) {
    throw new Error("READONLY_FIRESTORE_PRIVATE_KEY is not set");
  }
  if (!serverConfig.cookieSignatureKeys || serverConfig.cookieSignatureKeys.length === 0) {
    throw new Error("Cookie signature keys are not set");
  }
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
    const detectedLocale = detectLocaleFromRequest(request);
    const authResponse = await getAuthMiddleware(request);
    // Only set cookie if we detected a new locale from headers (not from existing cookie)
    const existingCookieLocale = request.cookies.get("NEXT_LOCALE")?.value;
    if (detectedLocale !== null && detectedLocale !== existingCookieLocale) {
      authResponse.cookies.set("NEXT_LOCALE", detectedLocale, {
        path: "/",
        maxAge: 60 * 60 * 24 * 365,
        sameSite: "lax",
      });
    }
    // Detect browser engine and set header
    const engineName = userAgent(request).engine?.name || "unknown";
    authResponse.headers.set("x-browser-engine", engineName);
    const current = trace.getActiveSpan();
    // set server-timing header to correlate frontend traces with backend trace ID
    if (current) {
      const spanContext = current.spanContext();
      var sampled = (spanContext.traceFlags & 0x01) === 1 ? "01" : "00";
      authResponse.headers.set(
        "server-timing",
        `traceparent;desc="00-${spanContext.traceId}-${spanContext.spanId}-${sampled}"`,
      );
    }
    return authResponse;
  } catch (error) {
    safeEdgeLogging.error("Middleware error", { error });
    return NextResponse.next();
  }
}