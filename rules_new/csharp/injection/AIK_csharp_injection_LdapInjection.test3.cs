using System;
using System.DirectoryServices;
using Microsoft.AspNetCore.Builder;
using System.Text.Encodings.Web;

namespace SastUnitTests.Samples
{
  public static class LdapInjectionSamples
  {
    public static void MapVulnerableRoute(RouteGroupBuilder group)
    {
      group.MapGet("/lookup-user", (string username) =>
      {
        var ldapFilter = $"(&(objectClass=*)(attribute={username}))";

        try
        {
          using var entry = new DirectoryEntry("LDAP://server");

          using var searcher = new DirectorySearcher(entry)
          {
            // ruleid: AIK_csharp_injection_LdapInjection
            Filter = ldapFilter
          };

          var result = searcher.FindOne();

          return Results.Ok(new
          {
            found = result != null,
            filter = ldapFilter
          });
        }
        catch (Exception ex)
        {
          return Results.Ok(new { error = ex.Message });
        }
      });
    }

    public static object VulnerableFilterLookup(string input)
    {

      string filter = $"(&(objectClass=*)(attribute={input}))";

      try
      {
        using var entry = new DirectoryEntry("LDAP://server");

        using var searcher = new DirectorySearcher(entry)
        {
          // ruleid: AIK_csharp_injection_LdapInjection
          Filter = filter
        };

        var result = searcher.FindOne();

        return new { found = result != null, query = filter };
      }
      catch (Exception ex)
      {
        return new { error = ex.Message };
      }
    }

    public static object VulnerableSearchRootLookup(string input)
    {
      int idx = input.IndexOf('\\');
      if (idx >= 0)
        input = input.Substring(idx + 1);


      string searchExpression = "(attribute=" + input + ")";

      try
      {
        using var entry = new DirectoryEntry("LDAP://server");

        var searcher = new DirectorySearcher(entry)
        {
          // ruleid: AIK_csharp_injection_LdapInjection
          SearchRoot = new DirectoryEntry(searchExpression)
        };

        var result = searcher.FindOne();

        return new { found = result != null, searchRoot = searchExpression };
      }
      catch (Exception ex)
      {
        return new { error = ex.Message };
      }
    }

    public static object SafeFilterLookup(string input)
    {
      string encodedInput = Encoder.LdapFilterEncode(input);

      string filter = $"(&(objectClass=*)(attribute={encodedInput}))";

      try
      {
        using var entry = new DirectoryEntry("LDAP://server");

        using var searcher = new DirectorySearcher(entry)
        {
          // ok: AIK_csharp_injection_LdapInjection
          Filter = filter
        };

        var result = searcher.FindOne();

        return new { found = result != null, query = filter };
      }
      catch (Exception ex)
      {
        return new { error = ex.Message };
      }
    }
  }
}
