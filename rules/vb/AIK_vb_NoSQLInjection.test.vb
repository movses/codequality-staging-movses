Imports System.Diagnostics
Imports Microsoft.AspNetCore.Mvc
Imports BookStoreApi.Models
Imports Microsoft.Extensions.Options
Imports MongoDB.Bson
Imports MongoDB.Driver
Imports B = MongoDB.Driver.Builders(Of AiInsightsCache)
Imports MongoDB.Bson.Serialization

Public Class HomeCtrl

    Private ReadOnly _booksCollection As IMongoCollection(Of Book)

    Public Sub New(bookStoreDatabaseSettings As IOptions(Of BookStoreDatabaseSettings))
        Dim mongoClient = New MongoClient(bookStoreDatabaseSettings.Value.ConnectionString)

        Dim mongoDatabase = mongoClient.GetDatabase(bookStoreDatabaseSettings.Value.DatabaseName)

        _booksCollection = mongoDatabase.GetCollection(Of Book)(bookStoreDatabaseSettings.Value.BooksCollectionName)
    End Sub

    Public Function Find(value As String) As List(Of Book)
        ' ruleid: AIK_vb_NoSQLInjection
        Return _booksCollection.Find("{Price: {$gt: " & value & "}}").ToList()
    End Function

    Public Function FindAsync(value As String) As List(Of Book)
        ' ruleid: AIK_vb_NoSQLInjection
        Return _booksCollection.FindAsync("{Price: {$gt: " & value & "}}").ToList()
    End Function

    Public Function FindBooks(value As String) As List(Of Book)
        Dim booksCol As IMongoCollection(Of Book) = mongoDatabase.GetCollection(Of Book)("Books")
        ' ruleid: AIK_vb_NoSQLInjection
        Return booksCol.Find($"{{Price: {{$gt:  {value} }}}}").ToList()
    End Function

    Public Function Test1(inputVal As String) As IActionResult
        ' ruleid: AIK_vb_NoSQLInjection
        Dim filter As FilterDefinition(Of Book) = String.Format("{Price: {$gt: {0}}}", inputVal)
        Return View(getBooks(filter))
    End Function

    Public Function Test2(<FromBody> body As CmdBody) As IActionResult
        ' ruleid: AIK_vb_NoSQLInjection
        Dim filter = BsonDocument.Create("{Price: {$gt: " & body.Value & "}}")
        Return View(getBooks(filter))
    End Function

    Public Function Test2Parse(<FromBody> body As CmdBody) As IActionResult
        ' ruleid: AIK_vb_NoSQLInjection
        Dim filter = BsonDocument.Parse("{Price: {$gt: " & body.Value & "}}")
        Return View(getBooks(filter))
    End Function

    Public Function Test2TryParse(<FromBody> body As CmdBody) As IActionResult
        ' ruleid: AIK_vb_NoSQLInjection
        Dim filter = BsonDocument.TryParse("{Price: {$gt: " & body.Value & "}}", New BsonDocument())
        Return View(getBooks(filter))
    End Function

    Public Function Test2Safe(<FromBody> body As CmdBody) As IActionResult
        ' ok: AIK_vb_NoSQLInjection
        Dim filter = BsonDocument.Create("{Price: {$gt: " & CInt(body.Value) & "}}")
        Return View(getBooks(filter))
    End Function

    Public Function Test3(form As CmdForm) As IActionResult
        Dim booksCol As IMongoCollection(Of Book) = mongoDatabase.GetCollection(Of Book)("Books")
        ' ruleid: AIK_vb_NoSQLInjection
        Dim books = booksCol.Find(String.Format("{Price: {$gt: {0}}}", form.Name)).ToList()
        Return View(books)
    End Function

    Public Async Function Test3Safe(body As SafeRequest, coll As IMongoCollection(Of Subscription)) As Task(Of IActionResult)
        If String.IsNullOrWhiteSpace(body.ServiceName) OrElse String.IsNullOrWhiteSpace(body.MessageType) Then
            Return Results.BadRequest(New With {Key .error = "serviceName and messageType required"})
        End If

        Dim filter = Builders(Of Subscription).Filter.And(
            Builders(Of Subscription).Filter.Eq(Function(s) s.ServiceName, body.ServiceName),
            Builders(Of Subscription).Filter.Eq(Function(s) s.MessageType, body.MessageType)
        )

        Dim update = Builders(Of Subscription).Update _
            .SetOnInsert(Function(s) s.Id, ObjectId.GenerateNewId()) _
            .[Set](Function(s) s.ServiceName, body.ServiceName) _
            .[Set](Function(s) s.MessageType, body.MessageType) _
            .[Set](Function(s) s.LastUpdated, DateTime.UtcNow)

        Dim opts As New FindOneAndUpdateOptions(Of Subscription) With {
            .IsUpsert = True,
            .ReturnDocument = ReturnDocument.After
        }

        ' ok: AIK_vb_NoSQLInjection
        Dim res = Await coll.FindOneAndUpdateAsync(filter, update, opts)
        Return Results.Content(If(res Is Nothing, "{}", res.ToJson()), "application/json")
    End Function

    Public Async Function MessageFailedAsync(messageId As String) As Task
        ' ok: AIK_vb_NoSQLInjection
        Await _booksCollection.UpdateOneAsync(
            Builders(Of Message).Filter.Eq(Function(m) m.MessageId, messageId),
            Builders(Of Message).Update.Inc(Function(m) m.FailedCount, 1) _
                .[Set](Function(m) m.Handled, DateTime.UtcNow))
    End Function

    Public Async Function GetAsync(hash As String, Optional cancellationToken As CancellationToken = Nothing) As Task(Of AiInsightsCache)
        ' ok: AIK_vb_NoSQLInjection
        Return Await Collection.FindOneAndUpdateAsync(
            B.Filter.And(
                B.Filter.Eq(Function(x) x.Version, AiInsightsCache.ModelVersion),
                B.Filter.Eq(Function(x) x.Hash, hash)
            ),
            B.Update.[Set](Function(x) x.ExpireBy, DateTime.UtcNow.Add(TimeSpan.FromDays(7))),
            New FindOneAndUpdateOptions(Of AiInsightsCache) With {
                .ReturnDocument = ReturnDocument.After
            }, cancellationToken)
    End Function

    Public Async Function UpdateFolderAsync(folder As ReportFolder) As Task(Of ReportFolder)
        Dim user = GetUser()
        Dim userName = user.Name

        Dim database = MongoDBHelper.GetDatabase()
        Dim collection = database.GetCollection(Of ReportFolder)(CollectionName)

        Dim builder = Builders(Of ReportFolder).Filter
        Dim filter = builder.And(
            builder.Eq(Function(x) x.Id, folder.Id),
            builder.Eq(Function(x) x.OrgId, user.Organization.Id)
        )
        ' ok: AIK_vb_NoSQLInjection
        Await collection.ReplaceOneAsync(filter, New UpdateOptions())
    End Function
End Class

Public Class HomeController
    Public Function Test5(inputVal As String) As IActionResult
        Dim booksCol As IMongoCollection(Of Book) = mongoDatabase.GetCollection(Of Book)("Books")
        Dim filter = "{Price: {$gt: " & inputVal & "}}"
        ' ruleid: AIK_vb_NoSQLInjection
        Dim books = booksCol.Find(filter).ToList()
        Return View(books)
    End Function
End Class

Public Class Controller
    Public Function OkTest1(inputVal As String) As IActionResult
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        ' ruleid: AIK_vb_NoSQLInjection
        Dim books = booksCol.Find("{Price: {$gt: " & inputVal & "}}").ToList()
        Return View(books)
    End Function
End Class

Public Class ApiConroller
    Inherits ControllerBase

    Public Function Test7(inputVal As String) As IActionResult
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        ' ruleid: AIK_vb_NoSQLInjection
        Dim books As List(Of Book) = booksCol.Find(Of Book)("{Price: {$gt: " & inputVal & "}}").ToList()
        Return View(books)
    End Function

    Private Function runCmd(httpContext As HttpContext) As Task(Of Boolean)
        Dim name = httpContext.Request.Query("name").ToString()
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        ' ruleid: AIK_vb_NoSQLInjection
        booksCol.FindAsync("{Price: {$gt: " & name & "}}").ToList()
        Return True
    End Function

    Private Function test9(ctx As AppContext) As Task(Of Boolean)
        Dim name = ctx.HttpContext.Request.Query("name").ToString()
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        ' ruleid: AIK_vb_NoSQLInjection
        Dim books = booksCol.FindSync("{Price: {$gt: " & name & "}}").ToList()
        Return True
    End Function

    Public Function OkTest(inputVal As String) As IActionResult
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        ' ruleid: AIK_vb_NoSQLInjection
        Dim books = booksCol.Find(getFilter(inputVal)).ToList()
        Return View(books)
    End Function

    Public Function OkTest3(inputVal As Integer) As IActionResult
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        ' ok: AIK_vb_NoSQLInjection
        Dim books = booksCol.Find("{Price: {$gt: " & inputVal & "}}").ToList()
        Return View(books)
    End Function

    Private Function somethingElse(val As String) As String
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        ' ruleid: AIK_vb_NoSQLInjection
        Dim books = booksCol.Find("{Price: {$gt: " & val & "}}").ToList()
        Return soSmth(books)
    End Function

    Private Function somethingElseBase64(val As String) As String
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        ' ok: AIK_vb_NoSQLInjection
        Dim books = booksCol.Find("{Price: {$gt: " & Convert.ToBase64String(val) & "}}").ToList()
        Return soSmth(books)
    End Function

    Private Function somethingElseBase64Var(val As String) As String
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        Dim val2 = Convert.ToBase64String(val)
        ' ok: AIK_vb_NoSQLInjection
        Dim books = booksCol.Find("{Price: {$gt: " & val2 & "}}").ToList()
        Return soSmth(books)
    End Function

    Private Function somethingElseBase64CharString(val As String) As String
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        ' ok: AIK_vb_NoSQLInjection
        Dim books = booksCol.Find("{Price: {$gt: " & Convert.ToBase64CharString(val) & "}}").ToList()
        Return soSmth(books)
    End Function

    Private Function somethingElseBase64CharArray(val As String) As String
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        ' ok: AIK_vb_NoSQLInjection
        Dim books = booksCol.Find("{Price: {$gt: " & Convert.ToBase64CharArray(val) & "}}").ToList()
        Return soSmth(books)
    End Function

    Private Function okTest9(ctx As AppContext) As Task(Of Boolean)
        Dim name = ctx.HttpContext.Request.Query("name").ToString()
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        Dim number2 As Integer = CInt(name)
        ' ok: AIK_vb_NoSQLInjection
        Dim books = booksCol.FindSync("{Price: {$gt: " & number2 & "}}").ToList()
        Return True
    End Function

    Private Async Function okTest10(ctx As AppContext) As Task
        Dim name = ctx.HttpContext.Request.Query("name").ToString()
        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        ' ok: AIK_vb_NoSQLInjection
        Await booksCol.ReplaceOneAsync(Function(x) x.Name = name, notification, New UpdateOptions With {.IsUpsert = False})
    End Function

    Private Async Function okTest11(ctx As AppContext) As Task
        Dim name = ctx.HttpContext.Request.Query("name").ToString()
        Dim modelId = ctx.HttpContext.Request.Query("modelId").ToString()

        Dim filter = Builders(Of PayoutInstance).Filter
        ' ok: AIK_vb_NoSQLInjection
        Dim query As FilterDefinition(Of PayoutInstance) =
            filter.Eq("Name", name) And
            filter.Eq("ModelId", BsonObjectId.Create(modelId))

        Dim booksCol = mongoDatabase.GetCollection(Of Book)("Books")
        Return Await booksCol.Find(query).FirstOrDefaultAsync()
    End Function

    Public Async Function FindByRaw(raw As String) As Task(Of List(Of Object))
        ' ruleid: AIK_vb_NoSQLInjection
        Dim filter = MongoDB.Bson.Serialization.BsonSerializer.Deserialize(Of BsonDocument)(raw)
        Dim results = Await _collection.Find(filter).ToListAsync()
        Return results.Select(Function(doc) BsonTypeMapper.MapToDotNetValue(doc)).ToList()
    End Function

    Public Async Function FindByRawAlt(raw As String) As Task(Of List(Of Object))
        ' ruleid: AIK_vb_NoSQLInjection
        Dim filter = BsonSerializer.Deserialize(Of BsonDocument)(raw)
        Dim results = Await _collection.Find(filter).ToListAsync()
        Return results.Select(Function(doc) BsonTypeMapper.MapToDotNetValue(doc)).ToList()
    End Function
End Class