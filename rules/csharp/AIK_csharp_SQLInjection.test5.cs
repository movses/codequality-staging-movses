public class Foo
{
    public string Bar(string baz)
    {
        string qux = string.Format("{0}", baz);
        string quux = "SELECT {0}";
        // ruleid: AIK_csharp_SQLInjection
        return String.Format(quux, qux);
    }

    public string Corge(string grault)
    {
        // ruleid: AIK_csharp_SQLInjection
        return String.Format("SELECT {0}", grault);
    }

    public string Garply(string waldo)
    {
        // ok: AIK_csharp_SQLInjection
        return String.Format("{0}", waldo);
    }
}
