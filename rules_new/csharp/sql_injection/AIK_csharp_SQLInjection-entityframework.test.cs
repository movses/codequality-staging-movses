using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;
using MvcMovie.Models;

namespace MvcMovie.Controllers;

public class HomeCtrl : Controller
{

    private readonly YourDbContext _context;

    public HomeCtrl(YourDbContext context)
    {
        _context = context;
    }

    public IActionResult Test1(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test2([FromBody] CmdBody body)
    {
        // ruleid: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{body.value}%").ToList();
        return View(users);
    }

    public IActionResult OkTest1([FromServices] CmdService service)
    {
        // ok: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{service.value}%").ToList();
        return View(users);
    }

    [NonAction]
    public IActionResult Test3(CmdForm form)
    {
        // ok: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw(string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", form.Line)).ToList();
        return View(users);
    }

}

public class HomeController
{
    public IActionResult Test5(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

}

[Controller]
public class ThisIsCtrller
{
    public IActionResult Test6(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{inputVal}%").ToList();
        return View();
    }

    private IActionResult _doSmth(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw(string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", inputVal)).ToList();
        return View();
    }

}

[NonController]
public class NotController
{
    public IActionResult OkTest1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

}

public class ApiConroller : ControllerBase
{
    public IActionResult Test7(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw(string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", inputVal)).ToList();
        return View(users);
    }
    public IActionResult Test8(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{inputVal}%").ToList();
        return View(users);
    }
    private Task<bool> runCmd(HttpContext httpContext)
    {
        var name = httpContext.Request.Query["name"].ToString();
        // ruleid: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + name + "%").ToList();
        return true;
    }

    private Task<bool> test9(AppContext ctx)
    {
        var name = ctx.HttpContext.Request.Query["name"].ToString();
        // ruleid: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw(string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", name)).ToList();
        return true;
    }

    public IActionResult Test10(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{inputVal}%").ToList();
        return View();
    }

    public IActionResult OkTest4(string inputVal)
    {
        int val = calcInt(inputVal);
        // ok: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{val}%").ToList();
        return View();
    }

    public IActionResult OkTest3(int inputVal)
    {
        // ok: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{inputVal}%").ToList();
        return View();
    }

    private string somethingElse(string val)
    {
        // ok: AIK_csharp_SQLInjection-entityframework
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + val + "%").ToList();
        return View();
    }

}
