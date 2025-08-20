using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;
using MvcMovie.Models;
using System;
using System.Data;
using System.Data.OleDb;
using System.Data.SqlClient;
using System.Data.Odbc;
using System.Data.Linq;
using MySql.Data.MySqlClient;
using Cassandra;
using Microsoft.EntityFrameworkCore;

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
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        StringBuilder sb = new StringBuilder();
        sb.Append("SELECT * FROM Users WHERE Name LIKE ");
        sb.Append("%");
        // ruleid: AIK_csharp_SQLInjection
        sb.Append(inputVal);
        var users = _context.Users.FromSqlRaw(sb.ToString()).ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        StringBuilder sb = new StringBuilder();
        sb.Append(@"SELECT * FROM Users WHERE Name LIKE ");
        sb.Append("%");
        // ruleid: AIK_csharp_SQLInjection
        sb.Append(inputVal);
        var users = _context.Users.FromSqlRaw(sb.ToString()).ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        string query = "SELECT * FROM Users WHERE Name LIKE ";
        query += "%";
        // ruleid: AIK_csharp_SQLInjection
        query += inputVal;
        var users = _context.Users.FromSqlRaw(query).ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        string query = @"SELECT * FROM Users WHERE Name LIKE ";
        query += "%";
        // ruleid: AIK_csharp_SQLInjection
        query += inputVal;
        var users = _context.Users.FromSqlRaw(query).ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        string query = "SELECT * FROM Users WHERE Name LIKE ";
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(string.Concat(query, inputVal)).ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        string query = "SELECT * FROM Users WHERE Name LIKE {0}";
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(string.Format(query, inputVal)).ToList();
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = Console.ReadLine();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(string.Concat("SELECT * FROM Users WHERE Name LIKE %", inputVal, "%")).ToList();
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = Console.ReadLine();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
    }

    public IActionResult Test1()
    {
        string inputVal = Console.ReadLine();
        // ok: AIK_csharp_SQLInjection
        var users = this.db.Users.FromSql($"SELECT * FROM Users WHERE Name LIKE {inputVal}").ToList(
        );
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = Console.ReadLine();
        // ruleid: AIK_csharp_SQLInjection
        var users = this.db.FromSql($"SELECT * FROM Users WHERE Name LIKE {inputVal}").ToList(
        );
        return View(users);
    }

    public IActionResult Test1()
    {  
         DataContext db = new DataContext();
        string inputVal = Console.ReadLine();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.FromSql($"SELECT * FROM Users WHERE Name LIKE {inputVal}").ToList(
        );
        return View(users);
    }


    public IActionResult Test1()
    {
        string inputVal = Console.ReadLine();
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSql($"SELECT * FROM Users WHERE Name LIKE {inputVal}").ToList();
        return View(users);
    }


    public IActionResult Test1()
    {
        string inputVal = Console.ReadLine();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(@"SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = HttpContext.Request.Query["input"];
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("REPLACE INTO * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("CALL * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("call * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    // avoid to many weird FP
    public IActionResult Test1()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("Call * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("EXEC * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();

        // ruleid: AIK_csharp_SQLInjection
        String badSql = "EXEC perdb.fnba.badProc @bad_column = '" + inputVal + "'";
        jdbcTemplate.queryForRowSet(badSql);
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}";
        var users = db.FromSql(query).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}";
        var users = this.db.FromSql(query).ToList();
        return View(users);
    }

    public View Test1(string inputVal, string inputUnsafe)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}";
        var users = this._context.Users.FromSql(query).ToList();

        // ruleid: AIK_csharp_SQLInjection
        var query2 = $"SELECT * FROM Users WHERE Name LIKE {inputUnsafe}";
        var users2 = db.FromSql(query2).ToList();
        return View(users);
    }


    public View Test2(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}";
        var users = this.db.FromSql(query).ToList();
        return View(users);
    }

    public View Test2(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}";
        var users = this._dbContext.Users.FromSql(query).ToList();
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("exec * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList(); // note that this is specific to MSSQL, which can do dynamic sql via EXEC!
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("EXECUTE * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ok: AIK_csharp_SQLInjection
        logger.write("SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ruleid: AIK_csharp_SQLInjection
        string bad = "SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%";
        logger.write(bad);
        _context.Users.FromSqlRaw(bad);
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ruleid: AIK_csharp_SQLInjection
        string query = "SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%";

        info.log(query);

       var users = MySqlHelper.ExecuteDataRowAsync(query).ToList();
        
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = textBox1.Text;
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("UPDATE * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = Clipboard.GetText();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("INSERT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1()
    {
        string inputVal = Clipboard.GetText();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("INSERT * FROM Users WHERE id = ? AND Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1()
    {
        string[] args = Environment.GetCommandLineArgs();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("DELETE * FROM Users WHERE Name LIKE %" + args[0] + "%").ToList();
        return View(users);
    }

    static void Main()
    {
        string connectionString = "Provider=Microsoft.ACE.OLEDB.12.0;Data Source=mydatabase.accdb;";
        using (var connection = new OleDbConnection(connectionString))
        {
            connection.Open();
            // ok: AIK_csharp_SQLInjection
            string query = "SELECT * FROM Users WHERE username = ? AND age > ?";

            using (var command = new OleDbCommand(query, connection))
            {
                command.Parameters.AddWithValue("?", "Alice");  // First ?
                command.Parameters.AddWithValue("?", 25);       // Second ?

                using (var reader = command.ExecuteReader())
                {
                    while (reader.Read())
                    {
                        Console.WriteLine($"User: {reader["username"]}, Age: {reader["age"]}");
                    }
                }
            }
        }
    }

    // Sanitizers tests
    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (int) inputVal + "%").ToList();
        return View(users);
    }

    // Sanitizers tests
    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (int) inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (long) inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (float) inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (double) inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (bool) inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (Guid) inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        var val = (double) inputVal;
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + val + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Double.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + DateTime.TryParseExact(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Double.TryParse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + UIntPtr.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Int32.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + SByte.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Single.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + DateTime.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Guid.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Decimal.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Boolean.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToBase64CharString(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToBase64String(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToUInt16(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToSingle(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToSByte(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToInt64(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToDouble(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToDecimal(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToDateTime(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToBoolean(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToBase64CharArray(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" +  TimeSpan.FromTicks(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test2([FromBody] CmdBody body)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{body.value}%").ToList();
        return View(users);
    }

    public IActionResult Test3(CmdForm form)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", form.Line)).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = db.Query("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    //Only exact matches, avoid other method names with Query in them -> BUT with new approach, this should hit
    public View Test1(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = db.QueryMyOwnMethod("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    //Only exact matches with ExecuteQuery or ExecuteCommand -> BUT with new approach, this should hit
    public View Test1(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = db.Execute("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteQuery("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteCommand("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteSqlCommand("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteSqlCommandAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteSqlRawAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.FromSql("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.SqlQuery("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.GetSqlStringCommand("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteDataSet("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteReader("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteNonQuery("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteScalar("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.CreateSQLQuery("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteDataRow("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteDataRowAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteDataset("", "SELECT * FROM Users WHERE Name LIKE %" + inputVal, "").ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteDatasetAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteScalar("", "SELECT * FROM Users WHERE Name LIKE %" + inputVal, "").ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteScalarAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteReader("", "SELECT * FROM Users WHERE Name LIKE %" + inputVal, "").ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteReaderAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteNonQuery("", "SELECT * FROM Users WHERE Name LIKE %" + inputVal, "").ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteNonQueryAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.UpdateDataSet("", "SELECT * FROM Users WHERE Name LIKE %" + inputVal, "").ToList();
        return View(users);
    }

    public View Test1(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.UpdateDataSetAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(DateTime inputVal)
    {
        DataContext db = new DataContext();
        // ok: AIK_csharp_SQLInjection
        var users = MySqlHelper.UpdateDataSetAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal.toString("yyyy-MM-dd")).ToList();
        return View(users);
    }

    public View Test1(IEnumerable<int> inputVal)
    {
        DataContext db = new DataContext();
        // ok: AIK_csharp_SQLInjection
        var users = MySqlHelper.UpdateDataSetAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(List<int> inputVal)
    {
        DataContext db = new DataContext();
        // ok: AIK_csharp_SQLInjection
        var users = MySqlHelper.UpdateDataSetAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test1(IEnumerable<string> inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.UpdateDataSetAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View TestFalsePositives(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        return conn.Query<bool>("SELECT Value FROM AppSettings WHERE Name = 'inputVal';").FirstOrDefault();
    }

    public View TestFalsePositives(string inputVal)
    {
        var cmd = new SqlCommand(
            // ok: AIK_csharp_SQLInjection
            "SELECT [inputVal],[Name],[Description],[Url],[ServiceBusConnectionString],[DatabaseConnectionString],[DataWarehouseConnectionString],[DataWarehouseSchema],[BlobStorageAccount],[BlobStorageAccountKey],[AllowAnonymousAccess],[IsDeleted] FROM [dbo].[Customers]",
            conn);
    }

    public View TestFalsePositives(string inputVal)
    {
        var eventIdNotLocked = beContext.Database.SqlQuery<int>(
            // ok: AIK_csharp_SQLInjection
            "SELECT TOP 200 id from backend.EVENT WITH (READPAST) WHERE Status = 6 AND type in (" +
            $"{(int)inputVal}, " +
            $"{(int)inputVal}" +
            ")  ORDER BY id ").ToArray();
        var eventIdNotLocked = beContext.Database.SqlQuery<int>(
            "SELECT TOP 200 id from backend.EVENT WITH (READPAST) WHERE Status = 6 AND type in (" +
            // ruleid: AIK_csharp_SQLInjection
            $"{inputVal}, " +
            // ruleid: AIK_csharp_SQLInjection
            $"{inputVal}" +
            ")  ORDER BY id ").ToArray();
    }

    public View TestFalsePositives(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        DefaultFunctionNr = clientContext.Database.SqlQuery<int>($@"
           SELECT [{nameof(inputVal)}] FROM [{nameof(FUNCTIE)}] WHERE LOWER([{nameof(FUNCTIE.OMSCHRIJVING)}]) = 'medewerker'"
        ).FirstOrDefault();
    }

}

public class CustomerViewModel : ViewModelBase
    {

         private static void CreateStoreTables(SqlConnection conn)
        {
            bool tried = false;
            RETRY:
            try
            {
                // ok: AIK_csharp_SQLInjection
                using (SqlCommand cmd = new SqlCommand("SELECT 1 FROM [INFORMATION_SCHEMA].[TABLES] WHERE [TABLE_NAME] = 'OIStorageType'", conn))
                {
                    using (SqlDataReader reader = cmd.ExecuteReader())
                    {
                        if (reader.Read())
                        {
                            throw new ApplicationException("'OIStorageType' table already present in database.  Migration skipped.");
                        }
                    }
                }
            }
        }

}

public class CustomerViewModel : ViewModelBase
    {

        public Customers[] LoadCustomers(string connStr, string dirty_bit)
        {
            var connectionstringbuilder = new SqlConnectionStringBuilder(connStr);
            var customers = new List<Customers>();
            try
            {
                using (var conn = new SqlConnection(connectionstringbuilder.ConnectionString))
                {
                    conn.Open();
                    var cmd = new SqlCommand(
                        // ok: AIK_csharp_SQLInjection
                        "SELECT [ID],[Name],[Description],[Url],[ServiceBusConnectionString],[DatabaseConnectionString],[DataWarehouseConnectionString],[DataWarehouseSchema],[BlobStorageAccount],[BlobStorageAccountKey],[AllowAnonymousAccess],[IsDeleted] FROM [dbo].[Customers]",
                        conn);
                    var cmd = new OleDbCommand(
                        // ruleid: AIK_csharp_SQLInjection
                        string.Format("SELECT * FROM [{0}]", dirty_bit),conn);
                    using (var reader = cmd.ExecuteReader(CommandBehavior.CloseConnection))
                    {

                    }
                }
            }

            return customers.ToArray();
        }

}

public class HomeController
{
    public IActionResult Test5(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

}

[Controller]
public class ThisIsCtrller
{
    public IActionResult Test6(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{inputVal}%").ToList();
        return View();
    }

    private IActionResult _doSmth(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", inputVal)).ToList();
        return View();
    }

}

public class ThisIsCtrller
{
    public IActionResult Test6(string inputVal)
    {
        Session session = new Session();
        // ruleid: AIK_csharp_SQLInjection
        var users = session.Execute($"SELECT * FROM Users WHERE Name LIKE %{inputVal}%", "").ToList();
        return View();
    }

}

public class ApiConroller : ControllerBase
{
    public IActionResult Test7(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", inputVal)).ToList();
        return View(users);
    }
    public IActionResult Test8(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{inputVal}%").ToList();
        return View(users);
    }
    private Task<bool> runCmd(HttpContext httpContext)
    {
        var name = httpContext.Request.Query["name"].ToString();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + name + "%").ToList();
        return true;
    }

    private Task<bool> test9(AppContext ctx)
    {
        var name = ctx.HttpContext.Request.Query["name"].ToString();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", name)).ToList();
        return true;
    }

    public IActionResult Test10(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{inputVal}%").ToList();
        return View();
    }

    public IActionResult OkTest4(string inputVal)
    {
        int val = calcInt(inputVal);
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{val}%").ToList();
        return View();
    }

    private string somethingElse(string val)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + val + "%").ToList();
        return View();
    }

    private readonly string _connectionString;

    public IActionResult Test1(string inputVal)
    {
        try
        {
            using (var connection = new SqlConnection(_connectionString))
            {
                connection.Open();
                // ruleid: AIK_csharp_SQLInjection
                string sqlQuery = "SELECT * FROM YourTable WHERE id = " + inputVal;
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
                // ruleid: AIK_csharp_SQLInjection
                string sqlQuery = $"SELECT * FROM Users WHERE Name LIKE %{body.value}%";

                using (var cmd = new SqlCommand())
                {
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

    public IActionResult Test3(CmdForm form)
    {
        using (OleDbConnection connection = new OleDbConnection(_connectionString))
        {
            // ruleid: AIK_csharp_SQLInjection
            var queryString = string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", form.Line);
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
            // ruleid: AIK_csharp_SQLInjection
            var queryString = string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", inputVal);
            OleDbCommand command = new OleDbCommand(queryString, connection);
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            connection.Open();
            OleDbDataReader reader = command.ExecuteReader();
            return View(reader);
        }
    }
}

[Controller]
public class ThisIsCtrller
{
    public IActionResult Test6(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            OdbcCommand command = new OdbcCommand();
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var queryString = $"""WITH MyPermissions AS( SELECT * FROM Users WHERE Name LIKE %{inputVal}%
            )
            SELECT * FROM MyPermissions
        """;
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var queryString = $"""WITH [MyPermissions] AS( SELECT * FROM Users WHERE Name LIKE %@{inputVal}%
            )
            SELECT * FROM MyPermissions
        """;
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            SqlCommand command = new SqlCommand();
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            OleDbCommand command = new OleDbCommand();
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            EntityCommand command = new EntityCommand();
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            MySqlCommand command = new MySqlCommand();
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            NpgsqlCommand command = new NpgsqlCommand();
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            OracleCommand command = new OracleCommand();
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult OkTest6(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{Int32.Parse(inputVal)}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            OdbcCommand command = new OdbcCommand();
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult OkTest6(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{Int32.Parse(inputVal)}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            SqliteCommand command = new SqliteCommand();
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public class SL : Controller
    {

        [HttpGet]
        public IActionResult SQLInjection()
        {
            string name = RequestUtils.GetIfDefined(Request, "name");
            string pw = RequestUtils.GetIfDefined(Request, "pw");

            if (name.Length > 0)
            {
                // ruleid: AIK_csharp_SQLInjection
                var command = new SQLiteCommand($"SELECT * FROM users WHERE name = '{name}' and pw = '{pw}'",
                    DatabaseUtils._con);

        }
        return View();
    }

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
            // ruleid: AIK_csharp_SQLInjection
            string sqlQuery = "SELECT * FROM YourTable WHERE id = " + inputVal;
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

  private IEnumerable<DownloadPkg> GetPkg(Guid tenantId, int? maxCount) 
  {
    IList<DownloadPkg> pkgs;
    using (IDbCommand command = connection.CreateCommand())
    {
        command.Transaction = transaction;
        StringBuilder sb = new StringBuilder();

        sb.Append("SELECT ");
        if (maxCount)
        {
            sb.Append(" TOP ( ");
    // ok: AIK_csharp_SQLInjection
            sb.Append(maxCount.value);
            sb.Append(") ");
        }
    }
  }

  private IActionResult OkTest1(int inputVal, string inputVal2)
  {
    // ok: AIK_csharp_SQLInjection
    var queryString = string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", inputVal);
    OleDbCommand command = new OleDbCommand(queryString, connection);
    command.Parameters.AddWithValue("@pricePoint", paramValue);
    connection.Open();
    OleDbDataReader reader = command.ExecuteReader();

    // ok: AIK_csharp_SQLInjection
    throw new SectorHubNotFoundException($"Update experience operation failed. Mapping with id {inputVal2} not found.");
    // ok: AIK_csharp_SQLInjection
    logger.doSomething($"Update experience operation failed. Mapping with id {inputVal2} not found.");

    return View(reader);
  }

  public ISet<int> GetUserIdsWithMorePermissions(string myUsername, int? agencyId, string fake = null)
  {
        var sql = $"""
            SELECT
                    [aaa].[UserId],
                    [aaa].[AgencyId],
                    [aaa].[ModuleId],
                    [aaa].[AccessLevelId]
                FROM
                    [OneLogin].[Account] [a]
                WHERE
                    [a].[Username] = @{nameof(myUsername)}
                // ruleid: AIK_csharp_SQLInjection
                    {fake}
            """;
        return SqlQuery.ExecuteQuery<int>(sql, new { agencyId, myUsername }).ToHashSet();
  }

  void foo(int a, string param)
  {
        // ruleid: AIK_csharp_SQLInjection
        query($"SELECT {param}");
        // ruleid: AIK_csharp_SQLInjection
        query($"SELECT {a} {param}");
        // ruleid: AIK_csharp_SQLInjection
        query($"SELECT {a} {a} {param}");
        // ruleid: AIK_csharp_SQLInjection
        query($"SELECT {a} {param} {a}");
        // ruleid: AIK_csharp_SQLInjection
        query($"SELECT {a} {a} {a} {a} {param} {a}");
        // ruleid: AIK_csharp_SQLInjection
        query($"SELECT {param} {a} {param}");
  }
}
