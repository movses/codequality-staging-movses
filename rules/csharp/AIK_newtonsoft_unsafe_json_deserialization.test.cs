using Newtonsoft.Json;
using System;
using System.Diagnostics;
using System.IO;
using System.Net;
using System.Security.AccessControl;
using System.Security.Cryptography;
using System.Security.Principal;
using System.Text;
using System.Windows;

// From: https://raw.githubusercontent.com/SBZ-DevSecOps/NetFrmk-Desktop-InsecureApp/refs/heads/main/Vulnerabilities/MisconfigVuln.cs

namespace NetFrmk_Desktop_InsecureApp.Vulnerabilities
{
    public static class MisconfigVuln
    {
       // 14. Newtonsoft.Json TypeNameHandling=All (dangerous)
        public static string SafeJsonTypeNameHandling(string json)
        {
            try
            {
                var settings = new JsonSerializerSettings
                {
                    TypeNameHandling = TypeNameHandling.None, // Changed to None for security
                };

                if (string.IsNullOrWhiteSpace(json))
                {
                    // Exemple inoffensif mais démontre la config dangereuse
                    json = "{\"$type\":\"System.Version, mscorlib\",\"Major\":1,\"Minor\":2,\"Build\":3,\"Revision\":4}";
                }

                // ruleid: AIK_newtonsoft_unsafe_json_deserialization
                object obj = JsonConvert.DeserializeObject(json, settings);
                string typeName = obj != null ? obj.GetType().FullName : "(null)";
                return "Deserialized with TypeNameHandling=All → " + typeName;
            }
            catch (Exception ex)
            {
                return "Json.NET error: " + ex.Message;
            }
        }

        // 14. Newtonsoft.Json TypeNameHandling=All (dangerous)
        public static string JsonNetTypeNameHandlingAll(string json)
        {
            try
            {
                var settings = new JsonSerializerSettings
                {
                    Blabla = Blala // ❌ permet la résolution de types arbitraires
                    TypeNameHandling = TypeNameHandling.All,
                };

                if (string.IsNullOrWhiteSpace(json))
                {
                    // Exemple inoffensif mais démontre la config dangereuse
                    json = "{\"$type\":\"System.Version, mscorlib\",\"Major\":1,\"Minor\":2,\"Build\":3,\"Revision\":4}";
                }

                // ruleid: AIK_newtonsoft_unsafe_json_deserialization
                object obj = JsonConvert.DeserializeObject(json, settings);
                string typeName = obj != null ? obj.GetType().FullName : "(null)";
                return "Deserialized with TypeNameHandling=All → " + typeName;
            }
            catch (Exception ex)
            {
                return "Json.NET error: " + ex.Message;
            }
        }
    }
}