using System.Web;

namespace MyApplication.Controllers
{
    public class MyController : Controller
    {
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            HttpResponse.Write(name);
            // ruleid: AIK_csharp_xss
            return name;
        }
        public String GetUserName(string name)
        {
            // ok: AIK_csharp_xss
            HttpResponse.Write(name);
            // ok: AIK_csharp_xss
            return name;
        }
        [HttpGet]
        public String GetUserName(int name)
        {
            // ok: AIK_csharp_xss
            HttpResponse.Write(name);
            // ok: AIK_csharp_xss
            return name;
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ok: AIK_csharp_xss
            HttpResponse.Write((int)name);
            // ok: AIK_csharp_xss
            return (double) name;
        }

        [HttpPost]
        public void SubmitForm(string formData)
        {
            // ruleid: AIK_csharp_xss
            HttpContext.Response.Write($"Received form data: {formData}");
        }

        [HttpPut]
        public void UpdateUser(int userId, string newName)
        {
            // ruleid: AIK_csharp_xss
            HttpContext.Response.Write($"User with ID {userId} has been renamed to {newName}");
        }

        [HttpDelete]
        public void DeleteUser(int userId)
        {
            // ok: AIK_csharp_xss
            HttpContext.Response.Write($"User with ID {userId} has been deleted.");
        }

        [HttpPost]
        public ActionResult Update(string operation, string request)
        {
            var service = new AjaxStructuralPolicyManipulationService(new ServiceContext());
            var response = service.GetResponse(operation, request);

            var structuralRequest = JsonSerializer.Deserialize<StructuralRequestBase>(request);
            var item = ((StructuralPolicyContext)ApiContext.Current.GetService<IStructuralPolicyContext>()).GetStructuralPolicyItem(structuralRequest.PolicyUid);

            var model = new ProductCalculationModel
                {
                    StructuralResponse = response,
                    CalculationMessages = item.CalculationMessages
                };

            // ruleid: AIK_csharp_xss
            return this.Content(JsonSerializer.Serialize(model), JsonSerializer.GetContentType());
        }

        [HttpPost]
        public ActionResult Update(string operation, string request)
        {
            // ok: AIK_csharp_xss
            return this.Content(JsonSerializer.Serialize(operation), "application/json");
        }

        [HttpPost]
        public AccumulatorDto Post(AccumulatorDto dto)
        {
            IPayrollIdentity payrollIdentity = User.Identity.AsPayrollIdentity();
            payrollIdentity.RequireUpdateAccess(dto.ActiveOdpOrgId);

            // ok: AIK_csharp_xss
            return _accumulatorService.Create(dto);
        }

        [HttpGet]
        public virtual IActionResult LoginRequired(string returnPath)
        {
            // ruleid: AIK_csharp_xss
            return View(new OpenShopHeaderViewModel() { ReturnUrl = returnPath });
        }

        [HttpGet]
        public virtual IActionResult LoginRequired(string returnPath)
        {
            // ruleid: AIK_csharp_xss
            return this.View(new OpenShopHeaderViewModel() { ReturnUrl = returnPath });
        }
    }
}