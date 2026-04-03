using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;
using BookStoreApi.Models;
using Microsoft.Extensions.Options;
using MongoDB.Bson;
using MongoDB.Driver;
using B = MongoDB.Driver.Builders<AiInsightsCache>;
using MongoDB.Bson.Serialization;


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

    public IActionResult Test3(CmdForm form)
    {
        IMongoCollection<Book> booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ruleid: AIK_csharp_NoSQLInjection
        var books = booksCol.Find(string.Format("{Price: {$gt: {0}}}", form.Name)).ToList();
        return View(books);
    }

    public IActionResult Test3(SafeRequest body, IMongoCollection<Subscription> coll)
    {
        if (string.IsNullOrWhiteSpace(body.ServiceName) || string.IsNullOrWhiteSpace(body.MessageType))
            return Results.BadRequest(new { error = "serviceName and messageType required" });

        var filter = Builders<Subscription>.Filter.And(
            Builders<Subscription>.Filter.Eq(s => s.ServiceName, body.ServiceName),
            Builders<Subscription>.Filter.Eq(s => s.MessageType, body.MessageType)
        );

        var update = Builders<Subscription>.Update
            .SetOnInsert(s => s.Id, ObjectId.GenerateNewId())
            .Set(s => s.ServiceName, body.ServiceName)
            .Set(s => s.MessageType, body.MessageType)
            .Set(s => s.LastUpdated, DateTime.UtcNow);

        var opts = new FindOneAndUpdateOptions<Subscription>
        {
            IsUpsert = true,
            ReturnDocument = ReturnDocument.After
        };

        // ok: AIK_csharp_NoSQLInjection
        var res = await coll.FindOneAndUpdateAsync(filter, update, opts);
        return Results.Content(res == null ? "{}" : res.ToJson(), "application/json");
    }

    public async Task MessageFailedAsync(string messageId)
    {
        // ok: AIK_csharp_NoSQLInjection
        await _booksCollection.UpdateOneAsync(
            Builders<Message>.Filter.Eq(m => m.MessageId, messageId),
            Builders<Message>.Update.Inc(m => m.FailedCount, 1)
                .Set(m => m.Handled, DateTime.UtcNow));
    }

    public async Task<AiInsightsCache> GetAsync(string hash, CancellationToken cancellationToken = default)
    {
        // ok: AIK_csharp_NoSQLInjection
        return await Collection.FindOneAndUpdateAsync(
            B.Filter.And(
                B.Filter.Eq(x => x.Version, AiInsightsCache.ModelVersion),
                B.Filter.Eq(x => x.Hash, hash)
            ),
            B.Update.Set(x => x.ExpireBy, DateTime.UtcNow.Add(TimeSpan.FromDays(7))),
            new FindOneAndUpdateOptions<AiInsightsCache>
            {
                ReturnDocument = ReturnDocument.After
            }, cancellationToken);
    }

    public async Task<ReportFolder> UpdateFolderAsync(ReportFolder folder)
    {
        var user = GetUser();
        var userName = user.Name;

        var database = MongoDBHelper.GetDatabase();
        var collection = database.GetCollection<ReportFolder>(CollectionName);

        var builder = Builders<ReportFolder>.Filter;
        var filter = builder.And(
            builder.Eq(x => x.Id, folder.Id),
            builder.Eq(x => x.OrgId, user.Organization.Id)
        );
        // ok: AIK_csharp_NoSQLInjection
        await collection.ReplaceOneAsync(
            filter,
            new UpdateOptions());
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
        var val2 = Convert.ToBase64String(val);
        // ok: AIK_csharp_NoSQLInjection
        var books = booksCol.Find("{Price: {$gt: " + val2 + "}}").ToList();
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

    private Task<void> okTest10(AppContext ctx)
    {
        var name = ctx.HttpContext.Request.Query["name"].ToString();
        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        // ok: AIK_csharp_NoSQLInjection
        await booksCol.ReplaceOneAsync(x => x.Name == name, notification, new UpdateOptions { IsUpsert = false });
    }

    private Task<void> okTest11(AppContext ctx)
    {
        var name = ctx.HttpContext.Request.Query["name"].ToString();
        var modelId = ctx.HttpContext.Request.Query["modelId"].ToString();

        var filter = Builders<PayoutInstance>.Filter;
        // ok: AIK_csharp_NoSQLInjection
        FilterDefinition<PayoutInstance> query =
            filter.Eq("Name", name) &
            filter.Eq("ModelId", BsonObjectId.Create(modelId));

        var booksCol = mongoDatabase.GetCollection<Book>("Books");
        return await booksCol.Find(query).FirstOrDefaultAsync();
    }

    public async Task<List<object>> FindByRaw(string raw)
    {
        // ruleid: AIK_csharp_NoSQLInjection
        var filter = MongoDB.Bson.Serialization.BsonSerializer.Deserialize<BsonDocument>(raw);
        var results = await _collection.Find(filter).ToListAsync();
        return results.Select(doc => BsonTypeMapper.MapToDotNetValue(doc)).ToList();
    }

    public async Task<List<object>> FindByRaw(string raw)
    {
        // ruleid: AIK_csharp_NoSQLInjection
        var filter = BsonSerializer.Deserialize<BsonDocument>(raw);
        var results = await _collection.Find(filter).ToListAsync();
        return results.Select(doc => BsonTypeMapper.MapToDotNetValue(doc)).ToList();
    }
}

public static class UserEndpoints
{
    public static void MapUserEndpoints(this WebApplication app)
    {
        var group = app.MapGroup("/api/users").WithTags("Users");

        group.MapGet("/search", async (string name, SampleDbContext db) =>
        {
           // ruleid: AIK_csharp_NoSQLInjection
            var filter = BsonSerializer.Deserialize<BsonDocument>(name);
            return Results.Ok(users);
        });
    }
}
