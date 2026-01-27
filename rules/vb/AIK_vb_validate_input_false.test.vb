Namespace Controllers

    ' ruleid: AIK_vb_validate_input_false
    <HttpPost>
    <ValidateInput(False)>
    Public Function Display() As ActionResult
        Me.CheckSession(CType(Me.Session("Token"), Guid))

        Dim ajaxService As New AjaxQuestionnaireService(New ServiceContext()) With {
            .Service = New ServiceConfiguration() With {
                .ControllerProvider = New SessionQuestionnaireControllerProvider(Me.Session)
            }
        }

        Return Me.Content(ajaxService.GetResponse(Me.HttpContext), ajaxService.Serializer.GetContentType())
    End Function

    ' ruleid: AIK_vb_validate_input_false
    <HttpPost(), ValidateInput(False)>
    Public Function Display() As ActionResult
        Me.CheckSession(CType(Me.Session("Token"), Guid))

        Dim ajaxService As New AjaxQuestionnaireService(New ServiceContext()) With {
            .Service = New ServiceConfiguration() With {
                .ControllerProvider = New SessionQuestionnaireControllerProvider(Me.Session)
            }
        }

        Return Me.Content(ajaxService.GetResponse(Me.HttpContext), ajaxService.Serializer.GetContentType())
    End Function

    ' ok: AIK_vb_validate_input_false
    <ValidateInput(True)>
    Public Function Display() As ActionResult
        Me.CheckSession(CType(Me.Session("Token"), Guid))

        Dim ajaxService As New AjaxQuestionnaireService(New ServiceContext()) With {
            .Service = New ServiceConfiguration() With {
                .ControllerProvider = New SessionQuestionnaireControllerProvider(Me.Session)
            }
        }

        Return Me.Content(ajaxService.GetResponse(Me.HttpContext), ajaxService.Serializer.GetContentType())
    End Function

    ' ruleid: AIK_vb_validate_input_false
    <HttpPost>
    <ValidateInput(False)>
    Public Async Function SendVerificationEmail(ByVal model As IndexViewModel) As Task(Of IActionResult)
        If Not ModelState.IsValid Then
            Return View(model)
        End If

        Dim _user = Await _userManager.GetUserAsync(User)

        If _user Is Nothing Then
            Throw New ApplicationException($"Unable to load user with ID '{_userManager.GetUserId(User)}'.")
        End If

        Dim code = Await _userManager.GenerateEmailConfirmationTokenAsync(_user)
        Dim callbackUrl = Url.EmailConfirmationLink(_user.Id, code, Request.Scheme)
        Dim email = _user.Email
        Await _emailSender.SendEmailConfirmationAsync(email, callbackUrl)
        StatusMessage = "Verification email sent. Please check your email."
        Return RedirectToAction(NameOf(Index))
    End Function

End Namespace