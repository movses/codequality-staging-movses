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

    public IActionResult Test2([FromBody] CmdBody body)
    {
        // ruleid: AIK_csharp_NoSQLInjection
        var filter = BsonDocument.Create("{Price: {$gt: " + body.Value + "}}");
        return View(getBooks(filter));
    }

    public IActionResult Test2([FromBody] CmdBody body)
    {
        // ruleid: AIK_csharp_NoSQLInjection
        var filter = BsonDocument.Parse("{Price: {$gt: " + body.Value + "}}");
        return View(getBooks(filter));
    }

    public IActionResult Test2([FromBody] CmdBody body)
    {
        // ruleid: AIK_csharp_NoSQLInjection
        var filter = BsonDocument.TryParse("{Price: {$gt: " + body.Value + "}}", new BsonDocument());
        return View(getBooks(filter));
    }

    public IActionResult Test2([FromBody] CmdBody body)
    {
        // ok: AIK_csharp_NoSQLInjection
        var filter = BsonDocument.Create("{Price: {$gt: " + (int) body.Value + "}}");
        return View(getBooks(filter));
    }
}
