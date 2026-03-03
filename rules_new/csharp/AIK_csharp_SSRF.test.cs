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

        group.MapGet("/fetch-profile", async (string url) =>
          {
              using var httpClient = new HttpClient();
            // ruleid: AIK_csharp_SSRF
              var response = await httpClient.GetStringAsync(url);
              return Results.Ok(new { content = response });
          });

        group.MapGet("/fetch-profile", async (string url) =>
          {
              using var httpClient = new HttpClient();
            // ruleid: AIK_csharp_SSRF
              var response = await httpClient.GetAsync(url);
              return Results.Ok(new { content = response });
          });

        group.MapGet("/fetch-profile", async (string url) =>
          {
              using var httpClient = new HttpClient();
            // ruleid: AIK_csharp_SSRF
              var response = await httpClient.GetByteArrayAsync(url);
              return Results.Ok(new { content = response });
          });

        group.MapGet("/fetch-profile", async (string url) =>
          {
              using var httpClient = new HttpClient();
            // ruleid: AIK_csharp_SSRF
              var response = await httpClient.GetStreamAsync(url);
              return Results.Ok(new { content = response });
          });

        group.MapGet("/fetch-profile", async (string url) =>
          {
              using var httpClient = new HttpClient();
            // ruleid: AIK_csharp_SSRF
              var response = await httpClient.PatchAsync(url);
              return Results.Ok(new { content = response });
          });

        group.MapGet("/fetch-profile", async (string url) =>
          {
              using var httpClient = new HttpClient();
            // ruleid: AIK_csharp_SSRF
              var response = await httpClient.GetPostAsync(url);
              return Results.Ok(new { content = response });
          });

        group.MapGet("/fetch-profile", async (string url) =>
          {
              using var httpClient = new HttpClient();
            // ruleid: AIK_csharp_SSRF
              var response = await httpClient.PutAsync(url);
              return Results.Ok(new { content = response });
          });

        group.MapGet("/fetch-profile", async (string url) =>
          {
              using var httpClient = new HttpClient();
            // ruleid: AIK_csharp_SSRF
              var response = await httpClient.PostAsync(url);
              return Results.Ok(new { content = response });
          });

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
        }

        #region Import d'images depuis URL
        [HttpPost("image/import")]
        public async Task<IActionResult> ImportImageFromUrl([FromBody] ImageImportRequest request)
        {
            try
            {
                // ruleid: AIK_csharp_SSRF
                var response = await _httpClient.GetAsync(request.ImageUrl);
                var imageBytes = await response.Content.ReadAsByteArrayAsync();

                var fileName = $"imported_{Guid.NewGuid()}.jpg";
                var filePath = Path.Combine(_env.WebRootPath, "uploads", fileName);

                await System.IO.File.WriteAllBytesAsync(filePath, imageBytes);

                return Ok(new
                {
                    message = "Image imported successfully",
                });
            }
            catch (Exception ex)
            {
                // VULNÉRABLE: Message d'erreur détaillé révélant la structure interne
                return BadRequest(new
                {
                    error = "Failed to import image",
                    details = ex.Message,
                });
            }
        }
    }

    namespace VulnerableApp
    {
        [ApiController]
        [Route("api/[controller]")]
        public class VulnerableDemoController : ControllerBase
        {

            [HttpGet("fetch")]
            public IActionResult FetchUrl(string url)
            {
                //Server-Side Request Forgery
                using var client = new WebClient();
                // ruleid: AIK_csharp_SSRF
                var data = client.DownloadString(url);
                return Ok(data);
            }
        }
    }
