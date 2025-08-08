namespace Controllers
{
    // ruleid: AIK_csharp_validation_InputValidation
    [HttpPost]
    [ValidateInput(false)]
    public ActionResult Display()
    {
        this.CheckSession((Guid)this.Session["Token"]);

        var ajaxService = new AjaxQuestionnaireService(new ServiceContext())
        {
            Service =
            {
                ControllerProvider = new SessionQuestionnaireControllerProvider(this.Session)
            }
        };

        return this.Content(ajaxService.GetResponse(this.HttpContext), ajaxService.Serializer.GetContentType());
    }
}
