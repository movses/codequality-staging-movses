using System;
using System.DirectoryServices;
using System.Web;
using System.Web.Security.Application;
using System.Text.RegularExpressions;

public class MyController : Controller
{
  public bool Test1(string user, string pass)
  {
    DirectoryEntry directory = new DirectoryEntry();
    DirectorySearcher directorySearch = new DirectorySearcher(directory);
    // ok: AIK_csharp_injection_LdapInjection
    directorySearch.Filter = "(&(uid=" + Encoder.LdapFilterEncode(user) + ")(userPassword=" + Encoder.LdapFilterEncode(pass) + "))";

    return directorySearch.FindOne() != null;
  }

  public bool Test2(string tainted)
  {
    DirectorySearcher search = new DirectorySearcher(new DirectoryEntry());
    // ok: AIK_csharp_injection_LdapInjection
    search.Filter = "(&(objectClass=user)(employeeid=" + Encoder.LdapFilterEncode(tainted) + "))";
    search.PropertiesToLoad.Add("mail");
    search.PropertiesToLoad.Add("telephonenumber");

    return search.FindOne() != null;
  }

  public bool Test3(int tainted)
  {
    DirectorySearcher search = new DirectorySearcher(new DirectoryEntry());
    // ok: AIK_csharp_injection_LdapInjection
    search.Filter = "(&(objectClass=user)(employeeid=" + Encoder.LdapFilterEncode(tainted) + "))";
    search.PropertiesToLoad.Add("mail");
    search.PropertiesToLoad.Add("telephonenumber");

    return search.FindOne() != null;
  }

  protected void Test4(HttpContext ctx, EventArgs e)
  {
    string userName = ctx.Request.Params["user"];
    string filter = "(uid=" + Encoder.LdapFilterEncode(userName) + ")";
    // ok: AIK_csharp_injection_LdapInjection
    DirectorySearcher searcher = new DirectorySearcher(filter);
    SearchResultCollection results = searcher.FindAll();
  }

  public void Test5(HttpContext ctx)
  {
    string userName = ctx.Request.QueryString["username"];
    string organizationName = ctx.Request.QueryString["organization_name"];

    string ldapQuery = "LDAP://myserver/OU=People,O=" + organizationName;
    // todoruleid: AIK_csharp_injection_LdapInjection
    using (DirectoryEntry root = new DirectoryEntry(ldapQuery))
    {
      // ruleid: AIK_csharp_injection_LdapInjection
      DirectorySearcher ds = new DirectorySearcher(root, "username=" + userName);
      SearchResult result = ds.FindOne();
      if (result != null)
      {
        using (DirectoryEntry user = result.GetDirectoryEntry())
        {
          ctx.Response.Write(user.Properties["type"].Value);
        }
      }
    }

    // Secure
    string pattern = @"([\\\*\(\)&\|\!=><~/\0])";
    string safeOrganizationName = Regex.Replace(organizationName, pattern, "");
    string safeLDAPQuery = "LDAP://myserver/OU=People,O=" + safeOrganizationName;
    // ok: AIK_csharp_injection_LdapInjection
    using (DirectoryEntry root = new DirectoryEntry(safeLDAPQuery))
    {
      string safeUserName = userName.Replace(pattern, "");
      // ok: AIK_csharp_injection_LdapInjection
      DirectorySearcher ds = new DirectorySearcher(root, "username=" + safeUserName);
      SearchResult result = ds.FindOne();
      if (result != null)
      {
        using (DirectoryEntry user = result.GetDirectoryEntry())
        {
          ctx.Response.Write(user.Properties["type"].Value);
        }
      }
    }
  }
}

public class CoWriter
{
  private string GetFilterString()
  {
    return String.Format("(&(objectCategory={0})(name={1}))", "printQueue", "*");
  }

  private void ListNetworkPrintersInDomain(NetworkPrintersCredentials user, string distinguishedName)
  {
    try
    {
      using (DirectorySearcher ds = new DirectorySearcher())
      {
        // ruleid: AIK_csharp_injection_LdapInjection
        using (ds.SearchRoot = new DirectoryEntry(string.Format("LDAP://{0}", distinguishedName), user.UserName, user.Password, AuthenticationTypes.Secure))
        {
          ds.Filter = GetFilterString();  // get the LDAP filter string based on selections on the form
          ds.PropertyNamesOnly = true;  // this will get names of only those properties to which a value is set
          ds.PropertiesToLoad.Add("name");
          using (SearchResultCollection src = ds.FindAll())
          {
            DirectoryEntry entry = null;
            foreach (SearchResult sr in src)
            {
              entry = sr.GetDirectoryEntry();
              string name = entry.Name.Substring(3);
              string computer = name.Substring(0, name.IndexOf('-'));
              string pureName = name.Substring(name.IndexOf('-') + 1);
              string uncPath = string.Format(@"\\{0}\{1}", computer, pureName);
              _networkPrinters.Add(uncPath);
            }
          }
        }
      }
    }
    catch { }
  }
}