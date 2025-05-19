using System.Web;

namespace MyApplication.Controllers
{
    public class MyController2
    {
        public String GetUserName(string name)
        {
            // ok: AIK_csharp_xss
            HttpResponse.Write(name);
            // ok: AIK_csharp_xss
            return name;
        }
    }
    public class MyController : Controller
    {
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            HttpResponse.Raw(name);
            // ruleid: AIK_csharp_xss
            HttpResponse.AddHeader(name);
            // ruleid: AIK_csharp_xss
            HttpResponse.AppendHeader(name);
            // ruleid: AIK_csharp_xss
            HttpResponse.Write(name);
            // ruleid: AIK_csharp_xss
            HttpResponse.WriteAsync(name);
            // ruleid: AIK_csharp_xss
            StreamWriter.WriteTo(name);
            // ruleid: AIK_csharp_xss
            HtmlTextWriter.AppendHtml(name);
            // ruleid: AIK_csharp_xss
            HttpResponse.BinaryWrite(name);
            // ruleid: AIK_csharp_xss
            HttpResponse.TransmitFile(name);
            // ruleid: AIK_csharp_xss
            HttpResponse.WriteFile(name);
            // ruleid: AIK_csharp_xss
            HtmlTextWriter.Write(name);
            // ruleid: AIK_csharp_xss
            HtmlTextWriter.AddAttribute(name);
            // ruleid: AIK_csharp_xss
            HtmlTextWriter.AddStyleAttribute(name);
            // ruleid: AIK_csharp_xss
            HtmlTextWriter.RenderBeginTag(name);
            // ruleid: AIK_csharp_xss
            HtmlTextWriter.WriteAttribute(name);
            // ruleid: AIK_csharp_xss
            HtmlTextWriter.WriteBeginTag(name);
            // ruleid: AIK_csharp_xss
            HtmlTextWriter.WriteEndTag(name);
            // ruleid: AIK_csharp_xss
            HtmlTextWriter.WriteFullBeginTag(name);
            // ruleid: AIK_csharp_xss
            HtmlTextWriter.WriteStyleAttribute(name);
            // ruleid: AIK_csharp_xss
            ClientScriptManager.RegisterStartupScript(name);
            // ruleid: AIK_csharp_xss
            ClientScriptManager.RegisterClientScriptBlock(name);
            // ruleid: AIK_csharp_xss
            SomeDiv.InnerHtml = name;
            // ruleid: AIK_csharp_xss
            return name;
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return new LiteralControl(name);
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return new HtmlString(name);
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return View(name);
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return this.View(name);
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return this.Content(name, "text/html");
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return Content(name, "text/html");
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return this.File(name, "text/html");
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return File(name, "text/html");
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return File(data, name);
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return this.File(data, name);
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return File(name, "");
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return File(name, "application/xhtml+xml");
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return File(name, "application/xml");
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return File(name, "text/xml");
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ruleid: AIK_csharp_xss
            return File(name, "");
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            Response.Headers.Add("X-Content-Type-Options", "nosniff");
            // ok: AIK_csharp_xss
            return this.File(data, name);
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            Response.Headers.Add("X-Content-Type-Options", "nosniff");
            // ok: AIK_csharp_xss
            return File(data, name);
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            Response.AddHeader("Content-Disposition", "content");
            // ok: AIK_csharp_xss
            return File(data, name);
        }
        [HttpGet]
        public String GetUserName(string name)
        {
            // ok: AIK_csharp_xss
            return this.File(data, Json.Encode(name));
        }

        public String GetUserName(string name)
        {
            // ok: AIK_csharp_xss
            HttpResponse.Write(name);
            // ok: AIK_csharp_xss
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