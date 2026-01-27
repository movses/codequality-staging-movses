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

End Namespace