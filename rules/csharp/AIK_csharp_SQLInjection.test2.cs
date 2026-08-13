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

    public IActionResult Test12(string inputVal)
    {
        StringBuilder sb = new StringBuilder();
        sb.Append("SELECT * FROM Users WHERE Name LIKE ");
        sb.Append("%");
        // ruleid: AIK_csharp_SQLInjection
        sb.Append(inputVal);
        var users = _context.Users.FromSqlRaw(sb.ToString()).ToList();
        return View(users);
    }

    public IActionResult Test121(string inputVal)
    {
        StringBuilder sb = new StringBuilder();
        // ruleid: AIK_csharp_SQLInjection
        sb.Append("SELECT * FROM Users WHERE Name LIKE ").Append("%").Append(inputVal).Append("%");
        var users = _context.Users.FromSqlRaw(sb.ToString()).ToList();
        return View(users);
    }

    public IActionResult Test121(string inputVal)
    {
        StringBuilder sb = new StringBuilder("SELECT * FROM Users WHERE Name LIKE ");
        // ruleid: AIK_csharp_SQLInjection
        sb.Append("%").Append(inputVal).Append("%");
        var users = _context.Users.FromSqlRaw(sb.ToString()).ToList();
        return View(users);
    }

    public IActionResult Test121(string inputVal)
    {
        StringBuilder sb = new StringBuilder("SELECT ");
        // ruleid: AIK_csharp_SQLInjection
        sb.Append(inputVal).Append(".nextval FROM DUAL CONNECT BY LEVEL <= ").Append(count.ToString(CultureInfo.InvariantCulture));
        var users = _context.Users.FromSqlRaw(sb.ToString()).ToList();
        return View(users);
    }

    public IActionResult Test13(string inputVal)
    {
        StringBuilder sb = new StringBuilder();
        sb.Append(@"SELECT * FROM Users WHERE Name LIKE ");
        sb.Append("%");
        // ruleid: AIK_csharp_SQLInjection
        sb.Append(inputVal);
        var users = _context.Users.FromSqlRaw(sb.ToString()).ToList();
        return View(users);
    }

    public IActionResult TestVarBuilder1(string inputVal)
    {
        var sb = new StringBuilder();
        sb.Append("SELECT * FROM Orders WHERE Status = ");
        sb.Append("'shipped' AND Code = ");
        // ruleid: AIK_csharp_SQLInjection
        sb.Append(inputVal);
        var orders = _context.Orders.FromSqlRaw(sb.ToString()).ToList();
        return View(orders);
    }

    public IActionResult TestVarBuilder2(string inputVal)
    {
        var sb = new StringBuilder();
        // ruleid: AIK_csharp_SQLInjection
        sb.Append("SELECT * FROM Orders WHERE Code = '").Append(inputVal).Append("'");
        var orders = _context.Orders.FromSqlRaw(sb.ToString()).ToList();
        return View(orders);
    }

    public IActionResult TestVarBuilder3(string inputVal)
    {
        var sb = new StringBuilder("SELECT * FROM Orders WHERE Code = '");
        // ruleid: AIK_csharp_SQLInjection
        sb.Append(inputVal).Append("'");
        var orders = _context.Orders.FromSqlRaw(sb.ToString()).ToList();
        return View(orders);
    }

    public IActionResult TestVarBuilderAppendLine1(string inputVal)
    {
        var sb = new StringBuilder();
        sb.AppendLine("SELECT * FROM Orders WHERE Status = ");
        sb.AppendLine("'shipped' AND Code = ");
        // ruleid: AIK_csharp_SQLInjection
        sb.AppendLine(inputVal);
        var orders = _context.Orders.FromSqlRaw(sb.ToString()).ToList();
        return View(orders);
    }

    public IActionResult TestVarBuilderAppendLine2(string inputVal)
    {
        var sb = new StringBuilder();
        // ruleid: AIK_csharp_SQLInjection
        sb.AppendLine("SELECT * FROM Orders WHERE Code = '").AppendLine(inputVal).AppendLine("'");
        var orders = _context.Orders.FromSqlRaw(sb.ToString()).ToList();
        return View(orders);
    }

    public IActionResult TestVarBuilderAppendLine3(string inputVal)
    {
        var sb = new StringBuilder("SELECT * FROM Orders WHERE Code = '");
        // ruleid: AIK_csharp_SQLInjection
        sb.AppendLine(inputVal).AppendLine("'");
        var orders = _context.Orders.FromSqlRaw(sb.ToString()).ToList();
        return View(orders);
    }

    public IActionResult TestBuilderAppendLine1(string inputVal)
    {
        StringBuilder sb = new StringBuilder();
        sb.AppendLine("SELECT * FROM Orders WHERE Status = ");
        sb.AppendLine("'shipped' AND Code = ");
        // ruleid: AIK_csharp_SQLInjection
        sb.AppendLine(inputVal);
        var orders = _context.Orders.FromSqlRaw(sb.ToString()).ToList();
        return View(orders);
    }

    public IActionResult TestBuilderAppendLine2(string inputVal)
    {
        StringBuilder sb = new StringBuilder();
        // ruleid: AIK_csharp_SQLInjection
        sb.AppendLine("SELECT * FROM Orders WHERE Code = '").AppendLine(inputVal).AppendLine("'");
        var orders = _context.Orders.FromSqlRaw(sb.ToString()).ToList();
        return View(orders);
    }

    public IActionResult TestBuilderAppendLine3(string inputVal)
    {
        StringBuilder sb = new StringBuilder("SELECT * FROM Orders WHERE Code = '");
        // ruleid: AIK_csharp_SQLInjection
        sb.AppendLine(inputVal).AppendLine("'");
        var orders = _context.Orders.FromSqlRaw(sb.ToString()).ToList();
        return View(orders);
    }

    public IActionResult TestVarBuilderAppendLineConcatArg(string inputVal, string otherVal)
    {
        var sb = new StringBuilder();
        sb.AppendLine("SELECT * FROM Orders WHERE ");
        // ruleid: AIK_csharp_SQLInjection
        sb.AppendLine("Status = 'shipped' AND Code = '" + inputVal + "' OR Ref = '" + otherVal + "'");
        var orders = _context.Orders.FromSqlRaw(sb.ToString()).ToList();
        return View(orders);
    }

    public IActionResult TestVarBuilderAppendLineSanitized(string inputVal)
    {
        var sb = new StringBuilder();
        sb.AppendLine("SELECT * FROM Orders WHERE Id = ");
        // ok: AIK_csharp_SQLInjection
        sb.AppendLine(Int32.Parse(inputVal).ToString());
        var orders = _context.Orders.FromSqlRaw(sb.ToString()).ToList();
        return View(orders);
    }

    public IActionResult Test1(string inputVal,string inputVal2)
    {
        string query = "SELECT * FROM Users WHERE Name LIKE ";
        query += "%";
        // ruleid: AIK_csharp_SQLInjection
        query += inputVal;
        var users = _context.Users.FromSqlRaw(query).ToList();
        return View(users);
    }

    public IActionResult Test1(string inputVal,string inputVal2,string inputVal3)
    {
        string query = @"SELECT * FROM Users WHERE Name LIKE ";
        query += "%";
        // ruleid: AIK_csharp_SQLInjection
        query += inputVal;
        var users = _context.Users.FromSqlRaw(query).ToList();
        return View(users);
    }

    public IActionResult Test14(string inputVal)
    {
        string query = "SELECT * FROM Users WHERE Name LIKE ";
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(string.Concat(query, inputVal)).ToList();
        return View(users);
    }

    public IActionResult Test15(string inputVal)
    {
        string query = "SELECT * FROM Users WHERE Name LIKE {0}";
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(string.Format(query, inputVal)).ToList();
        return View(users);
    }

    public IActionResult Test16()
    {
        string inputVal = Console.ReadLine();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(string.Concat("SELECT * FROM Users WHERE Name LIKE %", inputVal, "%")).ToList();
        return View(users);
    }

    public IActionResult Test17()
    {
        string inputVal = Console.ReadLine();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test18()
    {
        string inputVal = Console.ReadLine();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(@"SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test19()
    {
        string inputVal = HttpContext.Request.Query["input"];
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("REPLACE INTO * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test10()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("CALL * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test21()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("call * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    // avoid to many weird FP
    public IActionResult Test31()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("Call * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test41()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("EXEC * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();

        // ruleid: AIK_csharp_SQLInjection
        String badSql = "EXEC perdb.fnba.badProc @bad_column = '" + inputVal + "'";
        jdbcTemplate.queryForRowSet(badSql);
        return View(users);
    }

    public IActionResult Test51()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("exec * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList(); // note that this is specific to MSSQL, which can do dynamic sql via EXEC!
        return View(users);
    }

    public IActionResult Test61()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("EXECUTE * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test71()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ok: AIK_csharp_SQLInjection
        logger.write("SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test81()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ruleid: AIK_csharp_SQLInjection
        string bad = "SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%";
        logger.write(bad);
        _context.Users.FromSqlRaw(bad);
        return View(users);
    }

    public IActionResult Test91()
    {
        string inputVal = HttpContext.Request.Form["input"];
        // ruleid: AIK_csharp_SQLInjection
        string query = "SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%";

        info.log(query);

       var users = MySqlHelper.ExecuteDataRowAsync(query).ToList();

        return View(users);
    }

    public IActionResult Test100()
    {
        string inputVal = textBox1.Text;
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("UPDATE * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test101()
    {
        string inputVal = Clipboard.GetText();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("INSERT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test102()
    {
        string inputVal = Clipboard.GetText();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("INSERT * FROM Users WHERE id = ? AND Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test103()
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
    public IActionResult Test104(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (int) inputVal + "%").ToList();
        return View(users);
    }

    // Sanitizers tests
    public IActionResult Test105(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (int) inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test106(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (long) inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test107(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (float) inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test108(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (double) inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test109(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (bool) inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test1110(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + (Guid) inputVal + "%").ToList();
        return View(users);
    }

    public IActionResult Test111(string inputVal)
    {
        var val = (double) inputVal;
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + val + "%").ToList();
        return View(users);
    }

    public IActionResult Test112(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Double.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test113(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + DateTime.TryParseExact(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test114(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Double.TryParse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test115(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + UIntPtr.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test116(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Int32.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test117(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + SByte.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test118(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Single.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test119(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + DateTime.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test120(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Guid.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test121(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Decimal.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test122(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Boolean.Parse(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test123(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToBase64CharString(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test124(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToBase64String(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test125(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToUInt16(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test126(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToSingle(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test127(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToSByte(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test128(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToInt64(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test129(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToDouble(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test130(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToDecimal(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test131(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToDateTime(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test132(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToBoolean(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test133(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Convert.ToBase64CharArray(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test134(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" +  TimeSpan.FromTicks(inputVal) + "%").ToList();
        return View(users);
    }

    public IActionResult Test201([FromBody] CmdBody body)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{body.value}%").ToList();
        return View(users);
    }

    public IActionResult Test301(CmdForm form)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", form.Line)).ToList();
        return View(users);
    }

    public View Test135(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = db.Query("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    //Only exact matches, avoid other method names with Query in them -> BUT with new approach, this should hit
    public View Test136(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = db.QueryMyOwnMethod("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    //Only exact matches with ExecuteQuery or ExecuteCommand -> BUT with new approach, this should hit
    public View Test137(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var users = db.Execute("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test138(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteQuery("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test139(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteCommand("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test140(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteSqlCommand("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test141(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteSqlCommandAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test142(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test143(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteSqlRawAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test144(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test145(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.FromSql("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test146(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test147(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.SqlQuery("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test148(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.GetSqlStringCommand("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test149(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteDataSet("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test150(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteReader("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test151(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteNonQuery("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test152(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.ExecuteScalar("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test153(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.CreateSQLQuery("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test154(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteDataRow("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test155(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteDataRowAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test156(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteDataset("", "SELECT * FROM Users WHERE Name LIKE %" + inputVal, "").ToList();
        return View(users);
    }

    public View Test157(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteDatasetAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test158(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteScalar("", "SELECT * FROM Users WHERE Name LIKE %" + inputVal, "").ToList();
        return View(users);
    }

    public View Test159(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteScalarAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test160(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteReader("", "SELECT * FROM Users WHERE Name LIKE %" + inputVal, "").ToList();
        return View(users);
    }

    public View Test161(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteReaderAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test162(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteNonQuery("", "SELECT * FROM Users WHERE Name LIKE %" + inputVal, "").ToList();
        return View(users);
    }

    public View Test163(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.ExecuteNonQueryAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test164(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.UpdateDataSet("", "SELECT * FROM Users WHERE Name LIKE %" + inputVal, "").ToList();
        return View(users);
    }

    public View Test165(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var users = MySqlHelper.UpdateDataSetAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test166(DateTime inputVal)
    {
        DataContext db = new DataContext();
        // ok: AIK_csharp_SQLInjection
        var users = MySqlHelper.UpdateDataSetAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal.toString("yyyy-MM-dd")).ToList();
        return View(users);
    }

    public View Test167(IEnumerable<int> inputVal)
    {
        DataContext db = new DataContext();
        // ok: AIK_csharp_SQLInjection
        var users = MySqlHelper.UpdateDataSetAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test168(List<int> inputVal)
    {
        DataContext db = new DataContext();
        // ok: AIK_csharp_SQLInjection
        var users = MySqlHelper.UpdateDataSetAsync("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    public View Test169(IEnumerable<string> inputVal)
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

    public View TestFalsePositives1(string inputVal)
    {
        var cmd = new SqlCommand(
            // ok: AIK_csharp_SQLInjection
            "SELECT [inputVal],[Name],[Description],[Url],[ServiceBusConnectionString],[DatabaseConnectionString],[DataWarehouseConnectionString],[DataWarehouseSchema],[BlobStorageAccount],[BlobStorageAccountKey],[AllowAnonymousAccess],[IsDeleted] FROM [dbo].[Customers]",
            conn);
    }

    public View TestFalsePositives2(string inputVal)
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

    public View TestFalsePositives3(string inputVal)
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
