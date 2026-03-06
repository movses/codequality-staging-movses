Imports System.DirectoryServices
Imports System.Text.RegularExpressions
Imports System.Web.Security.Application

Public Class LdapSearchHelper
    Private Function EscapingFilterValue(value As String) As String
        If value Is Nothing Then Return Nothing
        Return value.Replace("\", "\5c").Replace("*", "\2a").Replace("(", "\28").Replace(")", "\29").Replace(Chr(0), "\00")
    End Function

    Public Function EscapeFilterValue(value As String) As String
        If value Is Nothing Then Return Nothing
        Return value.Replace("\", "\5c").Replace("*", "\2a").Replace("(", "\28").Replace(")", "\29").Replace(Chr(0), "\00")
    End Function
End Class

Public Class AdController
    Inherits Controller

    <HttpGet>
    Public Function SearchByLiteralFilter() As ActionResult
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ok: AIK_vb_ldap_injection
        searcher.Filter = "(objectClass=group)"
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByLiteralCompoundFilter() As ActionResult
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ok: AIK_vb_ldap_injection
        searcher.Filter = "(&(objectClass=user)(!(userAccountControl:1.2.840.113556.1.4.803:=2))(cn=John*))"
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByParamToEntryThenSearcher(domain As String) As ActionResult
        Dim entry As New DirectoryEntry("LDAP://" & domain)
        ' ruleid: AIK_vb_ldap_injection
        Dim searcher As New DirectorySearcher(entry)
        searcher.Filter = "(objectClass=group)"
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByParamToFilter(userInput As String) As ActionResult
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ruleid: AIK_vb_ldap_injection
        searcher.Filter = "(sAMAccountName=" & userInput & ")"
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByParamToFilterViaConcat(login As String) As ActionResult
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ruleid: AIK_vb_ldap_injection
        searcher.Filter = "(&(uid=" & login & ")(objectClass=user))"
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByParamToSearchRoot(distinguishedName As String) As ActionResult
        Dim searcher As New DirectorySearcher()
        ' ruleid: AIK_vb_ldap_injection
        searcher.SearchRoot = New DirectoryEntry("LDAP://" & distinguishedName)
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByParamToSearchRootViaVariable(input As String) As ActionResult
        Dim idx = input.IndexOf("\"c)
        If idx >= 0 Then input = input.Substring(idx + 1)
        Dim searchExpression As String = "(attribute=" & input & ")"
        Dim entry As New DirectoryEntry("LDAP://server")
        Dim searcher As New DirectorySearcher(entry)
        ' ruleid: AIK_vb_ldap_injection
        searcher.SearchRoot = New DirectoryEntry(searchExpression)
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByConstructorTwoArg(filterVal As String) As ActionResult
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        ' ruleid: AIK_vb_ldap_injection
        Dim searcher As New DirectorySearcher(entry, "(cn=" & filterVal & ")")
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByRequestQueryStringTwoArg() As ActionResult
        Dim userName = Request.QueryString("username")
        Dim organizationName = Request.QueryString("organization_name")
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        ' ruleid: AIK_vb_ldap_injection
        Dim searcher As New DirectorySearcher(entry, "username=" & userName)
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByObjectInitializerFilter(attrVal As String) As ActionResult
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        ' ruleid: AIK_vb_ldap_injection
        Dim searcher As New DirectorySearcher(entry) With { .Filter = "(mail=" & attrVal & ")" }
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByReadLine() As ActionResult
        Dim line = Console.ReadLine()
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ruleid: AIK_vb_ldap_injection
        searcher.Filter = "(cn=" & line & ")"
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByRequestQueryString() As ActionResult
        Dim q = Request.QueryString("user")
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ruleid: AIK_vb_ldap_injection
        searcher.Filter = "(uid=" & q & ")"
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByHttpContextRequest() As ActionResult
        Dim q = HttpContext.Request.QueryString("name")
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ruleid: AIK_vb_ldap_injection
        searcher.Filter = "(displayName=" & q & ")"
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByTextBoxText(txt As System.Web.UI.WebControls.TextBox) As ActionResult
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ruleid: AIK_vb_ldap_injection
        searcher.Filter = "(sAMAccountName=" & txt.Text & ")"
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByClipboard() As ActionResult
        Dim s = Clipboard.GetText()
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ruleid: AIK_vb_ldap_injection
        searcher.Filter = "(cn=" & s & ")"
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByCommandLineArgs() As ActionResult
        Dim args = Environment.GetCommandLineArgs()
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ruleid: AIK_vb_ldap_injection
        searcher.Filter = "(cn=" & args(1) & ")"
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchSafeWithEscape(userInput As String) As ActionResult
        Dim helper As New LdapSearchHelper()
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' NOTE: This should be an ok test, but right now there is an issue with the propagation of sanitization from inside the functions when calling the sanitizer function without assigning it to a variable first
        ' ruleid: AIK_vb_ldap_injection
        searcher.Filter = "(sAMAccountName=" & helper.EscapingFilterValue(userInput) & ")"
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchSafeFilterLookup(input As String) As ActionResult
        Dim helper As New LdapSearchHelper()
        Dim encodedInput = helper.EscapingFilterValue(input)
        Dim filter As String = "(&(objectClass=*)(attribute=" & encodedInput & "))"
        Dim entry As New DirectoryEntry("LDAP://server")
        Dim searcher As New DirectorySearcher(entry)
        ' NOTE: This should be an ok test, once the intrafile option is activated
        ' ruleid: AIK_vb_ldap_injection
        searcher.Filter = filter
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchSafeWithEscapeTwoParams(user As String, pass As String) As ActionResult
        Dim helper As New LdapSearchHelper()
        Dim directory As New DirectoryEntry()
        Dim directorySearch As New DirectorySearcher(directory)
        Dim escapedUser = helper.EscapingFilterValue(user)
        Dim escapedPass = helper.EscapingFilterValue(pass)
        ' NOTE: This should be an ok test, once the intrafile option is activated
        ' ruleid: AIK_vb_ldap_injection
        directorySearch.Filter = "(&(uid=" & escapedUser & ")(userPassword=" & escapedPass & "))"
        Dim r = directorySearch.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchSafeWithEscapeIntegerParam(employeeId As Integer) As ActionResult
        Dim helper As New LdapSearchHelper()
        Dim search As New DirectorySearcher(New DirectoryEntry())
        ' ok: AIK_vb_ldap_injection
        search.Filter = "(&(objectClass=user)(employeeid=" & helper.EscapingFilterValue(Convert.ToString(employeeId)) & "))"
        search.PropertiesToLoad.Add("mail")
        search.PropertiesToLoad.Add("telephonenumber")
        Dim r = search.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchSafeFromRequestParamsEncode() As ActionResult
        Dim userName = Request.Params("user")
        Dim helper As New LdapSearchHelper()
        userName = helper.EscapingFilterValue(userName)
        Dim filter As String = "(uid=" & userName & ")"
        ' NOTE: This should be an ok test, once the intrafile option is activated
        ' ruleid: AIK_vb_ldap_injection
        Dim searcher As New DirectorySearcher(filter)
        Dim results = searcher.FindAll()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchSafeFromRequestWithRegexAndReplace() As ActionResult
        Dim userName = Request.QueryString("username")
        Dim organizationName = Request.QueryString("organization_name")
        Dim pattern As String = "([\\*\(\)&\|\!=><~/" & Chr(0) & "])"
        Dim safeOrganizationName = Regex.Replace(organizationName, pattern, "")
        Dim safeLDAPQuery As String = "LDAP://myserver/OU=People,O=" & safeOrganizationName
        Dim safeUserName = userName.Replace(pattern, "")
        Dim root As New DirectoryEntry(safeLDAPQuery)
        ' ok: AIK_vb_ldap_injection
        Dim searcher As New DirectorySearcher(root, "username=" & safeUserName)
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchSafeWithReplace(userInput As String) As ActionResult
        Dim safe = userInput.Replace("*", "").Replace("(", "").Replace(")", "")
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ok: AIK_vb_ldap_injection
        searcher.Filter = "(cn=" & safe & ")"
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchSafeWithRegexReplace(userInput As String) As ActionResult
        Dim safe = Regex.Replace(userInput, "[\*\\(\)]", "")
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ok: AIK_vb_ldap_injection
        searcher.Filter = "(cn=" & safe & ")"
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchSafeWithEncoderLdapFilterEncodeTwoParams(user As String, pass As String) As ActionResult
        Dim directory As New DirectoryEntry()
        Dim directorySearch As New DirectorySearcher(directory)
        ' ok: AIK_vb_ldap_injection
        directorySearch.Filter = "(&(uid=" & Encoder.LdapFilterEncode(user) & ")(userPassword=" & Encoder.LdapFilterEncode(pass) & "))"
        Dim r = directorySearch.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchSafeWithEncoderLdapFilterEncodeInVariable(input As String) As ActionResult
        Dim encodedInput = Encoder.LdapFilterEncode(input)
        Dim filter As String = "(&(objectClass=*)(attribute=" & encodedInput & "))"
        Dim entry As New DirectoryEntry("LDAP://server")
        Dim searcher As New DirectorySearcher(entry)
        ' ok: AIK_vb_ldap_injection
        searcher.Filter = filter
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchSafeWithEscapeFilterValueTwoParams(user As String, pass As String) As ActionResult
        Dim helper As New LdapSearchHelper()
        Dim safeUser = helper.EscapeFilterValue(user)
        Dim safePass = helper.EscapeFilterValue(pass)
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' NOTE: This works because of the name, not because of its content
        ' ok: AIK_vb_ldap_injection
        searcher.Filter = "(&(uid=" & safeUser & ")(userPassword=" & safePass & "))"
        Dim r = searcher.FindOne()
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchSafeWithGuidCast(id As String) As ActionResult
        Dim g = CType(id, Guid)
        Dim entry As New DirectoryEntry("LDAP://DC=example,DC=com")
        Dim searcher As New DirectorySearcher(entry)
        ' ok: AIK_vb_ldap_injection
        searcher.Filter = "(objectGuid=" & g.ToString() & ")"
        Return Nothing
    End Function

    <HttpGet>
    Public Function SearchByFilterFromVariable(username As String) As ActionResult
        Dim ldapFilter As String = "(&(objectClass=*)(attribute=" & username & "))"
        Dim entry As New DirectoryEntry("LDAP://server")
        Dim searcher As New DirectorySearcher(entry)
        ' ruleid: AIK_vb_ldap_injection
        searcher.Filter = ldapFilter
        Dim r = searcher.FindOne()
        Return Nothing
    End Function
End Class

Public Class NetworkPrintersCredentials
    Public Property UserName As String
    Public Property Password As String
End Class

Public Class CoWriter
    Private Function GetFilterString() As String
        Return String.Format("(&(objectCategory={0})(name={1}))", "printQueue", "*")
    End Function

    Public Sub ListNetworkPrintersInDomain(user As NetworkPrintersCredentials, distinguishedName As String)
        Dim ds As New DirectorySearcher()
        ' ruleid: AIK_vb_ldap_injection
        ds.SearchRoot = New DirectoryEntry(String.Format("LDAP://{0}", distinguishedName), user.UserName, user.Password, AuthenticationTypes.Secure)
        ds.Filter = GetFilterString()
        Dim src = ds.FindAll()
    End Sub
End Class
