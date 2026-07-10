using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;
using MvcMovie.Models;
using System;
using System.Text;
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

    public IActionResult Test1()
    {
        string inputVal = Console.ReadLine();
        // ok: AIK_csharp_SQLInjection
        var users = this.db.Users.FromSql($"SELECT * FROM Users WHERE Name LIKE {inputVal}").ToList(
        );
        return View(users);
    }

    public IActionResult Test12()
    {
         DataContext db = new DataContext();
        string inputVal = Console.ReadLine();
        // ruleid: AIK_csharp_SQLInjection
        var users = db.FromSql($"SELECT * FROM Users WHERE Name LIKE {inputVal}").ToList(
        );
        return View(users);
    }


    public IActionResult Test13()
    {
        string inputVal = Console.ReadLine();
        // ok: AIK_csharp_SQLInjection
        var users = _context.Users.FromSql($"SELECT * FROM Users WHERE Name LIKE {inputVal}").ToList();
        return View(users);
    }


    public IActionResult Test14()
    {
        string inputVal = Console.ReadLine();
        // ruleid: AIK_csharp_SQLInjection
        var users = _context.Users.FromSqlRaw(@"SELECT * FROM Users WHERE Name LIKE %" + inputVal + "%").ToList();
        return View(users);
    }

    public View Test15(string inputVal)
    {
        DataContext db = new DataContext();
        // ruleid: AIK_csharp_SQLInjection
        var query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}";
        var users = db.FromSql(query).ToList();
        return View(users);
    }

    public View Test16(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}";
        var users = this.db.FromSql(query).ToList();
        return View(users);
    }

    public View Test17(string inputVal, string inputUnsafe)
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

    public View Test21(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}";
        var users = this._dbContext.Users.FromSql(query).ToList();
        return View(users);
    }
    public View Test23(string inputVal)
    {
        var safeInputVal= new SqlParameter("name", inputVal);
        // ok: AIK_csharp_SQLInjection
        var query = $"SELECT * FROM Users WHERE Name LIKE {safeInputVal}";
        var users = this._dbContext.Users.FromSql(query).ToList();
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

    public IActionResult Test61(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var queryString = $"""WITH MyPermissions AS( SELECT * FROM Users WHERE Name LIKE %{inputVal}%
            )
            SELECT * FROM MyPermissions
        """;
        return View();
    }

    public IActionResult Test62(string inputVal)
    {
        // ruleid: AIK_csharp_SQLInjection
        var queryString = $"""WITH [MyPermissions] AS( SELECT * FROM Users WHERE Name LIKE %@{inputVal}%
            )
            SELECT * FROM MyPermissions
        """;
        return View();
    }

    public IActionResult Test63(string inputVal)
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

    public IActionResult Test64(string inputVal)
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

    public IActionResult Test65(string inputVal)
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

    public IActionResult Test66(string inputVal)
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

    public static DataTable getTranslationDropDownList(string IDColumnName, string CodeDescriptionName, string tableName, string language, bool IncludeFirstLineEmpty)
	{
			string strSQL = "";

			if (IncludeFirstLineEmpty) {
            // ruleid: AIK_csharp_SQLInjection
				strSQL = "SELECT 0 AS " + IDColumnName + ", '' AS  " + CodeDescriptionName + " UNION ";
			}
			if (!System.Text.RegularExpressions.Regex.IsMatch(IDColumnName, "^[a-zA-Z0-9_]+$")) {
				throw new ArgumentException("Invalid input");
			}
			if (!System.Text.RegularExpressions.Regex.IsMatch(CodeDescriptionName, "^[a-zA-Z0-9_]+$")) {
				throw new ArgumentException("Invalid input");
			}
			if (!System.Text.RegularExpressions.Regex.IsMatch(tableName, "^[a-zA-Z0-9_]+$")) {
				throw new ArgumentException("Invalid input");

			}
// ok: AIK_csharp_SQLInjection
			strSQL += " SELECT " + IDColumnName + ", isnull(LabelText, " + tableName + "." + CodeDescriptionName + ") as " + CodeDescriptionName;
            strSQL += " FROM " + tableName;
            strSQL += " LEFT JOIN Languages ON Languages.LanguageCode = @language ";
			strSQL += " LEFT JOIN LabelTranslations ON LabelTranslations.IDLabel = " + tableName + ".IDLabelDescription AND LabelTranslations.IDLanguage = Languages.IDLanguage ";
            IDbDataParameter[] @params = new IDbDataParameter[1];
            @params[0] = new System.Data.SqlClient.SqlParameter("@language", SqlDbType.VarChar);
            @params[0].Value = language;
            DataTable dt = DbManager.FillDataTableFromQuery(AppConfig.ConnectionString, strSQL, "resultTable", @params);

            return dt;
		}

    public static DataTable getTranslationDropDownList2(string IDColumnName, string CodeDescriptionName, string tableName, string language, bool IncludeFirstLineEmpty)
	{
			string strSQL = "";

			if (IncludeFirstLineEmpty) {
            // ruleid: AIK_csharp_SQLInjection
				strSQL = "SELECT 0 AS " + IDColumnName + ", '' AS  " + CodeDescriptionName + " UNION ";
			}
			if (!Regex.IsMatch(IDColumnName, "^[a-zA-Z0-9_]+$")) {
				throw new ArgumentException("Invalid input");
			}
			if (!Regex.IsMatch(CodeDescriptionName, "^[a-zA-Z0-9_]+$")) {
				throw new ArgumentException("Invalid input");
			}
			if (!Regex.IsMatch(tableName, "^[a-zA-Z0-9_]+$")) {
				throw new ArgumentException("Invalid input");
			}
            // ok: AIK_csharp_SQLInjection
			strSQL += " SELECT " + IDColumnName + ", isnull(LabelText, " + tableName + "." + CodeDescriptionName + ") as " + CodeDescriptionName;
            strSQL += " FROM " + tableName;
            strSQL += " LEFT JOIN Languages ON Languages.LanguageCode = @language ";
			strSQL += " LEFT JOIN LabelTranslations ON LabelTranslations.IDLabel = " + tableName + ".IDLabelDescription AND LabelTranslations.IDLanguage = Languages.IDLanguage ";
            IDbDataParameter[] @params = new IDbDataParameter[1];
            @params[0] = new System.Data.SqlClient.SqlParameter("@language", SqlDbType.VarChar);
            @params[0].Value = language;
            DataTable dt = DbManager.FillDataTableFromQuery(AppConfig.ConnectionString, strSQL, "resultTable", @params);

            return dt;
		}

    public IActionResult Test67(string inputVal)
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

    public IActionResult Test68(string inputVal)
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

    public IActionResult OkTest69(string inputVal)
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

    public IActionResult OkTest7(string inputVal)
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

    private void TruncateTableRecursive(Table t)
    {
        if (ForeignKeysLookup.Contains(t))
        {
            foreach (var fk in ForeignKeysLookup[t])
            {
                // ruleid: AIK_csharp_SQLInjection
                Execute($"delete from {fk.Table.Name}");
            }
        }
    }
}

public static class UserEndpoints
{
    public static void MapUserEndpoints(this WebApplication app)
    {
        var group = app.MapGroup("/api/users").WithTags("Users");

        group.MapGet("/search", async (string name, SampleDbContext db) =>
        {
               // ruleid: AIK_csharp_SQLInjection
            var query = $"SELECT * FROM Users WHERE Name LIKE '%{name}%'";
            var users = await db.Users.FromSqlRaw(query).ToListAsync();
            return Results.Ok(users);
        });

        group.MapMethods("/api/users", new[] { "GET", "HEAD" }, (string name) => {
                 // ruleid: AIK_csharp_SQLInjection
              var query = $"SELECT * FROM Users WHERE Name LIKE '%{name}%'";
              var users = await db.Users.FromSqlRaw(query).ToListAsync();
              return Results.Ok(users);
          });
    }
}
