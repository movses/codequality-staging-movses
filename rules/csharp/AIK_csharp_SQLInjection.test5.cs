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

    public string Fred(string baz)
    {
        // ruleid: AIK_csharp_SQLInjection
        return String.Concat("SELECT ", baz);
    }

    public string Plugh(string baz)
    {
        String qux = "SELECT ";
        // ruleid: AIK_csharp_SQLInjection
        return string.Concat(qux, baz);
    }

    public string Xyzzy(string baz)
    {
        String qux = "SELECT ";
        // ruleid: AIK_csharp_SQLInjection
        qux += baz;
        return qux;
    }

    public string Thud(string baz)
    {
        String qux = "SELECT ";
        // ok: AIK_csharp_SQLInjection
        return foo.Concat(qux, baz);
    }

    public string OkNumber(string baz)
    {
        // ok: AIK_csharp_SQLInjection
        return "SELECT " + double.Parse(baz);
    }

    public string OkDecimal(string baz)
    {
        // ok: AIK_csharp_SQLInjection
        return "SELECT " + decimal.Parse(baz);
    }

    public string OkSbyte(string baz)
    {
        // ok: AIK_csharp_SQLInjection
        return "SELECT " + sbyte.Parse(baz);
    }

    public string OkIntArray(object baz)
    {
        // ok: AIK_csharp_SQLInjection
        return "SELECT " + (int[])baz;
    }

    public string OkFloatArray(object baz)
    {
        // ok: AIK_csharp_SQLInjection
        return "SELECT " + (float[])baz;
    }

    public string OkLongArray(object baz)
    {
        // ok: AIK_csharp_SQLInjection
        return "SELECT " + (long[])baz;
    }

    public string OkDoubleArray(object baz)
    {
        // ok: AIK_csharp_SQLInjection
        return "SELECT " + (double[])baz;
    }

    public string OkBoolArray(object baz)
    {
        // ok: AIK_csharp_SQLInjection
        return "SELECT " + (bool[])baz;
    }

    public string OkGuidArray(object baz)
    {
        // ok: AIK_csharp_SQLInjection
        return "SELECT " + (Guid[])baz;
    }

    public string OkDateTimeArray(object baz)
    {
        // ok: AIK_csharp_SQLInjection
        return "SELECT " + (DateTime[])baz;
    }

    public string OkDateTimeOffsetArray(object baz)
    {
        // ok: AIK_csharp_SQLInjection
        return "SELECT " + (DateTimeOffset[])baz;
    }

    public string StringArray(object baz)
    {
        // ruleid: AIK_csharp_SQLInjection
        return "SELECT " + (string[])baz;
    }
}
