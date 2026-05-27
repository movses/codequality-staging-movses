// License: LGPL-3.0 License (c) security-code-scan
using System.Xml;

namespace consoleAppDNF4.CSharp.Injection
{
    internal class XXEInjection : IScenarioRunner
    {
        private string _payloadRender;
        private object configuration;
        public Dictionary<string, List<MappingItem>> GetProductMappings()
        {
            var dictionary = new Dictionary<string, List<MappingItem>>();

            var doc = new XmlDocument();
            // ruleid: AIK_csharp_xxe_injection
            doc.Load(this.configuration.Mappings);
        }

        public XXEInjection(string XMLPayloadRender, object configuration)
        {
            _payloadRender = XMLPayloadRender;
            this.configuration = configuration;
        }

        /// <summary>
        /// return list of columns defined by XML Payload Render xml
        /// </summary>
        /// <returns>List of DataColumns</returns>
        private List<DataColumn> GetDataColumns()
        {
            List<DataColumn> dcs = new List<DataColumn>();

            if (!string.IsNullOrEmpty(_payloadRender))
            {
                XmlDocument doc = new XmlDocument();
                // Works with taint intrafile active
                // ruleid: AIK_csharp_xxe_injection
                doc.LoadXml(_payloadRender);
            }
        }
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

        // our very own, non-anonymized, case from firewall-dotnet
        private static async Task ProcessMultipartFormDataAsync(Stream body, string boundary, IDictionary<string, string> result)
        {
            var reader = new MultipartReader(boundary, body);
            MultipartSection section = null;
            int sectionIndex = 0;

            while ((section = await reader.ReadNextSectionAsync()) != null)
            {
                var contentDisposition = section.GetContentDispositionHeader();
                if (contentDisposition != null)
                {
                    if (section.ContentType == "application/json")
                    {
                        using (JsonDocument document = await JsonDocument.ParseAsync(section.Body))
                        {
                            FlattenJson(result, document.RootElement, $"body.section.{sectionIndex}");
                        }
                    }
                    else if (section.ContentType == "application/xml" || section.ContentType == "text/xml")
                    {
                        using (var xmlReader = XmlReader.Create(section.Body, new XmlReaderSettings { Async = true, DtdProcessing = DtdProcessing.Ignore }))
                        {
                            var xmlDoc = new XmlDocument();
                            xmlDoc.Load(xmlReader);
                            FlattenXml(result, xmlDoc.DocumentElement, $"body.section.{sectionIndex}");
                        }
                    }
                    else if (contentDisposition.IsFileDisposition())
                    {
                        var fileName = contentDisposition.FileName.Value;
                        var fileSize = section.Body.Length / 1024 / 1024;
                        var fileContent = fileSize < 1 ? await section.ReadAsStringAsync() : $"File size: {fileSize} MB";
                        result[$"body.section.{sectionIndex}.file.{fileName}"] = fileContent;
                    }
                    else if (contentDisposition.IsFormDisposition())
                    {
                        var formField = contentDisposition.Name.Value;
                        using (var formReader = new StreamReader(section.Body))
                        {
                            result[$"body.section.{sectionIndex}.{formField}"] = await section.ReadAsStringAsync();
                        }
                    }
                }
                sectionIndex++;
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
                // ruleid: AIK_csharp_xxe_injection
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

        [HttpPost("rss/aggregate")]
        public async Task<IActionResult> AggregateRssFeeds([FromBody] RssAggregation request)
        {
            var results = new List<object>();

            foreach (var feedUrl in request.FeedUrls)
            {
                try
                {
                    var response = await _unsafeClient.GetAsync(feedUrl);
                    var xml = await response.Content.ReadAsStringAsync();

                    var settings = new XmlReaderSettings
                    {
                        DtdProcessing = DtdProcessing.Parse,
                        XmlResolver = new XmlUrlResolver(),
                        MaxCharactersFromEntities = long.MaxValue
                    };

                    using var stringReader = new StringReader(xml);
// ruleid: AIK_csharp_xxe_injection
                    using var xmlReader = XmlReader.Create(stringReader, settings);

                    var feed = SyndicationFeed.Load(xmlReader);

                }
                catch (Exception ex)
                {
                    results.Add(new { error = ex.Message });
                }
            }

            return Ok(new { feeds = results, totalProcessed = request.FeedUrls.Count });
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

        public IActionResult XXE()
        {
            string xml = RequestUtils.GetIfDefined(Request, "xml");

            if (xml.Length <= 0)
            {
                @ViewData["result"] = "upload your request";
            }
            else
            {
                var resolver = new XmlUrlResolver();
                resolver.Credentials = CredentialCache.DefaultCredentials;
                var xmlDoc = new XmlDocument();
                xmlDoc.XmlResolver = resolver;

                try
                {
                    // ruleid: AIK_csharp_xxe_injection
                    xmlDoc.LoadXml(xml);
                    // ruleid: AIK_csharp_xxe_injection
                    xmlDoc.Load(xml);
                }
                catch (Exception)
                {
                }

                Show("Results of your request: " + string.Empty);

                foreach (XmlNode xn in xmlDoc)
                {
                    if (xn.Name == "user") Show("Results of your request: " + _javaScriptEncoder.Encode(xn.InnerText));
                }
            }

            group.MapPost("/parse-xml", async (HttpRequest request) =>
            {
                using var reader = new StreamReader(request.Body);
                var xmlContent = await reader.ReadToEndAsync();

                var xmlDoc = new XmlDocument();
                xmlDoc.XmlResolver = new XmlUrlResolver();
                    // ruleid: AIK_csharp_xxe_injection
                xmlDoc.LoadXml(xmlContent);

                return Results.Ok(new { root = xmlDoc.DocumentElement?.Name, content = xmlDoc.InnerText });
            });

            return View();
        }

    }
}

namespace consoleAppDNF4.CSharp.Injection
{
    internal class XXEInjection : IScenarioRunner
    {
        private static readonly XmlReaderSettings settings = new()
        {
            DtdProcessing = DtdProcessing.Prohibit,
        };
        private void ReadOutXML2(string[] args)
        {

            // ok: AIK_csharp_xxe_injection
            XmlReader.Create(args, settings);

        }

    }
}