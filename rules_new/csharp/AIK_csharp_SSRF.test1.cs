using Database;
using Microsoft.EntityFrameworkCore;

namespace Api.Endpoints;

public static class UserEndpoints
{
    public static void MapUserEndpoints(this WebApplication app)
    {
        var group = app.MapGroup("/api/users").WithTags("Users");

        group.MapGet("/fetch-profile", async (string url) =>
        {
            using var httpClient = new HttpClient();
            // ruleid: AIK_csharp_SSRF
            var response = await httpClient.GetStringAsync(url);
            return Results.Ok(new { content = response });
        });
    }
}
