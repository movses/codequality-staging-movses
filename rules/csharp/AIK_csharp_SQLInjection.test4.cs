using Newtonsoft.Json;
using System.Data.SqlClient;

namespace ClearBank.Dotnet10Aikido.Domain.Vulnerabilities;

/// <summary>
/// Demonstrates vulnerabilities using C# 14 extension members syntax.
/// CWE-89: SQL Injection via string concatenation in extension methods
/// WARNING: This code is intentionally vulnerable for security testing.
/// </summary>
public static class InsecureExtensionContainer
{
    // C# 14: Extension block for string instances
    extension(string input)
    {

        /// <summary>
        /// CWE-89: Extension method that executes SQL with string concatenation.
        /// </summary>
        public async Task<string> ExecuteSqlUnsafe(string connectionString)
        {
            await using var connection = new SqlConnection(connectionString);
            await connection.OpenAsync();
            // VULNERABLE: SQL injection via string concatenation
            // ruleid: AIK_csharp_SQLInjection
            await using var command = new SqlCommand($"SELECT * FROM Users WHERE Username = '{input}'", connection);
            await using var reader = await command.ExecuteReaderAsync();
            return reader.HasRows ? "Found" : "Not Found";
        }
    }
}
