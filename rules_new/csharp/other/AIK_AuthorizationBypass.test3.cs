using Belay.Core.Infrastructure.Api.Base;
using Belay.Core.Infrastructure.Service.SessionIdentity;
using Microsoft.AspNetCore.Mvc;

namespace Belay.Core.Api.Controllers;

// ruleid: AIK_csharp_other_AuthorizationBypass
[Route("[controller]")]
[ApiController]
[Produces("application/json")]
public class CustomersController : BaseController
{
    public CustomersController(ISessionIdentityService sessionIdentityService)
        : base(sessionIdentityService)
    {
    }

    [HttpGet("{id}")]
    public IActionResult Get(Guid id) => Ok();

    [HttpGet]
    public IActionResult Get() => Ok();

    [HttpPut]
    public IActionResult Put([FromBody] object input) => Ok();

    [HttpDelete("{id}")]
    public IActionResult Delete(Guid id) => Ok();

    [HttpGet("{id}/impersonate")]
    public IActionResult Impersonate(Guid id) => Ok();
}
