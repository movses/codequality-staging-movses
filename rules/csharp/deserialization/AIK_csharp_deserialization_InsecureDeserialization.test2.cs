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
    public class Account
    {
        public string Email { get; set; }
        public bool Active { get; set; }
        public DateTime CreatedDate { get; set; }
        public IList<string> Roles { get; set; }
    }

    public class Movie
    {
        public string Name { get; set; }
        public int Year { get; set; }
    }

    public static class UnsafeApiVuln
    {

        public static void ReadObject(string fileName)
        {
            Console.WriteLine("Deserializing an instance of the object.");
            FileStream fs = new FileStream(fileName,
            FileMode.Open);
            XmlDictionaryReader reader =
                XmlDictionaryReader.CreateTextReader(fs, new XmlDictionaryReaderQuotas());
            NetDataContractSerializer ser = new NetDataContractSerializer();
            // newtonsoft safe examples
            JsonSerializer serializer = new JsonSerializer();
            // ok: AIK_csharp_deserialization_InsecureDeserialization
            Movie movie2 = (Movie)serializer.Deserialize(fs, typeof(Movie));
            // ok: AIK_csharp_deserialization_InsecureDeserialization
            Account account = JsonConvert.DeserializeObject<Account>(fs);
            // ruleid: AIK_csharp_deserialization_InsecureDeserialization
            Person deserializedPerson =
                (Person)ser.ReadObject(reader, true);
            fs.Close();
            Console.WriteLine(String.Format("{0} {1}, ID: {2}",
            deserializedPerson.FirstName, deserializedPerson.LastName,
            deserializedPerson.ID));
        }

        private NetDataContractSerializer GetSerializer(FileStream fs)
        {
            var serilizer = new NetDataContractSerializer();
            serilizer.Binder = new DefaultMessageSerlilizer.IlMergeBinder();
            // ok: AIK_csharp_deserialization_InsecureDeserialization
            return serilizer.Serialize(fs);
        }

        private static void Serialize(List<string> customers, FileStream fs)
        {
            BinaryFormatter BF = new BinaryFormatter();
            try
            {
                // ruleid: AIK_csharp_deserialization_InsecureDeserialization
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
                // ruleid: AIK_csharp_deserialization_InsecureDeserialization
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
                                                    // ruleid: AIK_csharp_deserialization_InsecureDeserialization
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

        // potential replacers
        // see article: https://steven-giesel.com/blogPost/4271d529-5625-4b67-bd59-d121f2d8c8f6
        public List<Person> SerializeAndDeserializeSystemTextJson()
        {
            // ok: AIK_csharp_deserialization_InsecureDeserialization
            var json = JsonSerializer.Serialize(People);
            return JsonSerializer.Deserialize<List<Person>>(json);
        }

        public List<Person> SerializeAndDeserializeMessagePack()
        {
            // ok: AIK_csharp_deserialization_InsecureDeserialization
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
                                                  // ruleid: AIK_csharp_deserialization_InsecureDeserialization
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