using System.Diagnostics;
using System;
using System.Data;
using System.Data.OleDb;
using System.Data.SqlClient;
using System.Data.Odbc;


namespace Whatever;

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
            // ruleid: AIK_csharp_SQLInjection-systemdata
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
    // ok: AIK_csharp_SQLInjection-systemdata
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
                  // ruleid: AIK_csharp_SQLInjection-systemdata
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
      // ruleid: AIK_csharp_SQLInjection-systemdata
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
        // ok: AIK_csharp_SQLInjection-systemdata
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
      // ok: AIK_csharp_SQLInjection-systemdata
      OleDbCommand command = new OleDbCommand(queryString, connection);
      command.Parameters.AddWithValue("@pricePoint", paramValue);
      connection.Open();
      OleDbDataReader reader = command.ExecuteReader();
      return View(reader);
    });

    app.Run();

  }
}
