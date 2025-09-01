using System;
using System.IO;
using System.Runtime.InteropServices;
using System.Runtime.Serialization.Formatters.Binary;
using System.Text;
using System.Text.RegularExpressions;
using System.Threading.Tasks;
using System.Diagnostics;
using System.Security.Cryptography;
using System.Xml;
using System.IO.Compression;
using System.Runtime.Serialization.Formatters.Soap;

namespace NetFrmk_Desktop_InsecureApp.Vulnerabilities
{
    public static class UnsafeApiVuln
    {

           private static void Serialize(List<string> customers, FileStream fs)
    {
        BinaryFormatter BF = new BinaryFormatter();
        try
        {
// ruleid: AIK_csharp_unsafe_serialization_formatters
            BF.Serialize(fs, customers);
            Console.WriteLine("Successfully Serialized");
        }
        catch (Exception ex)
        {
            Console.WriteLine("Unable to Serialize from binary format");
            Console.WriteLine(ex.Message);
        }
    }
    private static List<string> Deserialize(FileStream fs)
    {
        BinaryFormatter BF = new BinaryFormatter();
        List<string> LS = null;
        try
        {
// ruleid: AIK_csharp_unsafe_serialization_formatters
            LS = (List<string>)BF.Deserialize(fs);
            Console.WriteLine("Successfully Deserialized");
        }
        catch (Exception ex)
        {
            Console.WriteLine("Unable to Deserialize from binary format");
            Console.WriteLine(ex.Message);
        }
        return LS;
    }

        // 2. BinaryFormatter deserialization (danger: RCE possible)
        public static string BinaryFormatterDeserialize(string base64)
        {
            try
            {
                byte[] data = Convert.FromBase64String(base64);
                using (var ms = new MemoryStream(data))
                {
#pragma warning disable SYSLIB0011
                    var bf = new BinaryFormatter(); // ❌ Insecure deserialization
// ruleid: AIK_csharp_unsafe_serialization_formatters
                    object obj = bf.Deserialize(ms);
#pragma warning restore SYSLIB0011
                    return "Object deserialized (BinaryFormatter): " + (obj == null ? "(null)" : obj.ToString());
                }
            }
            catch (Exception ex)
            {
                return "Error (caught): " + ex.Message;
            }
        }

        void Read(Stream payload)
        {
            SerializationRecord rootObject = NrbfDecoder.Decode(payload);

            if (rootObject is PrimitiveTypeRecord primitiveRecord)
            {
            Console.WriteLine($"It was a primitive value: '{primitiveRecord.Value}'");
            }
            else if (rootObject is ClassRecord classRecord)
            {
            Console.WriteLine($"It was a class record of '{classRecord.TypeName.AssemblyQualifiedName}' type name.");
            }
        }

        static void Salvar()
        {
            FileStream stream = new FileStream("produtos.dat", FileMode.OpenOrCreate);
            BinaryFormatter encoder = new BinaryFormatter();
// todoruleid: AIK_csharp_unsafe_serialization_formatters
            encoder.Serialize(stream, produtos);

            stream.Close();
        }

        static void Carregar()
        {
            FileStream stream = new FileStream("produtos.dat", FileMode.OpenOrCreate);
            BinaryFormatter encoder = new BinaryFormatter();

            try
            {
                produtos = (List<IEstoque>)
// todoruleid: AIK_csharp_unsafe_serialization_formatters
                encoder.Deserialize(stream);

                if(produtos == null)
                {
                    produtos = new List<IEstoque>();
                }
            } 
            catch (Exception ex)
            {
                produtos = new List<IEstoque>();
            }

            stream.Close();
        }

// potential replacers
// see article: https://steven-giesel.com/blogPost/4271d529-5625-4b67-bd59-d121f2d8c8f6
        public List<Person> SerializeAndDeserializeSystemTextJson()
        {
// ok: AIK_csharp_unsafe_serialization_formatters
            var json = JsonSerializer.Serialize(People);
            return JsonSerializer.Deserialize<List<Person>>(json);
        }

        public List<Person> SerializeAndDeserializeMessagePack()
        {
// ok: AIK_csharp_unsafe_serialization_formatters
            var bytes = MessagePackSerializer.Serialize(People, ContractlessStandardResolver.Options);
            return MessagePackSerializer.Deserialize<List<Person>>(bytes, ContractlessStandardResolver.Options);
        }
// potential replacers - End

        // 15. SoapFormatter deserialization (also dangerous)
        public static string SoapFormatterDeserialize(string base64)
        {
            try
            {
                var data = Convert.FromBase64String(base64);
                using (var ms = new MemoryStream(data))
                {
#pragma warning disable SYSLIB0011
                    var sf = new SoapFormatter(); // ❌ insecure deserialization
// ruleid: AIK_csharp_unsafe_serialization_formatters
                    var obj = sf.Deserialize(ms);
#pragma warning restore SYSLIB0011
                    return "Object deserialized (SoapFormatter): " + (obj == null ? "(null)" : obj.ToString());
                }
            }
            catch (Exception ex)
            {
                return "Error (caught): " + ex.Message;
            }
        }
    }
}