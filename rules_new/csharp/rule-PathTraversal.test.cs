using Microsoft.AspNetCore.Mvc;
using System;
using System.IO;
using System.Threading.Tasks;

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
            // ok: AIK_csharp_path_rule_PathTraversal
            var size = new FileInfo(filePath).Length;
            // ruleid: AIK_csharp_path_rule_PathTraversal
        	File.WriteAllText(filePath, JsonSerializer.Serialize("test"));
            // Check if the file exists
            if (!System.IO.File.Exists(filePath))
            {
                return NotFound("File not found.");
            }

            // ruleid: AIK_csharp_path_rule_PathTraversal
            var stream = new FileStream("/etc/" + filePath, FileMode.Open, FileAccess.Read, FileShare.Read);
            return File(stream, "application/octet-stream", Path.GetFileName(filePath));
        }

        private void SaveClientListJson(IEnumerable<Client> aClientList) {
            // ok: AIK_csharp_path_rule_PathTraversal
        	File.WriteAllText("ep_clients.json", JsonSerializer.Serialize(aClientList));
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
