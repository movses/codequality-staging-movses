using Microsoft.AspNetCore.Mvc;
using System;
using System.IO;
using System.Threading.Tasks;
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
            if (!System.IO.File.Exists(filePath))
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
        }
        
        [HttpPost("parse")]
        public IActionResult ParseXml3(string xmlContent)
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

        [HttpPost("parse")]
        public IActionResult ParseXml2(string xmlContent)
        {
                // ruleid: AIK_csharp_path_rule_PathTraversal
                XmlReader reader = XmlReader.Create(xmlContent);
        }


        [HttpGet]
        [Route("testFileController")]
        [TestCase("hello.xml", TestName = "Hello")]
        [HasPermission(Permissions.PROFILE_SPEEDTEST)]
        public string DownloadFile2(string filePath)
        {
            // Check if the file exists
            if (!System.IO.File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ok: AIK_csharp_path_rule_PathTraversal
            var stream = new FileStream(filePath, FileMode.Open, FileAccess.Read, FileShare.Read);
            return "hello"
        }

        [HttpGet]
        [Route("testFileController")]
        [HasPermission(Permissions.PROFILE_SPEEDTEST)]
        public async Task<FileStreamResult> DownloadFile(string filePath)
        {
            // Check if the file exists
            if (!System.IO.File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ruleid: AIK_csharp_path_rule_PathTraversal
            var stream = new FileStream(filePath, FileMode.Open, FileAccess.Read, FileShare.Read);
            return File(stream, "application/octet-stream", Path.GetFileName(filePath));
        }

        public async Task<FileStreamResult> DownloadFile(string filePath)
        {
            // Check if the file exists
            if (!System.IO.File.Exists(filePath))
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
            if (!System.IO.File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ok: AIK_csharp_path_rule_PathTraversal
            var stream = System.IO.File.WriteAllText(@"C:\static\partial_read.json", fileContent);
            return File(stream, "application/octet-stream", Path.GetFileName(filePath));
        }

        public async Task<FileStreamResult> DownloadFile2333(string filePath, string fileContent)
        {
            // Check if the file exists
            if (!System.IO.File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ruleid: AIK_csharp_path_rule_PathTraversal
            var stream = System.IO.File.WriteAllText(filePath, fileContent);
            return File(stream, "application/octet-stream", Path.GetFileName(filePath));
        }

        public async Task<FileStreamResult> DownloadFile2(string filePath)
        {
            // Check if the file exists
            if (!System.IO.File.Exists(filePath))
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
            if (!System.IO.File.Exists(filePath))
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
            if (!System.IO.File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ok: AIK_csharp_path_rule_PathTraversal
            XmlReader reader = reader.Create(new StringReader(filePath), settings, context);
            return File(stream, "application/octet-stream", Path.GetFileName(filePath));
        }

         public async Task<FileStreamResult> DownloadFile5(string filePath)
        {
            // Check if the file exists
            if (!System.IO.File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ruleid: AIK_csharp_path_rule_PathTraversal
            XmlReader reader = XmlReader.Create(filePath, settings, context);
            return File(stream, "application/octet-stream", Path.GetFileName(filePath));
        }
        public static string GetNameTest(string file)
        {
            // ruleid: AIK_csharp_path_rule_PathTraversal
            var stream = System.IO.File.WriteAllText(file, fileContent);
            // ok: AIK_csharp_path_rule_PathTraversal
            var stream2 = System.IO.File.WriteAllText(Path.GetFileName(file), fileContent);
            return "Added new sanitizer";
        }

 	public static string GetNameTest2(string file)
        {
	    var resolvedFile = Path.GetFileName(file);
            // ok: AIK_csharp_path_rule_PathTraversal
            var stream = System.IO.File.WriteAllText(resolvedFile, fileContent);
            // ruleid: AIK_csharp_path_rule_PathTraversal
            var stream2 = System.IO.File.WriteAllText(file, fileContent);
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
