import FMDB
import FluentKit
import Foundation
import GRDB
import SQLite
import SQLite3
import UIKit
import Vapor
import NSLog
import XLogger
import SCLogger
import os.log
import OSLog

// OSLog set (real-life scenario)
let netLogger = Logger(subsystem: "com.myapp.network", category: "HTTP")

func findUser(byUsername username: String) {
    var db: OpaquePointer?

    // Open connection
    if sqlite3_open("example.db", &db) != SQLITE_OK {
        print("Error opening database")
        return
    }

    defer { sqlite3_close(db) }

    // ruleid: AIK_swift-sqli
    let query = "SELECT * FROM users WHERE username = '\(username)'"
    // ruleid: AIK_swift-sqli
    let query = "SELECT * FROM users WHERE username = " + username
    let query =
    // ruleid: AIK_swift-sqli
        "SELECT * FROM users WHERE username = " + anotherVariable + username
    let query = """
        SELECT * FROM users
        // ruleid: AIK_swift-sqli
        WHERE username = '\(username)'
        """
    let query = """
        SELECT * FROM users
        WHERE username =
        // ruleid: AIK_swift-sqli
        """ + username

    var query1 = "SELECT * FROM users WHERE username"
    // ruleid: AIK_swift-sqli
    query1.append(username)
    var query2 = "SELECT * FROM users WHERE username"
    // ruleid: AIK_swift-sqli
    query2 += username
    let query = String(
        format: "SELECT * FROM users WHERE username = %@",
    // ruleid: AIK_swift-sqli
        username
    )

    var statement: OpaquePointer?

    if sqlite3_prepare_v2(db, query, -1, &statement, nil) == SQLITE_OK {
        while sqlite3_step(statement) == SQLITE_ROW {
            let userId = sqlite3_column_int(statement, 0)
            let userName = String(cString: sqlite3_column_text(statement, 1))
            print("User ID: \(userId), Username: \(userName)")
        }
    } else {
        let errorMessage = String(cString: sqlite3_errmsg(db))
        print("Query error: \(errorMessage)")
    }

    sqlite3_finalize(statement)
}

func vaporSources(req: Request) throws -> String {
    let a: String = req.parameters.get("id")!
    let b: String? = req.query["search"]
    let c: String = req.headers["X-User"].first ?? ""
    let d = try req.content.decode(UserDTO.self).name
    let body = req.body.string ?? ""
    // ruleid: AIK_swift-sqli
    return "SELECT * FROM users WHERE id = '\(a)'"
}

func kituraSource(request: RouterRequest) -> String {
    let name = request.parameters["name"] ?? ""
    // ruleid: AIK_swift-sqli
    return "SELECT * FROM users WHERE name = '" + name + "'"
}

func urlSource(url: URL) -> String {
    let comps = URLComponents(url: url, resolvingAgainstBaseURL: false)
    let q = comps?.queryItems?.first(where: { $0.name == "q" })?.value ?? ""
    // ruleid: AIK_swift-sqli
    return "SELECT * FROM logs WHERE msg = '\(q)'"
}

class SearchVC: UIViewController {
    @IBOutlet var searchField: UITextField!
    func runQuery(db: OpaquePointer) {
        let term = searchField.text ?? ""
        // ruleid: AIK_swift-sqli
        let sql = "SELECT * FROM items WHERE name LIKE '%\(term)%'"
        sqlite3_exec(db, sql, nil, nil, nil)
    }
}

func handleDeepLink(_ url: URL) -> String {
    let user = url.lastPathComponent
    // ruleid: AIK_swift-sqli
    return "SELECT * FROM users WHERE handle = '\(user)'"
}

func pasteboardSource() -> String {
    let s = UIPasteboard.general.string ?? ""
    // ruleid: AIK_swift-sqli
    return "INSERT INTO notes(body) VALUES ('\(s)')"
}

func cliSource() -> String {
    let arg = CommandLine.arguments[1]
    let env = ProcessInfo.processInfo.environment["USER_FILTER"] ?? ""
    // ruleid: AIK_swift-sqli
    return "SELECT * FROM t WHERE k = '\(arg)' AND f = '\(env)'"
}

func stdinSource() -> String {
    let line = readLine()
    // ruleid: AIK_swift-sqli
    return "DELETE FROM tasks WHERE name = '\(line)'"
}

class Bridge: NSObject, WKScriptMessageHandler {
    func userContentController(
        _ c: WKUserContentController,
        didReceive m: WKScriptMessage
    ) {
        let payload = (m.body as? String) ?? ""
        // ruleid: AIK_swift-sqli
        let sql = "UPDATE prefs SET v = '\(payload)' WHERE k = 'x'"
        _ = sql
        // ok: AIK_swift-sqli
        Logger.promptYesNo("UPDATE prefs SET v = '\(payload)' WHERE k = 'x'")
        // ok: AIK_swift-sqli
        NSLog("UPDATE prefs SET v = '\(payload)' WHERE k = 'x'")
        // ok: AIK_swift-sqli
        logSqlError(message: "UPDATE prefs SET v = '\(payload)' WHERE k = 'x'")
        // ok: AIK_swift-sqli
        netLogger.info("UPDATE prefs SET v = '\(payload)' WHERE k = 'x'")
        // ok: AIK_swift-sqli
        os_log("UPDATE prefs SET v = '\(payload)' WHERE k = 'x'", log: networkLog, type: .info, id)
        // ok: AIK_swift-sqli
        debugPrint("UPDATE prefs SET v = '\(payload)' WHERE k = 'x'")
        // ok: AIK_swift-sqli
        Logger.shared.debugPrint("UPDATE prefs SET v = '\(payload)' WHERE k = 'x'")
    }
}

func sqliteCAPI(db: OpaquePointer, name: String) {
    // ruleid: AIK_swift-sqli
    let sql = "SELECT * FROM users WHERE name = '" + name + "'"
    sqlite3_exec(db, sql, nil, nil, nil)

    var stmt: OpaquePointer?
    // ruleid: AIK_swift-sqli
    sqlite3_prepare_v2(db, "SELECT id FROM u WHERE n='\(name)'", -1, &stmt, nil)

    // ok: AIK_swift-sqli
    sqlite3_prepare_v2(db, "SELECT id FROM u WHERE n = ?", -1, &stmt, nil)
    sqlite3_bind_text(stmt, 1, name, -1, nil)
}

func fmdb(db: FMDatabase, email: String) throws {
    // ruleid: AIK_swift-sqli
    try db.executeQuery("SELECT * FROM u WHERE email = '\(email)'", values: nil)
    // ruleid: AIK_swift-sqli
    db.executeStatements("DELETE FROM u WHERE email = '" + email + "'")

    // ok: AIK_swift-sqli
    try db.executeQuery("SELECT * FROM u WHERE email = ?", values: [email])
    // ok: AIK_swift-sqli
    try db.executeUpdate(
        "DELETE FROM u WHERE email = ?",
        withArgumentsIn: [email]
    )
}

func grdb(db: Database, search: String) throws {
    // ruleid: AIK_swift-sqli
    try db.execute(sql: "SELECT * FROM items WHERE name LIKE '%\(search)%'")
    let rows = try Row.fetchAll(
        db,
    // ruleid: AIK_swift-sqli
        sql: "SELECT * FROM t WHERE k='" + search + "'"
    )
    _ = rows

    // ok: AIK_swift-sqli
    try db.execute(
        sql: "SELECT * FROM items WHERE name LIKE ?",
        arguments: ["%\(search)%"]
    )
}

func sqliteSwift(db: Connection, term: String) throws {
    // ruleid: AIK_swift-sqli
    try db.execute("SELECT * FROM users WHERE name = '\(term)'")
    // ruleid: AIK_swift-sqli
    _ = try db.prepare("SELECT * FROM users WHERE name = '" + term + "'")

    let users = Table("users")
    let name = Expression<String>("name")
    // ok: AIK_swift-sqli
    _ = try db.prepare(users.filter(name == term))
}

func fluent(db: any Database, q: String) async throws {
    // ruleid: AIK_swift-sqli
    try await db.raw("SELECT * FROM users WHERE name = '\(q)'").all().get()

    // ok: AIK_swift-sqli
    try await db.raw("SELECT * FROM users WHERE name = \(bind: q)").all().get()
}

func pg(conn: PostgresConnection, name: String) async throws {
    // ruleid: AIK_swift-sqli
    _ = try await conn.simpleQuery("SELECT * FROM u WHERE n = '\(name)'")
}

func concatShapes(db: OpaquePointer, t: String) {
    // ruleid: AIK_swift-sqli
    let s1 = "SELECT * FROM x WHERE c = '" + t + "'"
    // ruleid: AIK_swift-sqli
    let s2 = "SELECT * FROM x WHERE c = '\(t)'"
    // ruleid: AIK_swift-sqli
    let s3 = String(format: "SELECT * FROM x WHERE c = '%@'", t)
    // ruleid: AIK_swift-sqli
    let s4 = "SELECT * FROM x WHERE c = ".appending("'\(t)'")
    // ruleid: AIK_swift-sqli
    let s5 = ["SELECT * FROM x WHERE c =", "'\(t)'"].joined(separator: " ")
    var s6 = "SELECT * FROM x WHERE c = '"
    // ruleid: AIK_swift-sqli
    s6.append(t)
    s6.append("'")
    // ruleid: AIK_swift-sqli
    var s7 = "SELECT * FROM x WHERE c = '".append(t)
    for s in [s1, s2, s3, s4, s5, s6] { sqlite3_exec(db, s, nil, nil, nil) }
}

func intCoercion(db: OpaquePointer, raw: String) {
    guard let id = Int(raw) else { return }
    // ok: AIK_swift-sqli
    let sql = "SELECT * FROM users WHERE id = \(id)"
    sqlite3_exec(db, sql, nil, nil, nil)
}

func uuidCoercion(db: OpaquePointer, raw: String) {
    guard let u = UUID(uuidString: raw) else { return }
    // ok: AIK_swift-sqli
    let sql = "SELECT * FROM sessions WHERE id = '\(u.uuidString)'"
    sqlite3_exec(db, sql, nil, nil, nil)
}

func allowlistOrder(db: Database, dirRaw: String) throws {
    let allowed: Set<String> = ["asc", "desc"]
    guard allowed.contains(dirRaw.lowercased()) else { return }
    let dir = dirRaw.lowercased()
    // ok: AIK_swift-sqli
    try db.execute(sql: "SELECT * FROM t ORDER BY name \(dir)")
}

func regexAllowlist(db: Database, col: String) throws {
    let regexValidation = #/^[A-Za-z][A-Za-z0-9]{0,30}$/#
    guard (try? regexValidation.wholeMatch(in: col)) != nil
    else { return }
    // ok: AIK_swift-sqli
    try db.execute(sql: "SELECT \(col) FROM t")
}

func parameterBinding(db: OpaquePointer, name: String) {
    var stmt: OpaquePointer?
    // ok: AIK_swift-sqli
    sqlite3_prepare_v2(db, "SELECT id FROM u WHERE n = ?", -1, &stmt, nil)
    sqlite3_bind_text(stmt, 1, name, -1, nil)
    sqlite3_step(stmt)
    sqlite3_finalize(stmt)
}

func notSanitizers(db: OpaquePointer, t: String) {
// (see the docs https://developer.apple.com/documentation/foundation/nscharacterset/urlqueryallowed)
    let a =
        t.addingPercentEncoding(withAllowedCharacters: .urlQueryAllowed) ?? ""
    // ruleid: AIK_swift-sqli
    let s1 = "SELECT * FROM x WHERE c = '\(a)'"
    let b = t.replacingOccurrences(of: "'", with: "''")

    // ok: AIK_swift-sqli
    let s2 = "SELECT * FROM x WHERE c = '\(b)'"

    let c = t.trimmingCharacters(in: .whitespaces).lowercased()
    // ruleid: AIK_swift-sqli
    let s3 = "SELECT * FROM x WHERE c = '\(c)'"

    // ok: AIK_swift-sqli
    let count = try db.fetchOne(Int.self, SQLRequest("SELECT COUNT(*) FROM users WHERE username = ?", arguments: [c]))

    let quotedString = SQLiteDatabase.quote(c)
    // ok: AIK_swift-sqli
    let query = "INSERT INTO settings (key, value) VALUES ('special_key', \(quotedString))"

    for s in [s1, s2, s3] { sqlite3_exec(db, s, nil, nil, nil) }
}

func replacingWithRegex(db: OpaquePointer, col: String) {
    let cleaned = col.replacing(/[^A-Za-z0-9_]/, with: "")
    guard !cleaned.isEmpty else { return }
    // ok: AIK_swift-sqli
    let sql = "SELECT \(cleaned) FROM t"
    sqlite3_exec(db, sql, nil, nil, nil)
}

public static func DummyData(id : Int, is_valid : Bool) -> [ProductExtended] {
    var result = [ProductExtended]()
    
    let select = "SELECT ProductDB._id AS productId, ProductDB.name AS productName, ProductDB.identifier, ProductDB.barCode, ProductDB.categoryId,"
    + " ProductCategoryDB.categoryName, ProductDB.subcategoryId,"
    + " ProductCategoryDB.subcategoryName, BrandDB.name AS brandName, ProductDB.brandId,"
    + " CompanyDB.name AS companyName, BrandDB.companyId, ProductDB.indispensable"
    
    let from = " FROM ProductDB"
    
    let joins = " LEFT JOIN BrandDB ON BrandDB._id = ProductDB.brandId"
    + " LEFT JOIN CompanyDB ON CompanyDB._id = BrandDB.companyId"
    + " LEFT JOIN ProductCategoryDB ON ProductDB.categoryId = ProductCategoryDB.categoryId"
    + " AND ProductDB.subcategoryId = ProductCategoryDB.subcategoryId"
    
    let whereConcat = " WHERE ProductDB.indispensable = \(is_valid)"
    // ok: AIK_swift-sqli
    let queryResult = SharkORM.rawQuery(select + from + joins + whereConcat)
}

private func getFooBardata(from foobar: FooBarKey) -> String {
    var metadata = [String]()
    metadata.append("Key: \(foobar.key ?? "nil")")
// ok: AIK_swift-sqli
    metadata.append("Update at: \(foobar.updatedAt?.toISO() ?? "nil")")

    return metadata
}

public static func getFooBardata2(id : Int, section : Int, itemOffset : Int32, itemCountToLoad : Int32, is_valid : Bool) -> [ProductExtended] {
    var result = [ProductExtended]()
    
    let select = "SELECT ProductDB._id AS productId, ProductDB.name AS productName, ProductDB.identifier, ProductDB.barCode, ProductDB.categoryId,"
    + " ProductCategoryDB.categoryName, PointOfInterestProductDB.theoricalStock, PointOfInterestProductDB.theoricalPrice,"
    
    let from = " FROM ProductDB JOIN PointOfInterestProductDB ON PointOfInterestProductDB.productId = ProductDB._id"
    
    let joins = " LEFT JOIN BrandDB ON BrandDB._id = ProductDB.brandId"
    + " LEFT JOIN CompanyDB ON CompanyDB._id = BrandDB.companyId"
    
    let whereConcat = " WHERE PointOfInterestProductDB.pointOfInterestId = \(id)"
    + " AND SectionProductDB.section = \(section) AND ProductDB.indispensable = \(is_valid)"
    
    let limit = " LIMIT \(itemCountToLoad) OFFSET \(itemOffset)"
    // ok: AIK_swift-sqli
    let queryResult = SharkORM.rawQuery(select + from + joins + whereConcat + limit)
}