using Grpc.Core;
using GrpcGreeter;
using System.Data;
using System.Data.OleDb;
using System.Data.SqlClient;
using System.Data.Odbc;

namespace GrpcGreeter.Services
{
    public class GreeterService : Greeter.GreeterBase
    {
      private readonly ILogger<GreeterService> _logger;
      private readonly YourDbContext _context;
      private readonly string _connectionString;

      public GreeterService(ILogger<GreeterService> logger, YourDbContext context)
      {
          _logger = logger;
          _context = context;
          _connectionString = configuration.GetConnectionString("YourConnectionStringName");
      }

      public override Task<HelloReply> SayHello(HelloRequest request, ServerCallContext context)
      {
        using (var connection = new SqlConnection(_connectionString))
        {
            connection.Open();
            string sqlQuery = "SELECT * FROM Users WHERE Name LIKE %" + request.Name + "%";
            // ruleid: AIK_csharp_SQLInjection-grpc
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
        return Task.FromResult(new HelloReply
        {
          Message = "Hello " + request.Name
        });
      }

      public override async Task StreamingFromServer(
        ExampleRequest request,
        IServerStreamWriter<ExampleResponse> responseStream,
        ServerCallContext context
      )
      {
        using (var connection = new SqlConnection(_connectionString))
        {
            connection.Open();
            string sqlQuery = $"SELECT * FROM Users WHERE Name LIKE %{request.Name}%";

            using (var cmd = new SqlCommand())
            {
                // ruleid: AIK_csharp_SQLInjection-grpc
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

        return Task.FromResult(new HelloReply
        {
          Message = "Hello " + request.Name
        });
      }

      public override async Task<ExampleResponse> StreamingFromClient(
        IAsyncStreamReader<ExampleRequest> requestStream,
        ServerCallContext context
      )
      {
        await foreach (var message in requestStream.ReadAllAsync())
        {
          using (OleDbConnection connection = new OleDbConnection(_connectionString))
          {
              var queryString = string.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", message);
              // ruleid: AIK_csharp_SQLInjection-grpc
              OleDbCommand command = new OleDbCommand(queryString, connection);
              command.Parameters.AddWithValue("@pricePoint", paramValue);
              connection.Open();
              OleDbDataReader reader = command.ExecuteReader();
              doSmth(reader);
          }
        }
        return new ExampleResponse();
      }

      public override async Task StreamingBothWays(
        IAsyncStreamReader<ExampleRequest> requestStream,
        IServerStreamWriter<ExampleResponse> responseStream,
        ServerCallContext context
      )
      {
        var readTask = Task.Run(async () =>
        {
          await foreach (var message in requestStream.ReadAllAsync())
          {
            var queryString = $"SELECT * FROM Users WHERE Name LIKE %{message}%";
            using (OdbcConnection connection = new OdbcConnection(_connectionString))
            {
              OdbcCommand command = new OdbcCommand();
              // ruleid: AIK_csharp_SQLInjection-grpc
              command.CommandText = queryString;
              command.Parameters.AddWithValue("@pricePoint", paramValue);
              command.ExecuteReader();

            }
            doSmth(users);
          }
        });

        while (!readTask.IsCompleted)
        {
            await responseStream.WriteAsync(new ExampleResponse());
            await Task.Delay(TimeSpan.FromSeconds(1), context.CancellationToken);
        }
      }

      private override Task<NotAMessage> NotAGrpcCall(SomeData data, SomethingElse context)
      {

        var queryString = "SELECT * FROM Users WHERE Name LIKE %" + data.yo + "%";

        using (OdbcConnection connection = new OdbcConnection(_connectionString))
        {
            OdbcCommand command = new OdbcCommand();
            // ok: AIK_csharp_SQLInjection-grpc
            command.CommandText = queryString;
            command.Parameters.AddWithValue("@pricePoint", paramValue);
            command.ExecuteReader();

        }

        return Task.FromResult(new NotAMessage
        {
          Message = "Hello " + data.Name
        });
      }

      public override async Task OkStreamingFromServer(
        ExampleRequest request,
        IServerStreamWriter<ExampleResponse> responseStream,
        ServerCallContext context
      )
      {
        using (var connection = new SqlConnection(_connectionString))
        {
            connection.Open();
            var val = Int64.Parse(request.Name);
            string sqlQuery = $"SELECT * FROM Users WHERE Name LIKE %{val}%";

            using (var cmd = new SqlCommand())
            {
                // ok: AIK_csharp_SQLInjection-grpc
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

        return Task.FromResult(new HelloReply
        {
          Message = "Hello " + request.Name
        });
      }
    }
}
