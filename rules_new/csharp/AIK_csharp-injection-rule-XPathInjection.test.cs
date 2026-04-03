using System.Xml;
using System.Xml.Linq;
using System.Xml.Schema;
using System.Xml.XPath;

private int? ParseIntegerField(XmlNode node, string name, int? defaultValue = 0)
{
  // ruleid: AIK_csharp_injection_XPathInjection
  var x = node.SelectNodes(name).Count;
  // ruleid: AIK_csharp_injection_XPathInjection
  var y = node.SelectNodes(name);
  // todoruleid: AIK_csharp_injection_XPathInjection
  if (node.SelectNodes(name).Count > 0)
  {
    // ok: AIK_csharp_injection_XPathInjection
    var parsedValue = int.TryParse(node.SelectSingleNode(name).InnerText, out var parsedValue);
    return parsedValue;
  }

  return defaultValue;
}

private bool ParseBooleanField(XmlNode node, string name, bool defaultValue = false)
{
  // todoruleid: AIK_csharp_injection_XPathInjection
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
    // ok: AIK_csharp_injection_XPathInjection
    return double.Parse(node.SelectSingleNode(name).InnerText, CultureInfo.InvariantCulture);
  }

  return defaultValue;
}

private void ParseCollectionsCache(XPathNavigator navigator)
{
  // ok: AIK_csharp_injection_XPathInjection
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
  // ruleid: AIK_csharp_injection_XPathInjection
  XPathExpression.Compile(badXPathExpr);

  // ok: AIK_csharp_injection_XPathInjection
  string xpathExpression = "//users/user[login/text()=$username]/home_dir/text()";
  XPathExpression xpath = XPathExpression.Compile(xpathExpression);

  XsltArgumentList varList = new XsltArgumentList();
  varList.AddParam("userName", string.Empty, userName);

  CustomContext context = new CustomContext(new NameTable(), varList);
}

public List<Knowledge> Search(string input)
{
  List<Knowledge> searchResult = new List<Knowledge>();
  var webRoot = _env.WebRootPath;
  var file = System.IO.Path.Combine(webRoot, "Knowledgebase.xml");

  XmlDocument XmlDoc = new XmlDocument();
  XmlDoc.Load(file);

  XPathNavigator nav = XmlDoc.CreateNavigator();
  // ruleid: AIK_csharp_injection_XPathInjection
  XPathExpression expr = nav.Compile(@"//knowledge[tags[contains(text(),'" + input + "')] and sensitivity/text() ='Public']");
}

public List<Knowledge> Search(string input)
{
  List<Knowledge> searchResult = new List<Knowledge>();
  //string input;
  var webRoot = _env.WebRootPath;
  var file = System.IO.Path.Combine(webRoot, "Knowledgebase.xml");

  XmlDocument XmlDoc = new XmlDocument();
  XmlDoc.Load(file);

  XPathNavigator nav = XmlDoc.CreateNavigator();
  // ok: AIK_csharp_injection_XPathInjection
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

  // ruleid: AIK_csharp_injection_XPathInjection
  XmlNodeList nodeList = root.SelectNodes(string.Format("descendant::bk:book[bk:price>{0}]", inputVal), nsmgr);
  return View(nodeList);
}

public IActionResult Test55(string inputVal)
{
  var select = "//salesperson[state='" + inputVal + "']";
  XPathDocument xpathDoc = new XPathDocument("bookstore.xml");
  var navigator = xpathDoc.CreateNavigator();
  // ruleid: AIK_csharp_injection_XPathInjection
  XmlNodeList nodeList = navigator.Select(select);
  return View(nodeList);
}

public IActionResult Test6(string inputVal)
{
  string xml = readXmlFile();
  XmlDocument doc = new XmlDocument();
  doc.LoadXml(xml);
  // ruleid: AIK_csharp_injection_XPathInjection
  var list = doc.SelectNodes($"//salesperson[state='{inputVal}']");
  return View(list);
}

public IActionResult OkTest6(int inputVal)
{
  var exprString = "descendant::bk:book[bk:author/bk:last-name='" + inputVal + "']";
  // ok: AIK_csharp_injection_XPathInjection
  var exp = XPathExpression.Compile(exprString);
  return View(exp);
}


protected override void Copy(OrganizationAddon source, Configuration target)
{
    // copies all simple members of Configuration from OrganizationAddon to Configuration
    source.CopySettingsTo(target);

    // read LanguageMappings from Settings
    target.LanguageMappings = new List<LanguageMapping>();

    var doc = source.GetSettingsXmlDocument();
    if (doc is not null)
    {
        var root = doc.DocumentElement;
        // ok: AIK_csharp_injection_XPathInjection
        var mappingsNode = root.SelectSingleNode("LanguageMappings");

    }
}


private static void CheckPnrForErrors(IXPathNavigable xmlResponse)
{
	if (xmlResponse == null)
		throw new xyzInvalidPnrException("No data returned from RetrievePNR.");

	var nav = xmlResponse.CreateNavigator();
	// ok: AIK_csharp_injection_XPathInjection
	var node = nav.SelectSingleNode("//PNRBFRetrieve/ErrText/Text");

}


internal static string GetPnrLocator(IXPathNavigable xmlResponse)
{
	var navigator = xmlResponse.CreateNavigator();
	const string xpathToPnrLocator = "//PNRBFRetrieve/GenPNRInfo/RecLoc";
	// ok: AIK_csharp_injection_XPathInjection
	var nav = navigator.Select(xpathToPnrLocator);

}


internal static List<String> GetPnrListFromXml(IXPathNavigable xmlResponse)
{
	const string search = "/QueueProcessing_10/QueuePNRList/PNRList/RecLocAry/RecLoc";
	var pnrs = new List<String>();
	var navigator = xmlResponse.CreateNavigator();
	 // ok: AIK_csharp_injection_XPathInjection
	var iterator = navigator.Select(search);
}