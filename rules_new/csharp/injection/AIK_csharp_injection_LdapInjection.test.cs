// File: SearchActiveDirectory.cs
// Demonstrates how to use DirectorySearcher.Filter in a simple console app.
// Requires reference to System.DirectoryServices (Windows-only).
using System;
using System.DirectoryServices;

namespace AdSearchExample
{
    class Program
    {
        public static Task<bool> CanUserReadDirectoryGroups(string domain)
        {
            return await Task.Run(() =>
            {
                try
                {
                    var entry = new DirectoryEntry($"LDAP://{domain}");
                    //ruleid: AIK_csharp_injection_LdapInjection
                    var searcher = new DirectorySearcher(entry);
                    //ok: AIK_csharp_injection_LdapInjection
                    searcher.Filter = "(objectClass=group)";
                } catch(Exception e) {}
            });
        }

        public string SearchLdap(string userInput)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return "(&(objectClass=user)(uid=" + userInput + "))";
        }
        static void Main(string[] args)
        {
            // Example inputs (could come from args, UI, etc.)
            string ldapPath = "LDAP://DC=example,DC=com";
            string usernameToFind = "jdoe";

            try
            {
                using (var entry = new DirectoryEntry(ldapPath))
                using (var searcher = new DirectorySearcher(entry))
                {
                    // --- Example 1: find by sAMAccountName (simple equality) ---
                    //ok: AIK_csharp_injection_LdapInjection
                    searcher.Filter = "(sAMAccountName=args)";
                    //ok: AIK_csharp_injection_LdapInjection
                    searcher.Filter = "(sAMAccountName=" + EscapeFilterValue(args) +")";
                    //ruleid: AIK_csharp_injection_LdapInjection
                    searcher.Filter = "(sAMAccountName=" + args +")";

                    // --- Useful settings ---
                    searcher.SearchScope = SearchScope.Subtree;   // search whole subtree
                    searcher.PageSize = 1000;                    // enable paging
                    searcher.PropertiesToLoad.Add("distinguishedName");
                    searcher.PropertiesToLoad.Add("displayName");
                    searcher.PropertiesToLoad.Add("mail");
                    searcher.PropertiesToLoad.Add("memberOf");

                    Console.WriteLine("Running search with filter: " + searcher.Filter);

                    var result = searcher.FindOne();
                    if (result != null)
                    {
                        Console.WriteLine("Found object:");
                        PrintResult(result);
                    }
                    else
                    {
                        Console.WriteLine("No object found for filter: " + searcher.Filter);
                    }

                    // --- Example 2: compound filter (enabled users in a specific OU) ---
                    // This demonstrates setting the Filter property again to something else.
                    // LDAP filter explanation:
                    // (&(objectClass=user)(!(userAccountControl:1.2.840.113556.1.4.803:=2))(cn=John*))
                    //  - objectClass=user         => only user objects
                    //  - !(userAccountControl:...:=2) => not disabled
                    //  - cn=John*                 => cn starting with "John"
                    //ok: AIK_csharp_injection_LdapInjection
                    searcher.Filter = "(&(objectClass=user)(!(userAccountControl:1.2.840.113556.1.4.803:=2))(cn=John*))";
                    searcher.PropertiesToLoad.Clear();
                    searcher.PropertiesToLoad.Add("cn");
                    searcher.PropertiesToLoad.Add("sAMAccountName");

                    Console.WriteLine("\nRunning second search with filter: " + searcher.Filter);

                    var results = searcher.FindAll();
                    Console.WriteLine($"Found {results.Count} result(s):");
                    foreach (SearchResult r in results)
                    {
                        PrintResult(r);
                    }
                }
            }
            catch (Exception ex)
            {
                Console.Error.WriteLine("Search failed: " + ex.Message);
            }
        }

        // Safely escape special characters for LDAP search filters.
        // See RFC4515 for details; we escape these characters: * ( ) \ NUL
        static string EscapeFilterValue(string value)
        {
            if (value == null) return null;
            return value
                .Replace("\\", "\\5c")
                .Replace("*", "\\2a")
                .Replace("(", "\\28")
                .Replace(")", "\\29")
                .Replace("\0", "\\00");
        }

        static void PrintResult(SearchResult result)
        {
            void PrintProp(string propName)
            {
                if (result.Properties.Contains(propName))
                {
                    foreach (var val in result.Properties[propName])
                    {
                        Console.WriteLine($"  {propName}: {val}");
                    }
                }
            }

            PrintProp("distinguishedName");
            PrintProp("displayName");
            PrintProp("mail");
            PrintProp("cn");
            PrintProp("sAMAccountName");
            PrintProp("memberOf");
        }
    }
}
