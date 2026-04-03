using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Http;
using System;

namespace SastUnitTests.Samples
{
    public static class CookieOptionsSamples
    {

        public static void MapVulnerableCookieRoute(RouteGroupBuilder group)
        {
            group.MapPost("/set-session", (HttpContext context, string sessionId) =>
            {
                context.Response.Cookies.Append("session_id", sessionId, new CookieOptions
                {
                    // ruleid: AIK_csharp-cookie-security
                    HttpOnly = false,
                    // ruleid: AIK_csharp-cookie-security
                    Secure = false,
                    // ruleid: AIK_csharp-cookie-security
                    SameSite = SameSiteMode.None,
                    // ruleid: AIK_csharp-cookie-security
                    Expires = DateTimeOffset.UtcNow.AddYears(1)
                });

                return Results.Ok(new { message = "Session set" });
            });
        }

        public static void Bad_HttpOnlyFalse_Assignment(HttpResponse response)
        {
            CookieOptions opt = new CookieOptions();
            // ruleid: AIK_csharp-cookie-security
            opt.HttpOnly = false;
            // ok: AIK_csharp-cookie-security
            opt.Secure = true;
            // ok: AIK_csharp-cookie-security
            opt.SameSite = SameSiteMode.Lax;
            // ruleid: AIK_csharp-cookie-security
            opt.Expires = DateTimeOffset.UtcNow.AddDays(365);

            response.Cookies.Append("session", "value", opt);
        }

        public static void Bad_SecureFalse_Initializer(HttpResponse response)
        {
            var opt = new CookieOptions
            {
                // ok: AIK_csharp-cookie-security
                HttpOnly = true,
                // ruleid: AIK_csharp-cookie-security
                Secure = false,
                // ok: AIK_csharp-cookie-security
                SameSite = SameSiteMode.Lax,
                // ruleid: AIK_csharp-cookie-security
                Expires = new DateTimeOffset(DateTime.Now.AddMoths(12))
            };

            response.Cookies.Append("session", "value", opt);
        }

        public static void Bad_SameSiteNone_WithoutSecure(HttpResponse response)
        {
            var opt = new CookieOptions();
            // ok: AIK_csharp-cookie-security
            opt.HttpOnly = true;
            // ruleid: AIK_csharp-cookie-security
            opt.Secure = false;
            // ruleid: AIK_csharp-cookie-security
            opt.SameSite = SameSiteMode.None;

            response.Cookies.Append("session", "value", opt);
        }

        public static void Bad_PersistentSessionCookie(HttpResponse response)
        {
            var opt = new CookieOptions
            {
                // ok: AIK_csharp-cookie-security
                HttpOnly = true,
                // ok: AIK_csharp-cookie-security
                Secure = true,
                // ok: AIK_csharp-cookie-security
                SameSite = SameSiteMode.Lax,
                // ruleid: AIK_csharp-cookie-security
                Expires = DateTimeOffset.UtcNow.AddYears(5),
                Path = "/"
            };

            response.Cookies.Append("session", "value", opt);
        }

        public static void Bad_SensitiveCookie_NotHttpOnly(HttpResponse response)
        {
            var opt = new CookieOptions
            {
                // ruleid: AIK_csharp-cookie-security
                HttpOnly = false,
                // ok: AIK_csharp-cookie-security
                Secure = true,
                // ok: AIK_csharp-cookie-security
                SameSite = SameSiteMode.Lax,
                Path = "/"
            };

            response.Cookies.Append("auth_token", "value", opt);
        }

        public static void Good_HostOnly_SessionCookie(HttpResponse response)
        {
            var opt = new CookieOptions
            {
                // ok: AIK_csharp-cookie-security
                HttpOnly = true,
                // ok: AIK_csharp-cookie-security
                Secure = true,
                // ok: AIK_csharp-cookie-security
                SameSite = SameSiteMode.Lax,
                Path = "/"
            };

            response.Cookies.Append("session", "value", opt);
        }

        public static void Good___Host_PrefixedCookie(HttpResponse response)
        {
            var opt = new CookieOptions
            {
                // ok: AIK_csharp-cookie-security
                HttpOnly = true,
                // ok: AIK_csharp-cookie-security
                Secure = true,
                // ok: AIK_csharp-cookie-security
                SameSite = SameSiteMode.Lax,
                Path = "/"
            };

            response.Cookies.Append("__Host-session", "value", opt);
        }

        public static void Good_NarrowPath_AppScoped(HttpResponse response)
        {
            var opt = new CookieOptions
            {
                // ok: AIK_csharp-cookie-security
                HttpOnly = true,
                // ok: AIK_csharp-cookie-security
                Secure = true,
                // ok: AIK_csharp-cookie-security
                SameSite = SameSiteMode.Lax,
                Path = "/app"
            };

            response.Cookies.Append("app_session", "value", opt);
        }

        public static void CrossSiteCookie_SameSiteNone_Secure(HttpResponse response)
        {
            var opt = new CookieOptions();
            // ok: AIK_csharp-cookie-security
            opt.HttpOnly = true;
            // ok: AIK_csharp-cookie-security
            opt.Secure = true;
            // ruleid: AIK_csharp-cookie-security
            opt.SameSite = SameSiteMode.None;
            opt.Path = "/";

            response.Cookies.Append("sso_state", "value", opt);
        }

        public static void Good_SubdomainSharedCookie(HttpResponse response)
        {
            var opt = new CookieOptions
            {
                // ok: AIK_csharp-cookie-security
                HttpOnly = true,
                // ok: AIK_csharp-cookie-security
                Secure = true,
                // ok: AIK_csharp-cookie-security
                SameSite = SameSiteMode.Lax,
                Domain = ".example.com",
                Path = "/"
            };

            response.Cookies.Append("shared_session", "value", opt);
        }

        public static void Good_ShortLivedCookie(HttpResponse response)
        {
            var opt = new CookieOptions
            {
                // ok: AIK_csharp-cookie-security
                HttpOnly = true,
                // ok: AIK_csharp-cookie-security
                Secure = true,
                // ok: AIK_csharp-cookie-security
                SameSite = SameSiteMode.Lax,
                // ok: AIK_csharp-cookie-security
                MaxAge = TimeSpan.FromMinutes(10),
            };

            response.Cookies.Append("one_time", "value", opt);
        }


        public static void Good_DeleteCookie_WithMatchingScope(HttpResponse response)
        {
            var opt = new CookieOptions
            {
                // ok: AIK_csharp-cookie-security
                HttpOnly = true,
                // ok: AIK_csharp-cookie-security
                Secure = true,
                // ok: AIK_csharp-cookie-security
                SameSite = SameSiteMode.Lax,
                // ok: AIK_csharp-cookie-security
                Expires = new DateTimeOffset(DateTime.Now.AddDays(1))
            };

            response.Cookies.Delete("session", opt);
        }
    }
}
