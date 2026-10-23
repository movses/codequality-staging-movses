using System;
using System.Web;
using System.Web.Mvc;
using DifferentNamespace.Models;
using DifferentNamespace.Services;

namespace DifferentNamespace.Controllers
{
    public class UserController : Controller
    {
        private readonly IAuthenticationService _authenticationService;

        public UserController(IAuthenticationService authenticationService)
        {
            _authenticationService = authenticationService;
        }

         [HttpGet]
        public ActionResult UnsafeRedirect(string returnUrl)
        {
            group.MapGet("/redirect", (string url) =>
            {
                // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                Results.Redirect(Request["id"]);
                // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                Results.Redirect(Request.Body);
                // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                Results.Redirect(Request.QueryString["id"]);
                // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                Results.Redirect(Request.Form["id"]);
                // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                Results.Redirect(Request.Params["id"]);
                // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                Results.Redirect(Request.Query["id"]);
                // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                Results.Redirect(Request.Headers["id"]);
                // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                Results.Redirect(Request.Cookies["id"]);
                // ok: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                Results.Redirect(Request.Harmless["id"]);
                // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                return Results.Redirect(url);
            });
            // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
            return Redirect(returnUrl);
        }

        [HttpGet]
        public ActionResult UnsafeRedirect(string returnUrl)
        {
            // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
            return (url.IsLocalUrl(returnUrl)) ? Nothing(returnUrl) : Redirect(returnUrl);
        }


        [HttpGet]
        public ActionResult UnsafeRedirect(string returnUrl)
        {
            // ok: AIK_csharp_endpoint_rule_UnvalidatedRedirect
            return (url.IsLocalUrl(returnUrl)) ? Redirect(returnUrl) : RedirectToAction("home");
        }


        [HttpGet]
        public ActionResult UnsafeRedirect(string returnUrl)
        {
            // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
            return Redirect(returnUrl);
        }

        [HttpGet]
        public ActionResult SafeRedirect2(string returnUrl)
        {
            // todook: AIK_csharp_endpoint_rule_UnvalidatedRedirect
            return Redirect(Url.Action("asd") + returnUrl);
        }

        [HttpGet]
        public ActionResult SafeRedirect3(string returnUrl)
        {
            // ok: AIK_csharp_endpoint_rule_UnvalidatedRedirect
            return Redirect(Url.Action(returnUrl));
        }

        [HttpPut]
        public ActionResult AuthenticateViaPut(AuthenticationModel model)
        {
            if (!ModelState.IsValid)
            {
                return View(model);
            }

            Session.Clear();
            var authResult = _authenticationService.AuthenticateUser(model);

            if (Url.IsLocalUrl(model.ReturnUrl))
            {
                // ok: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                return Redirect(model.ReturnUrl); // AIKIDO
            }
            else if (authResult.IsAuthenticated)
            {
                return RedirectToAction("Dashboard", "Main");
            }
            else
            {
                model.ErrorMessage = authResult.ErrorMessage;
                ModelState.AddModelError("", authResult.ErrorMessage);
                return View(model);
            }
        }

        [HttpPost]
        public ActionResult Authenticate(AuthenticationModel model)
        {
            if (!ModelState.IsValid)
            {
                return View(model);
            }

            Session.Clear();
            var authResult = _authenticationService.AuthenticateUser(model);

            if (authResult.IsAuthenticated && Url.IsLocalUrl(model.ReturnUrl))
            {
                // ok: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                return Redirect(authResult.ReturnUrl); // AIKIDO
            }
            else if (authResult.IsAuthenticated)
            {
                return RedirectToAction("Dashboard", "Main");
            }
            else
            {
                model.ErrorMessage = authResult.ErrorMessage;
                ModelState.AddModelError("", authResult.ErrorMessage);
                return View(model);
            }
        }

        [HttpGet]
        public ActionResult SafeRedirect(string returnUrl)
        {
            // ok: AIK_csharp_endpoint_rule_UnvalidatedRedirect
            return Redirect(Url.IsLocalUrl(returnUrl) ? returnUrl : "/error");
        }

        [HttpGet]
        public ActionResult SafeRedirect(string returnUrl)
        {
            // ok: AIK_csharp_endpoint_rule_UnvalidatedRedirect
            return Redirect(IsLocalUrl(returnUrl) ? returnUrl : "/error");
        }
    }
}

public static class MinimalApiRedirects
{
    public static void Map(WebApplication app)
    {
        // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
        app.MapGet("/expr", (string url) => Results.Redirect(url));

        // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
        app.MapPost("/async-expr", async (string url) => Results.Redirect(url));

        // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
        app.MapGet("/query-expr", (HttpRequest request) => Results.Redirect(request.Query["next"]));

        // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
        app.MapPut("/typed", (string url) => TypedResults.Redirect(url));

        // ruleid: AIK_csharp_endpoint_rule_UnvalidatedRedirect
        app.MapDelete("/permanent", (string url) => Results.Redirect(url, permanent: true));

        // ok: AIK_csharp_endpoint_rule_UnvalidatedRedirect
        app.MapGet("/home", (string url) => Results.Redirect("/home"));

        // ok: AIK_csharp_endpoint_rule_UnvalidatedRedirect
        app.MapGet("/local", (string url) => Results.LocalRedirect(url));

        app.MapGet("/checked", (string url) =>
        {
            if (url.IsLocalUrl())
            {
                // ok: AIK_csharp_endpoint_rule_UnvalidatedRedirect
                return Results.Redirect(url);
            }

            return Results.Redirect("/");
        });
    }
}