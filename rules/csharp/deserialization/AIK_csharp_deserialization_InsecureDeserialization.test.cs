using System.Runtime.Serialization.Formatters.Binary;

namespace InsecureDeserialization
{
    public class InsecureBinaryFormatterDeserialization
    {
        public void BinaryFormatterDeserialization(string json)
        {
            try
            {
                BinaryFormatter binaryFormatter = new BinaryFormatter();

                MemoryStream memoryStream = new MemoryStream(Encoding.UTF8.GetBytes(json));
                // ruleid: AIK_csharp_deserialization_InsecureDeserialization
                binaryFormatter.Deserialize(memoryStream);
                memoryStream.Close();
            }
            catch (Exception e)
            {
                Console.WriteLine(e);
            }

            group.MapPost("/deserialize", async (HttpRequest request) =>
            {
                using var reader = new StreamReader(request.Body);
                var jsonContent = await reader.ReadToEndAsync();

                var settings = new Newtonsoft.Json.JsonSerializerSettings
                {
                    TypeNameHandling = Newtonsoft.Json.TypeNameHandling.All
                };
                    // ruleid: AIK_csharp_deserialization_InsecureDeserialization
                var result = Newtonsoft.Json.JsonConvert.DeserializeObject(jsonContent, settings);

                return Results.Ok(new { type = result?.GetType().Name, data = result });
            });
        }
    }

    public static class InsecureJsonSerialize
    {
        public void Deserialize(string json)
        {
            var settings = new JsonSerializerSettings
            {
                TypeNameHandling = TypeNameHandling.Auto,
                SerializationBinder = null   // Dangerous
                // No SerializationBinder  ⇒  attacker can pick any type
            };
            JsonSerializer serializer = JsonSerializer.Create(settings);

            JToken token = JToken.Parse(json);
            // ruleid: AIK_csharp_deserialization_InsecureDeserialization
            object o = token.ToObject<object>(serializer);
        }

        public void DeserializeSafeNoSettings(string json)
        {
            JsonSerializer serializer = JsonSerializer.Create();

            JToken token = JToken.Parse(json);
            // ok: AIK_csharp_deserialization_InsecureDeserialization
            object o = token.ToObject<object>(serializer);
        }

        public void Deserialize_safe(string json)
        {
            var settings = new JsonSerializerSettings
            {
                TypeNameHandling = TypeNameHandling.None
            };
            JsonSerializer serializer = JsonSerializer.Create(settings);

            JToken token = JToken.Parse(json);
            // ok: AIK_csharp_deserialization_InsecureDeserialization
            object o = token.ToObject<object>(serializer);
        }

        public void DeserializeUnsafe(string json)
        {
            var vulnerableSettings = new JsonSerializerSettings
            {
                TypeNameHandling = TypeNameHandling.Auto
            };

            JsonSerializer serializer = JsonSerializer.Create(vulnerableSettings);
            // ruleid: AIK_csharp_deserialization_InsecureDeserialization
            object x = JsonSerializer.DeserializeObject<T>(json, vulnerableSettings);
        }

    }

    public static class EnumUtilities
    {
        // Return an enum value with all values of a flags enum
        public static TEnum AllFlags<TEnum>() where TEnum : Enum
        {
            // ok: AIK_csharp_deserialization_InsecureDeserialization
            return (TEnum)Enum.ToObject(typeof(TEnum), ~0L);
        }

        public static Enum FieldToEnum(FieldValue fieldValue)
        {
            Type enumType = FieldValue.GetEnumType();
            // ok: AIK_csharp_deserialization_InsecureDeserialization
            return System.Enum.ToObject(enumType, fieldValue);
        }
    }

    public class ExampleClass
    {
        public BookRecord DeserializeBookRecord(JsonReader reader)
        {
            JsonSerializer jsonSerializer = new JsonSerializer();
            jsonSerializer.TypeNameHandling = TypeNameHandling.Auto;
            // ruleid: AIK_csharp_deserialization_InsecureDeserialization
            return jsonSerializer.Deserialize<BookRecord>(reader);
        }

        public BookRecord DeserializeBookRecord(string s)
        {
            JsonSerializerSettings settings = new JsonSerializerSettings();
            settings.TypeNameHandling = TypeNameHandling.Auto;
            settings.SerializationBinder = new BookRecordSerializationBinder();
            // ok: AIK_csharp_deserialization_InsecureDeserialization
            return JsonConvert.DeserializeObject<BookRecord>(s, settings);
        }
    }
}
