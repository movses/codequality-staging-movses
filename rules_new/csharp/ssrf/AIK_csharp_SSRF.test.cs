using Grpc.Core;
using GrpcGreeter;
using System.Data;
using System.Net.Http;

namespace GrpcGreeter.Services
{
    public class GreeterService : Greeter.GreeterBase
    {
      private readonly ILogger<GreeterService> _logger;
      private readonly HttpClient _httpClient;
      private const string Resource = "external/siblingModeration";
      private const string Resource2 = "external/siblingModeration/";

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
        // ok: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "https://google.com/" + request.Name));
        // ok: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "com/" + request.Name));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "//" + request.Name));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, "https://" + request.Name));
        // ok: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, $"https://google.com/{request.Name}"));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, $"https://{request.Name}"));
        // ok: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, $"https/{request.Name}"));
        // ruleid: AIK_csharp_SSRF
        var responseMessage = await _httpClient.GetAsync($"{Resource}children/{request.Name}");
        // ok: AIK_csharp_SSRF
        var responseMessage = await _httpClient.GetAsync($"{Resource}/children?Year={request.Name}");
        // ok: AIK_csharp_SSRF
        var responseMessage = await _httpClient.GetAsync($"{Resource2}children?Year={request.Name}");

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
            await client.PutAsync(new Uri(message));

            // ruleid: AIK_csharp_SSRF
            await client.GetStringAsync(foobar(message));
        }
        return new ExampleResponse();
      }
    }
}

class Utils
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
}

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
}