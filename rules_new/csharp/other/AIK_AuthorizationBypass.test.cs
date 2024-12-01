using System.Web.Mvc;

namespace MvcMovie.Controllers;

// ruleid: AIK_csharp_other_AuthorizationBypass
public class HomeCtrl : Controller
{

    private readonly YourDbContext _context;

    public HomeCtrl(YourDbContext context)
    {
        _context = context;
    }

    public IActionResult Test1(string inputVal)
    {
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }


}

// ok: AIK_csharp_other_AuthorizationBypass
[Authorize(Roles = BusUsers.ADMIN_ROLES), AuthCheckMvc]
public class AdminController : Controller
{
    // GET: Admin
    public ActionResult Index()
    {
        return View();
    }
}

// ok: AIK_csharp_other_AuthorizationBypass
[Authorize(Roles = BusUsers.ADMIN_ROLES)]
public class AdminController : Controller
{
    // GET: Admin
    public ActionResult Index()
    {
        return View();
    }
}

// ok: AIK_csharp_other_AuthorizationBypass
[Authorize]
public class AdminController : Controller
{
    // GET: Admin
    public ActionResult Index()
    {
        return View();
    }
}
