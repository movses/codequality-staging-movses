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
                XmlReader reader = XmlReader.Create(new System.IO.StringReader(xmlContent));
                // ok: AIK_csharp_path_rule_PathTraversal
                Directory.Delete(new System.IO.TextReader(xmlContent));
                // ok: AIK_csharp_path_rule_PathTraversal
                Directory.Delete(new System.IO.Stream(xmlContent));
                // ok: AIK_csharp_path_rule_PathTraversal
                Directory.Delete(System.IO.Path.GetFileName(xmlContent));
                Microsoft.Extensions.FileProviders.PhysicalFileProvider prov = new Microsoft.Extensions.FileProviders.PhysicalFileProvider();
                var res = prov.GetFileInfo(xmlContent);
                // ok: AIK_csharp_path_rule_PathTraversal
                Directory.Delete(res);
                System.Web.HttpServerUtility ut = new System.Web.HttpServerUtility();
                var res1 = ut.MapPath(xmlContent);
                // ok: AIK_csharp_path_rule_PathTraversal
                Directory.Delete(res1);
                System.Web.HttpServerUtilityBase ut1 = new System.Web.HttpServerUtilityBase();
                var res2 = ut1.MapPath(xmlContent);
                // ok: AIK_csharp_path_rule_PathTraversal
                Directory.Delete(res2);
                System.Web.HttpRequest ut2 = new System.Web.HttpRequest();
                var res3 = ut2.MapPath(xmlContent);
                // ok: AIK_csharp_path_rule_PathTraversal
                Directory.Delete(res3);
        }

        [HttpPost("parse")]
        public IActionResult ParseXml3(string xmlContent, string xmlContent2)
        {
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.Directory.Delete(Request.QueryString["id"]);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.Directory.GetFiles(Request["id"]);
                System.IO.FileInfo file = new System.IO.FileInfo();
                // ruleid: AIK_csharp_path_rule_PathTraversal
                file.CopyTo(Request.Body);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                file.MoveTo(Request.Form["id"]);
                // ok: AIK_csharp_path_rule_PathTraversal
                file.MoveTo(Request.Harmless["id"]);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                file.Replace(Request.Params["id"]);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.AppendAllLines(Request.Query["id"]);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.AppendAllLinesAsync(Request.Headers["id"]);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.AppendAllText(Request.Cookies["id"]);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.AppendAllTextAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.Create(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.Open(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.ReadAllLines(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.ReadAllLinesAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.ReadAllText(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.ReadAllTextAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.ReadLines(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.WriteAllBytes(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.WriteAllBytesAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.WriteAllLines(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.WriteAllLinesAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.WriteAllText(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.WriteAllTextAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.SetAccessControl(xmlContent);

                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.Reflection.Assembly.LoadFrom(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.Reflection.Assembly.LoadFile(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.Reflection.Assembly.ReflectionOnlyLoadFrom(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.Reflection.Assembly.UnsafeLoadFrom(xmlContent);


                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.AppendText(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.Copy(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.CreateText(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.Delete(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.Move(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.OpenRead(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.OpenText(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.OpenWrite(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.ReadAllBytes(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.ReadAllBytesAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.File.Replace(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.StreamReader.ctor(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.StreamWriter.ctor(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.FileStream.ctor(xmlContent);

                System.Net.WebClient client = new System.Net.WebClient();
                // ruleid: AIK_csharp_path_rule_PathTraversal
                client.DownloadFile(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                client.DownloadFileAsync(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                client.DownloadFileTaskAsync(xmlContent);

                System.IO.Compression.ZipFileExtensions ext = new System.IO.Compression.ZipFileExtensions();
                // ruleid: AIK_csharp_path_rule_PathTraversal
                ext.CreateEntryFromFile(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                ext.ExtractToFile(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                ext.ExtractToDirectory(xmlContent);

                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.IO.Directory.Move(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                new System.IO.FileInfo(xmlContent);

                // ruleid: AIK_csharp_path_rule_PathTraversal
                System.AppDomain.AppendPrivatePath(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                new System.Web.Mvc.FilePathResult(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                new Microsoft.AspNetCore.Mvc.PhysicalFileResult(xmlContent);

                Microsoft.AspNetCore.Mvc.RazorPages.PageModel mod = new Microsoft.AspNetCore.Mvc.RazorPages.PageModel();
                // ruleid: AIK_csharp_path_rule_PathTraversal
                mod.PhysicalFile(xmlContent);
                System.Web.UI.WebControls.FileUpload f = new System.Web.UI.WebControls.FileUpload();
                // ruleid: AIK_csharp_path_rule_PathTraversal
                f.SaveAs(xmlContent);
                System.Web.HttpResponse res = new System.Web.HttpResponse();
                // ruleid: AIK_csharp_path_rule_PathTraversal
                res.TransmitFile(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                res.WriteFile(xmlContent);
                System.Web.HttpResponseBase resb = new System.Web.HttpResponseBase();
                // ruleid: AIK_csharp_path_rule_PathTraversal
                resb.TransmitFile(xmlContent);
                // ruleid: AIK_csharp_path_rule_PathTraversal
                resb.WriteFile(xmlContent);


                group.MapGet("/download", (string filename) =>
                {
                    var filePath = Path.Combine("/uploads", filename);
                    if (File.Exists(filePath))
                    {
                        // ruleid: AIK_csharp_path_rule_PathTraversal
                        return Results.File(filePath);
                    }
                    return Results.NotFound();
                });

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

        [HttpPost("parse")]
        public IActionResult ParseXml21(string xmlContent)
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

        public async Task<FileStreamResult> DownloadFile3(string filePath)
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

        public async Task<FileStreamResult> DownloadFile21(string filePath, string fileContent)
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

        public async Task<FileStreamResult> DownloadFile23(string filePath)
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

        public async Task<FileStreamResult> DownloadFile34(string filePath)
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
        public string ReadFile(string Path)
        {
            if (Path == null || Path.Contains("../") || Path.Contains(@"..\"))
            {
                throw new ArgumentException("Invalid file path");
            }
            // ok: AIK_csharp_path_rule_PathTraversal
            return System.IO.File.ReadAllText(Path);
        }
        public string ReadFile(string Path)
        {
            if (!Path.Contains("../") && !Path.Contains(@"..\"))
            {
                // ok: AIK_csharp_path_rule_PathTraversal
                return System.IO.File.ReadAllText(Path);
            }
        }
        public string ReadFile(string Path)
        {
            if (Path.Contains("../"))
            {
                throw new ArgumentException("Invalid file path");
            }
            // ok: AIK_csharp_path_rule_PathTraversal
            return System.IO.File.ReadAllText(Path);
        }
        public string ReadFile(string Path)
        {
            if (!Path.Contains("../"))
            {
                // ok: AIK_csharp_path_rule_PathTraversal
                return System.IO.File.ReadAllText(Path);
            }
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
