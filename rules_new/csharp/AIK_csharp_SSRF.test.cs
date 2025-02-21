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

      public GreeterService(ILogger<GreeterService> logger)
      {
          _logger = logger;
          _httpClient = new HttpClient();
      }

      public override Task<HelloReply> SayHello(HelloRequest request, ServerCallContext context)
      {
        // ruleid: AIK_csharp_SSRF
        await _httpClient.GetAsync(String.Format("https://{0}/yo", request.Name));
        // ok: AIK_csharp_SSRF
        await _httpClient.GetAsync(String.Format("https://google.com/yo", request.Name));
        // ruleid: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, String.Format("https://{0}/yo", request.Name)));
        // ok: AIK_csharp_SSRF
        await _httpClient.SendAsync(new HttpRequestMessage(HttpMethod.Head, String.Format("https://google.com/yo", request.Name)));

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
        // ruleid: AIK_csharp_SSRF
        new Uri(String.Format("https://{0}/yo", request.Name));

        // ok: AIK_csharp_SSRF
        await client.GetAsync(String.Format("https://{0}/yo", inputVal123));
        // ok: AIK_csharp_SSRF
        await client.GetAsync(String.Format("https://www.google.com/{0}/yo", request.Name));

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
            String bad = String.Format("https://{0}/yo", message);
            await client.PutAsync(bad);
            String bad1 = "https://{0}/yo";
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(String.Format(bad1, message));
            StringBuilder bad2 = new StringBuilder("https://{0}/yo");
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(String.Format(bad2.toString(), message));
            StringBuilder bad3 = new StringBuilder();
            bad3.Append("https://{0}/yo");
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(String.Format(bad3.toString(), message));
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(String.Concat("https://", message));
            String bad5 = "https://";
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(String.Concat(bad5, message));
            // ruleid: AIK_csharp_SSRF
            String bad6 = String.Concat("//", message);
            await client.PutAsync(bad6);
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync("http://" + message);
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync("http://" + message + "/blabla");
            String bad6 = "http://";
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(bad6 + message);
            String bad7 = "http://";
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(bad7 + message + "/balbal");
            // ruleid: AIK_csharp_SSRF
            String bad8 = "http://" + message;
            await client.PutAsync(bad8);
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync("https://" + message);
            // ruleid: AIK_csharp_SSRF
            StringBuilder bad9 = new StringBuilder("https://" + message);
            await client.PutAsync(bad9.toString());
            StringBuilder bad10 = new StringBuilder();
            bad10.Append("https://");
            // ruleid: AIK_csharp_SSRF
            bad10.Append(message);
            await client.PutAsync(bad10.toString());
            StringBuilder bad11 = new StringBuilder("https://");
            // ruleid: AIK_csharp_SSRF
            bad11.Append(message);
            await client.PutAsync(bad11.toString());
            // ruleid: AIK_csharp_SSRF
            await client.PutAsync($"https://{message}/yo");
            // ruleid: AIK_csharp_SSRF
            String bad12 = $"https://{message}/yo";
            await client.PutAsync(bad12);

            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(string.Format("//{0}/yo", message));

            // ruleid: AIK_csharp_SSRF
            await client.PutAsync(string.Format("{0}/yo", message));

            // ok: AIK_csharp_SSRF
            await client.GetStringAsync(foobar(string.Format("path/{0}/yo", message)));
        }
        return new ExampleResponse();
      }
    }
}
