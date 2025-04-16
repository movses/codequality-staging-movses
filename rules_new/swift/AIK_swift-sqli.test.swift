import SQLite3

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
    // ruleid: AIK_swift-sqli
    let query = "SELECT * FROM users WHERE username = " + anotherVariable + username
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
    // ruleid: AIK_swift-sqli
    let query = String(format: "SELECT * FROM users WHERE username = %@", username)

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
