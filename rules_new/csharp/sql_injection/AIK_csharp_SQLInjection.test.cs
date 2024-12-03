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
        var users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" + Double.TryParseExact(inputVal) + "%").ToList();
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

    //Only exact matches, avoid other method names with Query in them
    public View Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var users = db.QueryMyOwnMethod("SELECT * FROM Users WHERE Name LIKE %" + inputVal).ToList();
        return View(users);
    }

    //Only exact matches with ExecuteQuery or ExecuteCommand
    public View Test1(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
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
        // ok: AIK_csharp_SQLInjection
        var cmd = new SqlCommand(
            "SELECT [inputVal],[Name],[Description],[Url],[ServiceBusConnectionString],[DatabaseConnectionString],[DataWarehouseConnectionString],[DataWarehouseSchema],[BlobStorageAccount],[BlobStorageAccountKey],[AllowAnonymousAccess],[IsDeleted] FROM [dbo].[Customers]",
            conn);
    }

    public View TestFalsePositives(string inputVal)
    {
        // ok: AIK_csharp_SQLInjection
        var eventIdNotLocked = beContext.Database.SqlQuery<int>(
            "SELECT TOP 200 id from backend.EVENT WITH (READPAST) WHERE Status = 6 AND type in (" +
            $"{(int)inputVal}, " +
            $"{(int)inputVal}" +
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
                    // ok: AIK_csharp_SQLInjection
                    var cmd = new SqlCommand(
                        "SELECT [ID],[Name],[Description],[Url],[ServiceBusConnectionString],[DatabaseConnectionString],[DataWarehouseConnectionString],[DataWarehouseSchema],[BlobStorageAccount],[BlobStorageAccountKey],[AllowAnonymousAccess],[IsDeleted] FROM [dbo].[Customers]",
                        conn);
                    // ruleid: AIK_csharp_SQLInjection
                    var cmd = new OleDbCommand(
                        string.Format("SELECT * FROM [{0}]", dirty_bit),conn);
                    // ok: AIK_csharp_SQLInjection
                    using (var reader = cmd.ExecuteReader(CommandBehavior.CloseConnection))
                    {

                    }
                }
            }

            return customers.ToArray();
        }

}


public class CustomerViewModel : ViewModelBase
    {

        public Customers[] LoadCustomers(string connStr, String dirty_bit )
        {
            var connectionstringbuilder = new SqlConnectionStringBuilder(connStr);
            var customers = new List<Customers>();
            try
            {
                using (var conn = new SqlConnection(connectionstringbuilder.ConnectionString))
                {
                    conn.Open();
                    // ruleid: AIK_csharp_SQLInjection
                    var cmd = new SqlCommand(
                        dirty_bit, conn);
                    // ok: AIK_csharp_SQLInjection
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
                // ruleid: AIK_csharp_SQLInjection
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
                    // ruleid: AIK_csharp_SQLInjection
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
            var queryString = string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", form.Line);
            // ruleid: AIK_csharp_SQLInjection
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
            // ruleid: AIK_csharp_SQLInjection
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
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            OdbcCommand command = new OdbcCommand();
            // ruleid: AIK_csharp_SQLInjection
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            SqlCommand command = new SqlCommand();
            // ruleid: AIK_csharp_SQLInjection
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            OleDbCommand command = new OleDbCommand();
            // ruleid: AIK_csharp_SQLInjection
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            EntityCommand command = new EntityCommand();
            // ruleid: AIK_csharp_SQLInjection
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            MySqlCommand command = new MySqlCommand();
            // ruleid: AIK_csharp_SQLInjection
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            NpgsqlCommand command = new NpgsqlCommand();
            // ruleid: AIK_csharp_SQLInjection
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

    public IActionResult Test6(string inputVal)
    {
        var queryString = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            OracleCommand command = new OracleCommand();
            // ruleid: AIK_csharp_SQLInjection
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
            // ok: AIK_csharp_SQLInjection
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
            SqliteCommand command = new SqliteCommand();
            // ok: AIK_csharp_SQLInjection
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }
}

public class NotController
{
    public IActionResult OkTest1(string inputVal)
    {
        var queryString = "SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            OdbcCommand command = new OdbcCommand();
            // ruleid: AIK_csharp_SQLInjection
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
            // ruleid: AIK_csharp_SQLInjection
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
    // ok: AIK_csharp_SQLInjection
    OleDbCommand command = new OleDbCommand(queryString, connection);
    command.Parameters.AddWithValue("@pricePoint", paramValue);
    connection.Open();
    OleDbDataReader reader = command.ExecuteReader();
    return View(reader);
  }
}
