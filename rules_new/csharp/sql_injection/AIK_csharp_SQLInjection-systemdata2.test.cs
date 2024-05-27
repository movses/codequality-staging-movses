using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;
using System;
using System.Data;
using System.Data.OleDb;
using System.Data.SqlClient;
using System.Data.Odbc;

namespace MvcMovie.Controllers;

public class HomeCtrl : Controller
{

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
                // ruleid: AIK_csharp_SQLInjection-systemdata2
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
                    // ruleid: AIK_csharp_SQLInjection-systemdata2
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
            // ok: AIK_csharp_SQLInjection-systemdata2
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
            // ruleid: AIK_csharp_SQLInjection-systemdata2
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
            // ruleid: AIK_csharp_SQLInjection-systemdata2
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
            // ruleid: AIK_csharp_SQLInjection-systemdata2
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
            // ok: AIK_csharp_SQLInjection-systemdata2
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
            // ok: AIK_csharp_SQLInjection-systemdata2
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }
        return View();
    }

}
