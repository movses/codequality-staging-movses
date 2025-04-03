using System.Xml;
using System.Xml.Linq;
using System.Xml.Schema;
using System.Xml.XPath;

private int? ParseIntegerField(XmlNode node, string name, int? defaultValue = 0)
{
  if (node.SelectNodes(name).Count > 0)
  {
    // ok: AIK_csharp-injection-rule-XPathInjection
    var parsedValue = int.TryParse(node.SelectSingleNode(name).InnerText, out var parsedValue);
    return parsedValue;
  }

  return defaultValue;
}

private bool ParseBooleanField(XmlNode node, string name, bool defaultValue = false)
{
  // ok: AIK_csharp-injection-rule-XPathInjection
  if (node.SelectNodes(name).Count > 0)
  {
    return true;
  }

  return defaultValue;
}

private double? ParseDoubleField(XmlNode node, string name, double? defaultValue = 0)
{
  if (node.SelectNodes(name).Count > 0)
  {
    // ok: AIK_csharp-injection-rule-XPathInjection
    return double.Parse(node.SelectSingleNode(name).InnerText, CultureInfo.InvariantCulture);
  }

  return defaultValue;
}

private void ParseCollectionsCache(XPathNavigator navigator)
{
  // ok: AIK_csharp-injection-rule-XPathInjection
  XPathNodeIterator xpni = navigator.Select(CfgXmlHelper.SessionFactoryCollectionsCacheExpression);
  while (xpni.MoveNext())
  {
    CollectionsCache.Add(new CollectionCacheConfiguration(xpni.Current));
  }
}


XPathNavigator nav;
XPathDocument docNav;
string xPath;

docNav = new XPathDocument("c:\\books.xml");
nav = docNav.CreateNavigator();
xPath = "/Cell/CellContent/Para/ParaLine/String/text()";

using System.Xml.XPath;
    public void ProcessRequest(HttpContext ctx)
    {
        string userName = ctx.Request.QueryString["userName"];

      
        string badXPathExpr = "//users/user[login/text()='" + userName + "']/home_dir/text()";
        // ruleid: AIK_csharp-injection-rule-XPathInjection
        XPathExpression.Compile(badXPathExpr);

        // ok: AIK_csharp-injection-rule-XPathInjection
        string xpathExpression = "//users/user[login/text()=$username]/home_dir/text()";
        XPathExpression xpath = XPathExpression.Compile(xpathExpression);

        XsltArgumentList varList = new XsltArgumentList();
        varList.AddParam("userName", string.Empty, userName);

        CustomContext context = new CustomContext(new NameTable(), varList)
      xpath.SetContext(context);
    }

public List<Knowledge> Search(string input)
{
    List<Knowledge> searchResult = new List<Knowledge>();
    var webRoot = _env.WebRootPath;
    var file = System.IO.Path.Combine(webRoot,"Knowledgebase.xml");
    
    XmlDocument XmlDoc = new XmlDocument();
    XmlDoc.Load(file);    
    
    XPathNavigator nav = XmlDoc.CreateNavigator();
    // ruleid: AIK_csharp-injection-rule-XPathInjection
    XPathExpression expr = nav.Compile(@"//knowledge[tags[contains(text(),'" + input + "')] and sensitivity/text() ='Public']");
}

public List<Knowledge> Search(string input)
{
    List<Knowledge> searchResult = new List<Knowledge>();
    //string input;
    var webRoot = _env.WebRootPath;
    var file = System.IO.Path.Combine(webRoot,"Knowledgebase.xml");
    
    XmlDocument XmlDoc = new XmlDocument();
    XmlDoc.Load(file);    
    
    XPathNavigator nav = XmlDoc.CreateNavigator();
    // ok: AIK_csharp-injection-rule-XPathInjection
    XPathExpression expr = nav.Compile(@"//knowledge[tags[contains(text(),'keyword')] and sensitivity/text() ='Public']");
    
    var matchedNodes = nav.Select(expr);
}

    public IActionResult Test5(string inputVal)
    {
        XmlDocument doc = new XmlDocument();
        doc.Load("bookstore.xml");
        XmlNode root = doc.DocumentElement;

        XmlNamespaceManager nsmgr = new XmlNamespaceManager(doc.NameTable);
        nsmgr.AddNamespace("bk", "urn:newbooks-schema");

        // ruleid: AIK_csharp-injection-rule-XPathInjection
        XmlNodeList nodeList = root.SelectNodes(string.Format("descendant::bk:book[bk:price>{0}]", inputVal), nsmgr);
        return View(nodeList);
    }

    public IActionResult Test55(string inputVal)
    {
        var select = "//salesperson[state='" + inputVal + "']";
        XPathDocument xpathDoc = new XPathDocument("bookstore.xml");
        var navigator = xpathDoc.CreateNavigator();
        // ruleid: AIK_csharp-injection-rule-XPathInjection
        XmlNodeList nodeList = navigator.Select(select);
        return View(nodeList);
    }

    public IActionResult Test6(string inputVal)
    {
        string xml = readXmlFile();
        XmlDocument doc = new XmlDocument();
        doc.LoadXml(xml);
        // ruleid: AIK_csharp-injection-rule-XPathInjection
        var list = doc.SelectNodes($"//salesperson[state='{inputVal}']");
        return View(list);
    }

    public IActionResult OkTest6(int inputVal)
    {
        var exprString = "descendant::bk:book[bk:author/bk:last-name='" + inputVal + "']";
        // ok: AIK_csharp-injection-rule-XPathInjection
        var exp = XPathExpression.Compile(exprString);
        return View(exp);
    }