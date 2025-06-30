using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;
using BookStoreApi.Models;
using Microsoft.Extensions.Options;
using MongoDB.Bson;
using MongoDB.Driver;


public class HomeCtrl
{

    private readonly IMongoCollection<Book> _booksCollection;

    public HomeCtrl(IOptions<BookStoreDatabaseSettings> bookStoreDatabaseSettings)
    {
        var mongoClient = new MongoClient(
            bookStoreDatabaseSettings.Value.ConnectionString);

        var mongoDatabase = mongoClient.GetDatabase(
            bookStoreDatabaseSettings.Value.DatabaseName);

        _booksCollection = mongoDatabase.GetCollection<Book>(
            bookStoreDatabaseSettings.Value.BooksCollectionName);
    }

    public List<Book> Find(string value) {
      // ruleid: AIK_csharp_NoSQLInjection
      return _booksCollection.Find("{Price: {$gt: " + value + "}}").ToList();
    }

    public List<Book> Find(string value) {
      // ruleid: AIK_csharp_NoSQLInjection
      return _booksCollection.FindAsync("{Price: {$gt: " + value + "}}").ToList();
    }

    public List<Book> Find(string value) {
      IMongoCollection<Book> booksCol = mongoDatabase.GetCollection<Book>("Books");
      // ruleid: AIK_csharp_NoSQLInjection
      return booksCol.Find($"{{Price: {{$gt:  {value} }}}}").ToList();
    }

    public IActionResult Test1(string inputVal)
    {
        // ruleid: AIK_csharp_NoSQLInjection
        FilterDefinition<Book> filter = string.Format("{Price: {$gt: {0}}}", inputVal);
        return View(getBooks(filter));
    }

    public IActionResult Test2([FromBody] CmdBody body)
    {
        // ruleid: AIK_csharp_NoSQLInjection
        var filter = BsonDocument.Create("{Price: {$gt: " + body.Value + "}}");
        return View(getBooks(filter));
    }

    public IActionResult Test2([FromBody] CmdBody body)
    {
        // ok: AIK_csharp_NoSQLInjection
        var filter = BsonDocument.Create("{Price: {$gt: " + (int) body.Value + "}}");
        return View(getBooks(filter));
    }

    public IActionResult Test3(CmdForm form)
    {
        IMongoCollection<Book> booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ruleid: AIK_csharp_NoSQLInjection
        var books = booksCol.Find(string.Format("{Price: {$gt: {0}}}", form.Name)).ToList();
        return View(books);
    }

}

public class HomeController
{
    public IActionResult Test5(string inputVal)
    {
        IMongoCollection<Book> booksCol = mongoDatabase.GetCollection<Book>("Books");
        var filter = "{Price: {$gt: " + inputVal + "}}";
        // ruleid: AIK_csharp_NoSQLInjection
        var books = booksCol.Find(filter).ToList();
        return View(books);
    }

}

public class Controller
{
    public IActionResult OkTest1(string inputVal)
    {
        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ruleid: AIK_csharp_NoSQLInjection
        var books = booksCol.Find("{Price: {$gt: " + inputVal + "}}").ToList();
        return View(books);
    }

}

public class ApiConroller : ControllerBase
{
    public IActionResult Test7(string inputVal)
    {
        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ruleid: AIK_csharp_NoSQLInjection
        List<Book> books = booksCol.Find<Book>("{Price: {$gt: " + inputVal + "}}").ToList();
        return View(books);
    }

    private Task<bool> runCmd(HttpContext httpContext)
    {
        var name = httpContext.Request.Query["name"].ToString();
        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ruleid: AIK_csharp_NoSQLInjection
        booksCol.FindAsync("{Price: {$gt: " + name + "}}").ToList();
        return true;
    }

    private Task<bool> test9(AppContext ctx)
    {
        var name = ctx.HttpContext.Request.Query["name"].ToString();
        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ruleid: AIK_csharp_NoSQLInjection
        var books = booksCol.FindSync("{Price: {$gt: " + name + "}}").ToList();
        return true;
    }

    public IActionResult OkTest(string inputVal)
    {
        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ruleid: AIK_csharp_NoSQLInjection
        var books = booksCol.Find(getFilter(inputVal)).ToList();
        return View(books);
    }

    public IActionResult OkTest3(int inputVal)
    {
        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ok: AIK_csharp_NoSQLInjection
        var books = booksCol.Find("{Price: {$gt: " + inputVal + "}}").ToList();
        return View(books);
    }

    private string somethingElse(string val)
    {
        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ruleid: AIK_csharp_NoSQLInjection
        var books = booksCol.Find("{Price: {$gt: " + val + "}}").ToList();
        return soSmth(books);
    }

    private string somethingElse(string val)
    {
        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ok: AIK_csharp_NoSQLInjection
        var books = booksCol.Find("{Price: {$gt: " + Convert.ToBase64String(val) + "}}").ToList();
        return soSmth(books);
    }

    private string somethingElse(string val)
    {
        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ok: AIK_csharp_NoSQLInjection
        var books = booksCol.Find("{Price: {$gt: " + Convert.ToBase64CharString(val) + "}}").ToList();
        return soSmth(books);
    }

    private string somethingElse(string val)
    {
        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ok: AIK_csharp_NoSQLInjection
        var books = booksCol.Find("{Price: {$gt: " + Convert.ToBase64CharArray(val) + "}}").ToList();
        return soSmth(books);
    }

    private Task<bool> okTest9(AppContext ctx)
    {
        var name = ctx.HttpContext.Request.Query["name"].ToString();
        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        int number2 = (int) name;
        // ok: AIK_csharp_NoSQLInjection
        var books = booksCol.FindSync("{Price: {$gt: " + number2 + "}}").ToList();
        return true;
    }
}
