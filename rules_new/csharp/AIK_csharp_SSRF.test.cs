using Grpc.Core;
using GrpcGreeter;
using System.Data;
using System.Net.Http;

namespace GrpcGreeter.Services
{
    public class GreeterService : Controller
    {
      private readonly ILogger<GreeterService> _logger;
      private readonly HttpClient _httpClient;
      private const string Resource = "external/siblingModeration";

      public GreeterService(ILogger<GreeterService> logger)
      {
          _logger = logger;
          _httpClient = new HttpClient();
      }

      public override Task<HelloReply> SayHello(HelloRequest request, ServerCallContext context)
      {
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, request.Name));
        // ok: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "request.Name"));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "request.Name" + request.Name));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "https://google.com/" + request.Name));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "com/" + request.Name));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "/com/" + request.Name));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "//" + request.Name));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "https://" + request.Name));
        // ok: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "https://" + (bool) request.Name));
        // ok: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "https://" + Double.TryParseExact(request.Name)));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, $"HTTPS://google.com/{request.Name}"));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, $"https://{request.Name}"));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, $"HTTPS://{request.Name}"));
        String notBad = "notBad"
        // ok: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, $"HTTPS://{notBad}/"));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, $"HTTPS/{request.Name}"));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, $"/test/{request.Name}/test/{request.SirName}"));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "com/" + request.Name + "/com/" + request.Name));
        // ruleid: AIK_csharp_SSRF
        SUT.Request = new HttpRequestMessage(HttpMethod.Get, new Uri($"https://localhost/search?{request.SirName}"));
        // ruleid: AIK_csharp_SSRF
        SUT.Request = new HttpRequestMessage(HttpMethod.Get, new Uri($"https://localhost/search?blabal={request.SirName}"));
        // ok: AIK_csharp_SSRF
        SUT.Request = new HttpRequestMessage(HttpMethod.Get, new Uri($"https://localhost/search?blabal=blbl&{}=balbla"));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.GetAsync($"{Resource}/children?Year={request.SirName}&Month={request.Name}");
        // ruleid: AIK_csharp_SSRF
        await _httpClient.GetAsync($"{request.SirName}/children?Year={request.SirName}&Month={request.Name}");
        // ruleid: AIK_csharp_SSRF
        await _httpClient.GetAsync($"/v1/services{request}");

        return Task.FromResult(new HelloReply
        {
          Message = "Hello " + request.Name
        });
      }

      public override async Task StreamingFromServer(
        ExampleRequest request,
        IServerStreamWriter<ExampleResponse> responseStream,
        ServerCallContext context
      )
      {
        HttpClient client = new HttpClient();
        // ruleid: AIK_csharp_SSRF
        await client.GetAsync(request.Name);

        // ok: AIK_csharp_SSRF
        await client.GetAsync(inputVal123);

        return Task.FromResult(new HelloReply
        {
          Message = "Hello " + request.Name
        });
      }

      public override async Task<ExampleResponse> StreamingFromClient(
        IAsyncStreamReader<ExampleRequest> requestStream,
        ServerCallContext context
      )
      {
        await foreach (var message in requestStream.ReadAllAsync())
        {
            HttpClient client = new HttpClient();
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(message);

            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(new Uri(message));

            // ruleid: AIK_csharp_SSRF
            await client.PostAsync(new Uri(message));

            // ruleid: AIK_csharp_SSRF
            await client.GetStringAsync(foobar(message));
        }
        return new ExampleResponse();
      }

            public override Task<HelloReply> SayHello(HelloRequest request, ServerCallContext context)
           {
             // ruleid: AIK_csharp_SSRF
             await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, String.Format("https://{0}/yo", request.Name)));
             // ruleid: AIK_csharp_SSRF
             await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, String.Format("https://google.com/yo", request.Name)));

             return Task.FromResult(new HelloReply
             {
               Message = "Hello " + request.Name
             });
           }

           public override async Task StreamingFromServer(
             ExampleRequest request,
             IServerStreamWriter<ExampleResponse> responseStream,
             ServerCallContext context
           )
           {
             HttpClient client = new HttpClient();
             // ruleid: AIK_csharp_SSRF
             await client.GetAsync(String.Format("https://{0}/yo", request.Name));

             // ok: AIK_csharp_SSRF
             await client.GetAsync(String.Format("https://{0}/yo", inputVal123));
             // ruleid: AIK_csharp_SSRF
             await client.GetAsync(String.Format("https://www.google.com/{0}/yo", request.Name));

             return Task.FromResult(new HelloReply
             {
               Message = "Hello " + request.Name
             });
           }

           public override async Task<ExampleResponse> StreamingFromClient(
             IAsyncStreamReader<ExampleRequest> requestStream,
             ServerCallContext context
           )
           {
             await foreach (var message in requestStream.ReadAllAsync())
             {
                 HttpClient client = new HttpClient();
                 // ruleid: AIK_csharp_SSRF
                 await client.PutAsync(String.Format("https://{0}/yo", message));

                 // ruleid: AIK_csharp_SSRF
                 await client.PutAsync(new Uri(String.Format("//{0}/yo", message)));

                 // ruleid: AIK_csharp_SSRF
                 await client.PutAsync(new Uri(String.Format("{0}/yo", message)));

                 // okTODO works for other regex engines but not in Semgrep: AIK_csharp_SSRF
                 //await client.GetStringAsync(foobar(String.Format("path/{0}/yo", message)));
             }
             return new ExampleResponse();
           }
         }

     class Utils:Controller
     {

       private readonly HttpClient _httpClient;

       public Utils(YourDbContext context)
       {
         _httpClient = new HttpClient();
       }

       private IActionResult Test1(string inputVal)
       {
         // ruleid: AIK_csharp_SSRF
         await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, String.Format("https://{0}/yo", inputVal)));
         // ruleid: AIK_csharp_SSRF
         await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, String.Format("https://google.com/yo", inputVal)));
         return View(users);return View();
       }


       public Something SetupTheApp(HttpContext context) {
         var builder = WebApplication.CreateBuilder(args);

         var app = builder.Build();

         app.MapGet("/users/{userId}/books/{bookId}", (string userId, int bookId) => {
             HttpClient client = new HttpClient();
             // ruleid: AIK_csharp_SSRF
             await client.GetAsync(String.Format("https://{0}/yo", userId));

             // ok: AIK_csharp_SSRF
             await client.GetAsync(String.Format("https://{0}/yo", userId123));
             // ruleid: AIK_csharp_SSRF
             await client.GetAsync(String.Format("https://www.google.com/{0}/yo", userId));

             // ruleid: AIK_csharp_SSRF
             await client.PutAsync(String.Format("https://{0}/yo", userId));

             // ruleid: AIK_csharp_SSRF
             await client.PutAsync(new Uri(String.Format("//{0}/yo", userId)));

             // ruleid: AIK_csharp_SSRF
             await client.PutAsync(new Uri(String.Format("{0}/yo", userId)));

           }
         );

         NameValueCollection col = context.Request.Form.AsNameValueCollection();
         HttpClient client = new HttpClient();
         // ruleid: AIK_csharp_SSRF
         await client.GetAsync(String.Format("https://{0}/yo", col));
       }

         private IActionResult Test1(string inputVal)
             {
               // ruleid: AIK_csharp_SSRF
               await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, String.Format("https://{0}/yo", inputVal)));
               // ruleid: AIK_csharp_SSRF
               await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, String.Format("https://google.com/yo", inputVal)));
               return View(users);return View();
             }


             public Something SetupTheApp() {
               var builder = WebApplication.CreateBuilder(args);

               var app = builder.Build();

               app.MapGet("/users/{userId}/books/{bookId}", (string userId, int bookId) => {
                   HttpClient client = new HttpClient();
                   // ruleid: AIK_csharp_SSRF
                   await client.GetAsync(String.Format("https://{0}/yo", userId));

                   // ok: AIK_csharp_SSRF
                   await client.GetAsync(String.Format("https://{0}/yo", userId123));
                   // ruleid: AIK_csharp_SSRF
                   await client.GetAsync(String.Format("https://www.google.com/{0}/yo", userId));
                   // ruleid: AIK_csharp_SSRF
                   await client.GetAsync(String.Format("https://www.google.com{0}/yo", userId));

                   // ruleid: AIK_csharp_SSRF
                   await client.PutAsync(String.Format("https://{0}/yo", userId));

                   // ruleid: AIK_csharp_SSRF
                   await client.PutAsync(new Uri(String.Format("//{0}/yo", userId)));

                   // ruleid: AIK_csharp_SSRF
                   await client.PutAsync(new Uri(String.Format("{0}/yo", userId)));

                 }
               );
               }
}

class Utils: Controller
{

  private readonly HttpClient _httpClient;

  public Utils(YourDbContext context)
  {
    _httpClient = new HttpClient();
  }

  public Something SetupTheApp() {
    var builder = WebApplication.CreateBuilder(args);

    var app = builder.Build();

    app.MapGet("/users/{userId}/books/{bookId}", (string userId, int bookId) => {
        HttpClient client = new HttpClient();
        // ruleid: AIK_csharp_SSRF
        await client.GetAsync(userId);

        // ok: AIK_csharp_SSRF
        await client.GetAsync(userId123);

        // ruleid: AIK_csharp_SSRF
        await client.PutAsync(userId);

        // ruleid: AIK_csharp_SSRF
        await client.PutAsync(new Uri(userId));

        // ruleid: AIK_csharp_SSRF
        await client.PutAsync(new Uri(userId));

        // ruleid: AIK_csharp_SSRF
        await client.GetStringAsync(foobar(userId));

      }
    );

  }
  private IActionResult Test1(string inputVal)
    {
      // ruleid: AIK_csharp_SSRF
      await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, String.Format("https://{0}/yo", inputVal)));
      // ruleid: AIK_csharp_SSRF
      await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, String.Format("https://google.com/yo", inputVal)));
      return View(users);return View();
    }


    public Something SetupTheApp() {
      var builder = WebApplication.CreateBuilder(args);

      var app = builder.Build();

      app.MapGet("/users/{userId}/books/{bookId}", (string userId, int bookId) => {
          HttpClient client = new HttpClient();
          // ruleid: AIK_csharp_SSRF
          await client.GetAsync(String.Format("https://{0}/yo", userId));

          // ok: AIK_csharp_SSRF
          await client.GetAsync(String.Format("https://{0}/yo", userId123));
          // ruleid: AIK_csharp_SSRF
          await client.GetAsync(String.Format("https://www.google.com/{0}/yo", userId));

          // ruleid: AIK_csharp_SSRF
          await client.PutAsync(String.Format("https://{0}/yo", userId));

          // ruleid: AIK_csharp_SSRF
          await client.PutAsync(new Uri(String.Format("//{0}/yo", userId)));

          // ruleid: AIK_csharp_SSRF
          await client.PutAsync(new Uri(String.Format("{0}/yo", userId)));

        }
      );
}
}

public class HomeCtrl : Controller
{

    private readonly HttpClient _httpClient;

    public HomeCtrl(YourDbContext context)
    {
        _httpClient = new HttpClient();
    }

    public IActionResult Test0(string inputVal)
    {
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, inputVal));

        return View(users);
    }

    public IActionResult Test1(string inputVal)
    {
        HttpClient client = new HttpClient();
        // ruleid: AIK_csharp_SSRF
        await client.GetAsync(inputVal);

        // ok: AIK_csharp_SSRF
        await client.GetAsync(inputVal123);
        return View(users);
    }

    public IActionResult Test0(string inputVal)
         {
             // ruleid: AIK_csharp_SSRF
             await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, String.Format("https://{0}/yo", inputVal)));
             // ruleid: AIK_csharp_SSRF
             await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, String.Format("https://google.com/yo", inputVal)));

             return View(users);
         }

         public IActionResult Test1(string inputVal)
         {
             HttpClient client = new HttpClient();
             // ruleid: AIK_csharp_SSRF
             await client.GetAsync(String.Format("https://{0}/yo", inputVal));

             // ok: AIK_csharp_SSRF
             await client.GetAsync(String.Format("https://{0}/yo", inputVal123));
             // ruleid: AIK_csharp_SSRF
             await client.GetAsync(String.Format("https://www.google.com/{0}/yo", inputVal));
             return View(users);
         }
}

[Controller]
public class ApiConroller : ControllerBase
{
    public IActionResult Test2([FromBody] CmdBody body)
    {
        HttpClient client = new HttpClient();
        // ruleid: AIK_csharp_SSRF
        await client.PutAsync(body.url);

        // ruleid: AIK_csharp_SSRF
        await client.PutAsync(new Uri(body.url));

        // ruleid: AIK_csharp_SSRF
        await client.PutAsync(new Uri(body.url));

        // ruleid: AIK_csharp_SSRF
        await client.GetStringAsync(foobar(body.url));

        return true;
    }

    public IActionResult Test2([FromBody] CmdBody body)
        {
            HttpClient client = new HttpClient();
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(String.Format("https://{0}/yo", body.url));

            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(new Uri(String.Format("//{0}/yo", body.url)));

            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(new Uri(String.Format("{0}/yo", body.url)));

            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(new Uri(String.Format("{0}", body.url)));

            // ruleid: AIK_csharp_SSRF
            await client.GetStringAsync(foobar(String.Format("path/{0}/yo", body.url)));

            // ruleid: AIK_csharp_SSRF
            await client.GetStringAsync(foobar(String.Format("path/{0}", body.url)));
            // ruleid: AIK_csharp_SSRF
            await client.GetStringAsync(foobar(String.Format("https://google.be/search?{0}", body.url)));
            // ruleid: AIK_csharp_SSRF
            await client.GetStringAsync(foobar(String.Format("https://google.be/search?blbla={0}", body.url)));
            // ruleid: AIK_csharp_SSRF
            await client.GetStringAsync(foobar(String.Format("https://google.be/search?blbla=hlhl&{0}=sqd", body.url)));

            return true;
        }
}
}

// From: https://github.com/Roland-s-Demo-Org/Net8-WebApi-InsecureApp/blob/main/Controllers/Api07SsrfController.cs
[ApiController]
    [Route("api/ssrf")]
    public class Api07SsrfController : ControllerBase
    {
        private readonly AppDbContext _context;
        private readonly ILogger<Api07SsrfController> _logger;
        private readonly HttpClient _httpClient;
        private readonly IWebHostEnvironment _env;

        public Api07SsrfController(
            AppDbContext context,
            ILogger<Api07SsrfController> logger,
            IHttpClientFactory httpClientFactory,
            IWebHostEnvironment env)
        {
            _context = context;
            _logger = logger;
            _httpClient = httpClientFactory.CreateClient();
            _env = env;

            // VULNÉRABLE: Timeout très long permettant des attaques de déni de service
            _httpClient.Timeout = TimeSpan.FromMinutes(5);
        }

        #region Import d'images depuis URL

        /// <summary>
        /// VULNÉRABLE: Import d'image depuis URL arbitraire
        /// </summary>
        [HttpPost("image/import")]
        public async Task<IActionResult> ImportImageFromUrl([FromBody] ImageImportRequest request)
        {
            try
            {
                // VULNÉRABLE: Pas de validation de l'URL
                // VULNÉRABLE: Pas de vérification du schéma (file://, gopher://, etc.)
                // VULNÉRABLE: Pas de vérification de l'hôte (localhost, IP internes)
                // ruleid: AIK_csharp_SSRF
                var response = await _httpClient.GetAsync(request.ImageUrl);
                var imageBytes = await response.Content.ReadAsByteArrayAsync();

                // VULNÉRABLE: Pas de validation du type de contenu
                var fileName = $"imported_{Guid.NewGuid()}.jpg";
                var filePath = Path.Combine(_env.WebRootPath, "uploads", fileName);

                await System.IO.File.WriteAllBytesAsync(filePath, imageBytes);

                // VULNÉRABLE: Exposition d'informations sur l'infrastructure
                return Ok(new
                {
                    message = "Image imported successfully",
                    fileName = fileName,
                    size = imageBytes.Length,
                    serverInfo = new
                    {
                        machineName = Environment.MachineName,
                        osVersion = Environment.OSVersion.ToString(),
                        processorCount = Environment.ProcessorCount
                    }
                });
            }
            catch (Exception ex)
            {
                // VULNÉRABLE: Message d'erreur détaillé révélant la structure interne
                return BadRequest(new
                {
                    error = "Failed to import image",
                    details = ex.Message,
                    stackTrace = ex.StackTrace,
                    innerException = ex.InnerException?.Message
                });
            }
        }
    }