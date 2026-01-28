using FooBar.Metrics.Projection.Common;
using FooBar.Metrics.Projection.Common.Storage;
using Microsoft.AspNetCore.Mvc;

// VULNERABLE CODE - No authorization checks in place
// ruleid: AIK_csharp_other_AuthorizationBypass
public class HomeController : Controller
{
    public IActionResult Index()
    {
        // Sensitive data or functionality accessible to anyone
        return View();
    }
}

// SECURE CODE - Authorize attribute applied to controller or action
// ok: AIK_csharp_other_AuthorizationBypass
[Authorize]
public class HomeController : Controller
{
    public IActionResult Index()
    {
        // Only accessible to authenticated users
        return View();
    }
}

// SECURE CODE - Authorize attribute with role-based access control
// ok: AIK_csharp_other_AuthorizationBypass
[Authorize(Roles = "Administrators")]
public class AdminController : Controller
{
    public IActionResult ManageUsers()
    {
        // Only accessible to users with the "Administrators" role
        return View();
    }
}