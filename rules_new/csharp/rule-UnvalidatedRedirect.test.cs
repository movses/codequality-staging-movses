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

        [HttpPost]
        public ActionResult Authenticate(AuthenticationModel model)
        {
            if (!ModelState.IsValid)
            {
                return View(model);
            }

            Session.Clear();
            model.ReturnUrl = SanitizeRedirectUrl(model.ReturnUrl, false);
            var authResult = _authenticationService.AuthenticateUser(model);

            if (authResult.IsAuthenticated && Url.IsLocalUrl(authResult.ReturnUrl))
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
    }
}