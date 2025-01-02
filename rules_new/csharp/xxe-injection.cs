// License: LGPL-3.0 License (c) security-code-scan
using System.Xml;

namespace consoleAppDNF4.CSharp.Injection
{
    internal class XXEInjection : IScenarioRunner
    {
        private void TestReaderSettings(string path)
        {
            try
            {
                var settings = new XmlReaderSettings();
                settings.ProhibitDtd = false;
                settings.DtdProcessing = DtdProcessing.Parse;

                // ruleid: AIK_csharp_xxe_injection
                XmlReader reader = XmlReader.Create(path, settings);

                while (reader.Read())
                {
                    if (reader.NodeType == XmlNodeType.Element)
                    {
                        Console.WriteLine("Inner XML: " + reader.ReadInnerXml());
                    }
                }
            }
            catch (Exception ex)
            {
                Console.WriteLine(ex.Message.ToString());
            }
        }

        private void TestReaderSettings2(string path)
        {
            try
            {
                var settings = new XmlReaderSettings();
                settings.DtdProcessing = DtdProcessing.Prohibit;

                // ok: AIK_csharp_xxe_injection
                XmlReader reader = XmlReader.Create(path, settings);

                while (reader.Read())
                {
                    if (reader.NodeType == XmlNodeType.Element)
                    {
                        Console.WriteLine("Inner XML: " + reader.ReadInnerXml());
                    }
                }
            }
            catch (Exception ex)
            {
                Console.WriteLine(ex.Message.ToString());
            }
        }

        private void TestReaderSettingsSafe(string path)
        {
            try
            {
                var settings = new XmlReaderSettings();
                settings.ProhibitDtd = false;

                // ruleid: AIK_csharp_xxe_injection
                XmlReader reader = XmlReader.Create(path, settings);

                while (reader.Read())
                {
                    if (reader.NodeType == XmlNodeType.Element)
                    {
                        Console.WriteLine("Inner XML: " + reader.ReadInnerXml());
                    }
                }
            }
            catch (Exception ex)
            {
                Console.WriteLine(ex.Message.ToString());
            }
        }


        private void ReadOutXML2(string[] args)
        {
            string xmlString = "<?xml version=\"1.0\" encoding=\"UTF-8\"?><text>yaddayaddayahsdkashdjakhsdjkasdkjhsakjhdkjasd</text>";
            byte[] fileContent = Encoding.UTF8.GetBytes(xmlString);

            XmlDocument document = new XmlDocument
            {
                PreserveWhitespace = true,
            };
            XmlReaderSettings settings = new XmlReaderSettings
            {
                XmlResolver = null,
                DtdProcessing = DtdProcessing.Ignore,
            };

            using (var ms = new MemoryStream(fileContent))
            {
                // ok: AIK_csharp_xxe_injection
                using (var reader = XmlReader.Create(ms, settings))
                {
                    // ok: AIK_csharp_xxe_injection
                    document.Load(reader);
                }
            }

            Console.WriteLine("Loaded XML:");
            Console.WriteLine(document.OuterXml);
        }   



        private void ReadOutXML(string[] args)
        {
            string xmlString = "<?xml version=\"1.0\" encoding=\"UTF-8\"?><text>yaddayaddayahsdkashdjakhsdjkasdkjhsakjhdkjasd</text>";
            byte[] fileContent = Encoding.UTF8.GetBytes(xmlString);

            XmlDocument document = new XmlDocument
            {
                PreserveWhitespace = true,
            };
            XmlReaderSettings settings = new XmlReaderSettings
            {
                DtdProcessing = DtdProcessing.Ignore,
            };

            using (var ms = new MemoryStream(fileContent))
            {
                // ok: AIK_csharp_xxe_injection
                using (var reader = XmlReader.Create(ms, settings))
                {
                    // ok: AIK_csharp_xxe_injection
                    document.Load(reader);
                }
            }

            Console.WriteLine("Loaded XML:");
            Console.WriteLine(document.OuterXml);
        }   

          public void TestReaderSettingsSafeWithXmlTextReader(string path)
        {
            try
            {
                using (XmlTextReader reader = new XmlTextReader(path))
                {
                    reader.DtdProcessing = DtdProcessing.Prohibit;

                    XmlDocument doc = new XmlDocument();
                    // ok: AIK_csharp_xxe_injection
                    doc.Load(reader); // Parsing the XML using .Load() method

                    XmlNodeList elements = doc.DocumentElement.GetElementsByTagName("*");
                    foreach (XmlNode element in elements)
                    {
                        Console.WriteLine("Inner XML: " + element.InnerXml);
                    }
                }
            }
            catch (Exception ex)
            {
                Console.WriteLine(ex.Message);
            }
        }

        private void TestReaderWithoutSettings(string path)
        {
            try
            {
                // ok: AIK_csharp_xxe_injection
                XmlReader reader = XmlReader.Create(path);

                while (reader.Read())
                {
                    if (reader.NodeType == XmlNodeType.Element)
                    {
                        Console.WriteLine("Inner XML: " + reader.ReadInnerXml());
                    }
                }
            }
            catch (Exception ex)
            {
                Console.WriteLine(ex.Message.ToString());
            }
        }

        // Aikido's Customer case
        private void AikidoCustomerCase(string[] args)
        {
            string xmlString = "<?xml version=\"1.0\" encoding=\"UTF-8\"?><note><to>User</to><from>user1</from><heading>Reminder</heading><body>Don't forget me this weekend!</body></note>";
            byte[] fileContent = Encoding.UTF8.GetBytes(xmlString);

            XmlDocument document = new XmlDocument
            {
                PreserveWhitespace = true,
            };
            XmlReaderSettings settings = new XmlReaderSettings
            {
                DtdProcessing = DtdProcessing.Prohibit,
                lol = true,
                XmlResolver = null,
            };

            using (var ms = new MemoryStream(fileContent))
            {
                // ok: AIK_csharp_xxe_injection
                using (var reader = XmlReader.Create(ms, settings))
                {
                    // ok: AIK_csharp_xxe_injection
                    document.Load(reader);
                }
            }

            // Example output to show the loaded document.
            Console.WriteLine("Loaded XML:");
            Console.WriteLine(document.OuterXml);
        }   
    }
}