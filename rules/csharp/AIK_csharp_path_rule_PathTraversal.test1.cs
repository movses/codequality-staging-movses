using System.IO;
using System;

using System.Xml;

namespace YourNamespace.Controllers
{
    [ApiController]
    [Route("[controller]")]
    public class YourController : Controller
    {
        private readonly IBlobService _blobService;

        // Inject your blob service through constructor
        public YourController(IBlobService blobService)
        {
            _blobService = blobService;
        }


        
        [HttpGet]
        [Route("testFileController")]
        [HasPermission(Permissions.PROFILE_SPEEDTEST)]
        public string DownloadFile(string filePath)
        {
            // Check if the file exists
            if (!File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ruleid: AIK_csharp_path_rule_PathTraversal
            var stream = new FileStream(filePath, FileMode.Open, FileAccess.Read, FileShare.Read);
            return "hello"
        }

        [HttpPost("parse")]
        public IActionResult ParseXml3(string xmlContent)
        {
                // ok: AIK_csharp_path_rule_PathTraversal
                XmlReader reader = XmlReader.Create(new StringReader(xmlContent));
                // ok: AIK_csharp_path_rule_PathTraversal
                Directory.Delete(new TextReader(xmlContent));
                // ok: AIK_csharp_path_rule_PathTraversal
                Directory.Delete(new Stream(xmlContent));
                // ok: AIK_csharp_path_rule_PathTraversal
                Directory.Delete(Path.GetFileName(xmlContent));
        }

        [HttpPost("parse")]
        public IActionResult ParseXml31(string xmlContent)
        {
                // ruleid: AIK_csharp_path_rule_PathTraversal
                Directory.Delete(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                Directory.GetFiles(xmlContent);
                FileInfo file = new FileInfo();
                // ruleid: AIK_csharp_path_rule_PathTraversal
                file.CopyTo(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                file.MoveTo(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                file.Replace(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.AppendAllLines(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.AppendAllLinesAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.AppendAllText(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.AppendAllTextAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.Create(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.Open(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.ReadAllLines(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.ReadAllLinesAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.ReadAllText(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.ReadAllTextAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.ReadLines(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.WriteAllBytes(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.WriteAllBytesAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.WriteAllLines(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.WriteAllLinesAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.WriteAllText(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.WriteAllTextAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.SetAccessControl(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.Reflection.Assembly.LoadFrom(xmlContent);

                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.AppendText(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.Copy(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.CreateText(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.Delete(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.Move(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.OpenRead(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.OpenText(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.OpenWrite(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.ReadAllBytes(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.ReadAllBytesAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                File.Replace(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                StreamReader.ctor(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                StreamWriter.ctor(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                FileStream.ctor(xmlContent);

                // ruleid: AIK_csharp_path_rule_PathTraversal
                Directory.Move(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                new FileInfo(xmlContent);
                // ok: AIK_csharp_path_rule_PathTraversal
                new FileInfo(xmlContent).Length;
        }
        
        [HttpPost("parse")]
        public IActionResult ParseXml32(string xmlContent)
        {
                // Typed metavariables to catch these cases don't work in our version of semgrep at the moment.
                // e.g., the following pattern should've catched such cases in taint mode:
                //
                // - pattern: XmlReader.Create(System.IO.StringReader $PARAM, ...)
                // - pattern: $PARAM
                // 
                // Even with the following constructor as a sanitizer + symbolic propagation turned on, it doesn't recognize what is passed
                // to XmlReader.Create(...)
                StringReader reader = new StringReader(xmlContent);
                // todook: AIK_csharp_path_rule_PathTraversal
                XmlReader reader = XmlReader.Create(xmlContent);
        }

        [HttpGet]
        [Route("testFileController")]
        [HasPermission(Permissions.PROFILE_SPEEDTEST)]
        public async Task<FileStreamResult> DownloadFile7(string filePath)
        {
            // Check if the file exists
            if (!File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ruleid: AIK_csharp_path_rule_PathTraversal
            var stream = new FileStream(filePath, FileMode.Open, FileAccess.Read, FileShare.Read);
            return File(stream, "application/octet-stream", Path.GetFileName(filePath));
        }

        public async Task<FileStreamResult> DownloadFile2(string filePath, string fileContent)
        {
            // Check if the file exists
            if (!File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ok: AIK_csharp_path_rule_PathTraversal
            var stream = File.WriteAllText(@"C:\static\partial_read.json", fileContent);
            return File(stream, "application/octet-stream", Path.GetFileName(filePath));
        }

        public async Task<FileStreamResult> DownloadFile2333(string filePath, string fileContent)
        {
            // Check if the file exists
            if (!File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ruleid: AIK_csharp_path_rule_PathTraversal
            var stream = File.WriteAllText(filePath, fileContent);
            return File(stream, "application/octet-stream", Path.GetFileName(filePath));
        }

        public async Task<FileStreamResult> DownloadFile2(string filePath)
        {
            // Check if the file exists
            if (!File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ok: AIK_csharp_path_rule_PathTraversal
            var stream = new FileStream("/etc/passwd", FileMode.Open, FileAccess.Read, FileShare.Read);
            return File(stream, "application/octet-stream", Path.GetFileName(filePath));
        }

        public async Task<FileStreamResult> DownloadFile3(string filePath)
        {
            // Check if the file exists
            if (!File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ruleid: AIK_csharp_path_rule_PathTraversal
            var stream = new FileStream("/etc/" + filePath, FileMode.Open, FileAccess.Read, FileShare.Read);
            return File(stream, "application/octet-stream", Path.GetFileName(filePath));
        }

         public async Task<FileStreamResult> DownloadFile4(string filePath)
        {
            // Check if the file exists
            if (!File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ok: AIK_csharp_path_rule_PathTraversal
            XmlReader reader = reader.Create(new StringReader(filePath), settings, context);
            return File(stream, "application/octet-stream", Path.GetFileName(filePath));
        }

        public static string GetNameTest(string file)
        {
            // ruleid: AIK_csharp_path_rule_PathTraversal
            var stream = File.WriteAllText(file, fileContent);
            // ok: AIK_csharp_path_rule_PathTraversal
            var stream2 = File.WriteAllText(Path.GetFileName(file), fileContent);
            return "Added new sanitizer";
        }

 	public static string GetNameTest2(string file)
        {
	    var resolvedFile = Path.GetFileName(file);
            // ok: AIK_csharp_path_rule_PathTraversal
            var stream = File.WriteAllText(resolvedFile, fileContent);
            // ruleid: AIK_csharp_path_rule_PathTraversal
            var stream2 = File.WriteAllText(file, fileContent);
            return "Added new sanitizer";
        }
    }
}




namespace Services.Dataroom.EntityFramework.Migrations.Scripts
{
    [ExcludeFromCodeCoverage]
	public static class CustomScript
	{
		public static void Run(string fileName, MigrationBuilder migrationBuilder)
		{
			var rootPath = Path.GetDirectoryName(Assembly.GetExecutingAssembly().Location);
			var scriptPath = Path.Combine(rootPath, "Migrations", "Scripts", fileName);
			
			// ruleid: AIK_csharp_path_rule_PathTraversal
            migrationBuilder.Sql(File.ReadAllText(scriptPath));
		}
	}
}

namespace KBC.Utilities
{
    public static class XmlServices
    {
        public static XmlDocument Load(Stream stream)
        {
            var settings = new XmlReaderSettings
            {
                DtdProcessing = DtdProcessing.Prohibit,
                XmlResolver = null
            };
            // ok: AIK_csharp_path_rule_PathTraversal
            using (var reader = XmlReader.Create(stream, settings))
            {
                var xmlDoc = new XmlDocument { XmlResolver = null };
                xmlDoc.Load(reader);
                return xmlDoc;
            }
        }
    }
}
