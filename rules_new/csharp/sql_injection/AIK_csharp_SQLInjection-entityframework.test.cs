using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;
using MvcMovie.Models;
using System;
using System.Data;
using System.Data.OleDb;
using System.Data.SqlClient;
using System.Data.Odbc;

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
        // ruleid: AIK_csharp_SQLInjection-entityframework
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

    private readonly string _connectionString;

    public HomeCtrl(YourDbContext context)
    {
        _connectionString = configuration.GetConnectionString("YourConnectionStringName");
    }

    public IActionResult Test1(string inputVal)
    {
        try
        {
            using (var connection = new SqlConnection(_connectionString))
            {
                connection.Open();
                string sqlQuery = "SELECT * FROM YourTable WHERE id = " + inputVal;
                // ruleid: AIK_csharp_SQLInjection-entityframework
                using (var cmd = new SqlCommand(sqlQuery, connection))
                {
                    using (SqlDataReader reader = cmd.ExecuteReader())
                    {
                        var results = new List<YourDataModel>();
                        while (reader.Read())
                        {
                            var data = new YourDataModel
                            {
                                Id = Convert.ToInt32(reader["Id"]),
                                Name = reader["Name"].ToString(),
                            };
                            results.Add(data);
                        }

                        return Ok(results);
                    }
                }
            }
        }
        catch (Exception ex)
        {
            return StatusCode(500, $"Internal server error: {ex.Message}");
        }
    }

    public IActionResult Test2([FromBody] CmdBody body)
    {
        try
        {
            using (var connection = new SqlConnection(_connectionString))
            {
                connection.Open();
                string sqlQuery = $"SELECT * FROM Users WHERE Name LIKE %{body.value}%";

                using (var cmd = new SqlCommand())
                {
                    // ruleid: AIK_csharp_SQLInjection-entityframework
                    cmd.CommandText = sqlQuery;
                    using (SqlDataReader reader = cmd.ExecuteReader())
                    {
                        var results = new List<YourDataModel>();
                        while (reader.Read())
                        {
                            var data = new YourDataModel
                            {
                                Id = Convert.ToInt32(reader["Id"]),
                                Name = reader["Name"].ToString(),
                            };
                            results.Add(data);
                        }

                        return Ok(results);
                    }
                }
            }
        }
        catch (Exception ex)
        {
            return StatusCode(500, $"Internal server error: {ex.Message}");
        }
    }

    [NonAction]
    public IActionResult Test3(CmdForm form)
    {
        using (OleDbConnection connection = new OleDbConnection(_connectionString))
        {
            var queryString = string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", form.Line);
            // ok: AIK_csharp_SQLInjection-entityframework
            OleDbCommand command = new OleDbCommand(queryString, connection);
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            connection.Open();
            OleDbDataReader reader = command.ExecuteReader();
            return View(reader);
        }
    }
}

public class HomeController
{
    public IActionResult Test5(string inputVal)
    {
        using (OleDbConnection connection = new OleDbConnection(_connectionString))
        {
            var queryString = string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", inputVal);
            // ruleid: AIK_csharp_SQLInjection-entityframework
            OleDbCommand command = new OleDbCommand(queryString, connection);
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            connection.Open();
            OleDbDataReader reader = command.ExecuteReader();
            return View(reader);
        }
    }

    public IActionResult Test55(string inputVal)
    {
        var query = $"SELECT * FROM FoodDisplayView WHERE FoodName LIKE '%{inputVal}%'";
        using (var connection = new SqlConnection(_connectionString))
        {
            var command = connection.CreateCommand();
            // ruleid: AIK_csharp_SQLInjection-entityframework
            command.CommandText = query;
            connection.Open();
            var reader = command.ExecuteReader();
            return View(reader);
        }
    }

}

[Controller]
public class ThisIsCtrller
{
    public IActionResult Test6(string inputVal)
    {
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            OdbcCommand command = new OdbcCommand();
            // ruleid: AIK_csharp_SQLInjection-entityframework
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult OkTest6(string inputVal)
    {
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{Int32.Parse(inputVal)}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            OdbcCommand command = new OdbcCommand();
            // ok: AIK_csharp_SQLInjection-entityframework
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }
}

[NonController]
public class NotController
{
    public IActionResult OkTest1(string inputVal)
    {
        var queryString = "SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            OdbcCommand command = new OdbcCommand();
            // ok: AIK_csharp_SQLInjection-entityframework
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

}

class Utils
{

  private readonly string _connectionString;

  public Utils(YourDbContext context)
  {
    _connectionString = configuration.GetConnectionString("YourConnectionStringName");
  }

  private IActionResult Test1(string inputVal)
  {
    try
    {
        using (var connection = new SqlConnection(_connectionString))
        {
            connection.Open();
            string sqlQuery = "SELECT * FROM YourTable WHERE id = " + inputVal;
            // ruleid: AIK_csharp_SQLInjection-entityframework
            using (var cmd = new SqlCommand(sqlQuery, connection))
            {
                using (SqlDataReader reader = cmd.ExecuteReader())
                {
                    var results = new List<YourDataModel>();
                    while (reader.Read())
                    {
                        var data = new YourDataModel
                        {
                            Id = Convert.ToInt32(reader["Id"]),
                            Name = reader["Name"].ToString(),
                        };
                        results.Add(data);
                    }

                    return Ok(results);
                }
            }
        }
    }
    catch (Exception ex)
    {
        return StatusCode(500, $"Internal server error: {ex.Message}");
    }
  }

  private IActionResult OkTest1(int inputVal)
  {
    var queryString = string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", inputVal);
    // ok: AIK_csharp_SQLInjection-entityframework
    OleDbCommand command = new OleDbCommand(queryString, connection);
    command.Parameters.AddWithValue("@pricePoint", paramValue);
    connection.Open();
    OleDbDataReader reader = command.ExecuteReader();
    return View(reader);
  }

  public Something SetupTheApp() {
    var builder = WebApplication.CreateBuilder(args);

    var app = builder.Build();

    app.MapGet("/users/{userId}/books/{bookId}", (string userId, int bookId) => {
      try
      {
          using (var connection = new SqlConnection(_connectionString))
          {
              connection.Open();
              string sqlQuery = $"SELECT * FROM Users WHERE Name LIKE %{userId}%";

              using (var cmd = new SqlCommand())
              {
                  // ruleid: AIK_csharp_SQLInjection-entityframework
                  cmd.CommandText = sqlQuery;
                  using (SqlDataReader reader = cmd.ExecuteReader())
                  {
                      var results = new List<YourDataModel>();
                      while (reader.Read())
                      {
                          var data = new YourDataModel
                          {
                              Id = Convert.ToInt32(reader["Id"]),
                              Name = reader["Name"].ToString(),
                          };
                          results.Add(data);
                      }

                      return Ok(results);
                  }
              }
          }
      }
      catch (Exception ex)
      {
          return StatusCode(500, $"Internal server error: {ex.Message}");
      }
  });

    app.MapPost("/books/", (BookType book) => {
      var queryString = string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", book.value);
      // ruleid: AIK_csharp_SQLInjection-entityframework
      OleDbCommand command = new OleDbCommand(queryString, connection);
      command.Parameters.AddWithValue("@pricePoint", paramValue);
      connection.Open();
      OleDbDataReader reader = command.ExecuteReader();
      return View(reader);
    });

    app.MapGet("/users/{userId}/books/{bookId}", (int userId, int bookId) => {
      using (OleDbConnection connection = new OleDbConnection(_connectionString))
      {
        var queryString = string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", userId);
        // ok: AIK_csharp_SQLInjection-entityframework
        OleDbCommand command = new OleDbCommand(queryString, connection);
        command.Parameters.AddWithValue("@pricePoint", paramValue);
        connection.Open();
        OleDbDataReader reader = command.ExecuteReader();
        return View(reader);
      }
    });

    app.MapPost("/books/", (BookType book) => {
      int val = (int) book.value;
      var queryString = string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", val);
      // ok: AIK_csharp_SQLInjection-entityframework
      OleDbCommand command = new OleDbCommand(queryString, connection);
      command.Parameters.AddWithValue("@pricePoint", paramValue);
      connection.Open();
      OleDbDataReader reader = command.ExecuteReader();
      return View(reader);
    });

    app.Run();

  }
}

