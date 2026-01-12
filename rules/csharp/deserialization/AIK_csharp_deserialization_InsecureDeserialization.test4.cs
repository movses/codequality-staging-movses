using Newtonsoft.Json;
using System.Data.SqlClient;

namespace ClearBank.Dotnet10Aikido.Domain.Vulnerabilities;

public static class InsecureExtensionContainer
{
    // C# 14: Extension block for string instances
    extension(string input)
    {

        /// <summary>
        /// CWE-502: Extension method that deserializes JSON with insecure TypeNameHandling.All.
        /// </summary>
        // ruleid: AIK_csharp_deserialization_InsecureDeserialization
        public T DeserializeUnsafe<T>() => JsonConvert.DeserializeObject<T>(input, new JsonSerializerSettings
        {
            TypeNameHandling = TypeNameHandling.All // VULNERABLE: Allows arbitrary type instantiation
        })!;

    }

}
