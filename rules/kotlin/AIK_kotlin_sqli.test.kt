package sql.injection

import com.biz.org.AccountDTO
import com.biz.org.DB
import java.sql.Connection
import java.sql.SQLException
import javax.persistence.EntityManager

class SqlExample {
    fun staticQuery() {
        val c: Connection = DB.getConnection()
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM happy_messages")
    }
    
    fun getAllFields(tableName: String) {
        val c: Connection = DB.getConnection()
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery(" select * FROM " + tableName)
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("DELETE * FROM " + tableName)
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("delete * FROM " + tableName)
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("INSERT * FROM " + tableName)
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("insert * FROM " + tableName)
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery(" UPDATE * FROM " + tableName)
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("update * FROM " + tableName)
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("CALL * FROM " + tableName)
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("call * FROM " + tableName)
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("REPLACE INTO * FROM " + tableName)
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("Replace INTO * FROM " + tableName)
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("callable * FROM " + tableName)
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("Call * FROM " + tableName)
    }

    fun getAllFields1(tableName: String): String {
        // ok:AIK_kotlin_sqli
        return c.createStatement().executeQuery("blablabla ${tableName}")
    }
    fun getAllFields2(tableName: String): String {
        // ruleid:AIK_kotlin_sqli
        return c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }
    fun getAllFields3(tableName: String): String {
        // ruleid:AIK_kotlin_sqli
        return c.createStatement().executeQuery("SELECT * FROM $tableName")
    }
    fun getAllFields4(tableName: String): String {
        // ruleid:AIK_kotlin_sqli
        return c.createStatement().executeQuery("SELECT * FROM ${tableName}")
    }
    fun getAllFields5(tableName: String): String {
        // ruleid:AIK_kotlin_sqli
        return c.createStatement().executeQuery("""SELECT * FROM ${tableName}""")
    }
    fun getAllFields6(tableName: String): String {
        return c.createStatement().executeQuery("SELECT * FROM " +
        // ruleid:AIK_kotlin_sqli
                "${tableName}")
    }
    fun getAllFields7(tableName: String): String {
        return c.createStatement().executeQuery("""SELECT * FROM
                // ruleid:AIK_kotlin_sqli
                ${tableName}""")
    }
    fun getAllFields8(tableName: String): String {
        return c.createStatement().executeQuery("""SELECT * FROM 
                AND IN 
                // ruleid:AIK_kotlin_sqli
                ${tableName}""")
    }
    fun getAllFields9(tableName: String, second: Int): String {
        return c.createStatement().executeQuery("""SELECT * FROM 
                AND IN
                $second
                OR
                // ruleid:AIK_kotlin_sqli
                ${tableName}""")
    }
    fun getAllFields10(tableName: String, second: Int): String {
        return c.createStatement().executeQuery("""SELECT * FROM 
                AND IN
                $second
                AND IN
                $second
                AND IN
                $second
                AND IN
                $second
                AND IN
                $second
                AND IN
                $second
                AND IN
                $second
                AND IN
                $second
                OR
                // ruleid:AIK_kotlin_sqli
                ${tableName}""")
    }
    fun getAllFields11(tableName: String, second: Int): String {
        // ruleid:AIK_kotlin_sqli
        return c.createStatement().executeQuery("SELECT * FROM $second AND ${tableName}")
    }

    // ruleid:AIK_kotlin_sqli
    fun getAllFields12(tableName: String)= c.createStatement().executeQuery("SELECT * FROM " + tableName)

    fun getAllFields13(tableName: Int) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields14(tableName: Boolean) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    @kotlin.Throws(SQLException::class)
    fun getAllFields15(tableName: Long) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields16(tableName: Float) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields17(tableName: Double) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields18(tableName: Date) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields19(tableName: UInt) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields20(tableName: ULong) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields21(tableName: LocalDate) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields22(tableName: LocalTime) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields23(tableName: LocalDateTime) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields24(tableName: ZonedDateTime) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields25(tableName: OffsetDateTime) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields26(tableName: OffsetTime) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields27(tableName: Instant) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields28(tableName: Duration) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields29(tableName: Period) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields30(tableName: Year) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields31(tableName: YearMonth) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields32(tableName: MonthDay) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields33(tableName: Time) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields34(tableName: Timestamp) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields35(tableName: TimeZone) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields36(tableName: DateTimePeriod) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName)
    }

    fun getAllFields37(tableName: String) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName.toInt())
    }

    fun getAllFields38(tableName: String) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName.equals("blabal"))
    }

    fun getAllFields39(tableName: String) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName.toLong())
    }

    fun getAllFields40(tableName: String) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName.toFloat())
    }

    fun getAllFields41(tableName: String) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName.toDouble())
    }

    fun getAllFields42(tableName: String) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName.toUInt())
    }

    fun getAllFields43(tableName: String) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName.toULong())
    }

    fun getAllFields44(tableName: String) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + tableName.toIntOrNull())
    }

    fun getAllFields45(tableName: String?) {
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + LocalDate.parse(tableName))
    }

    fun getAllFields46(tableName: String?) {
        // ok:AIK_kotlin_sqli
        Console.print("SELECT * FROM " + tableName)
    }

    fun getAllFields47(tableName: String?) {
        // ok:AIK_kotlin_sqli
        logger.write("SELECT * FROM " + tableName)
    }

    fun getAllFields48(tableName: String?) {
        val date: Date = LocalDate.parse(tableName)
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + date)
    }

    fun getAllFields49(tableName: String?) {
        val date: Date = LocalDateTime.parse(tableName)
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + date)
    }

    fun getAllFields50(tableName: String?) {
        val date: Date = ZonedDateTime.parse(tableName)
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + date)
    }

    fun getAllFields51(tableName: String?) {
        val instant = Instant.from(tableName)
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + instant)
    }

    fun getAllFields52(tableName: String?) {
        val formatter = SimpleDateFormat("yyyy-MM-dd HH:mm")
        val date = formatter.parse(tableName)
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + date)
    }

    fun getAllFields53(tableName: Date?) {
        val date: Date = DateUtils.addDays(tableName, 2)
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + date)
    }

    fun getAllFields54(tableName: String) {
        val c: Connection = DB.getConnection()
        val x: Integer = tableName
        // ok:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().executeQuery("SELECT * FROM " + x)
    }

    fun getAllFields55(tableName: String) {
        val c: Connection = DB.getConnection()
        // ok:AIK_kotlin_sqli
        System.err.println("SELECT * FROM " + tableName)
        // ok:AIK_kotlin_sqli
        logger.error("SELECT * FROM " + tableName)
    }

    fun findAccountsById(id: String) {
        val sql: String = ("SELECT * "
                + "FROM accounts WHERE id = '"
                // ruleid:AIK_kotlin_sqli
                + id
                + "'")
        val c: Connection = DB.getConnection()
        val rs: ResultSet = c.createStatement().executeQuery(sql)
    }

    fun findAccountsById1(id: String?, field: String?) {
        var sql: String? = "SELECT "
        // ruleid:AIK_kotlin_sqli
        sql += field
        sql += " FROM accounts WHERE id = '"
        // ruleid:AIK_kotlin_sqli
        sql += id
        sql += "'"
        val c: Connection = DB.getConnection()
        val rs: ResultSet = c.createStatement().executeQuery(sql)
    }

    fun findAccountsById2(id: String?, field: String?) {
        var sql: String? = "SELECT " + " * FROM"
        // ruleid:AIK_kotlin_sqli
        sql += field
        sql += " FROM accounts WHERE id = '"
        // ruleid:AIK_kotlin_sqli
        sql += id
        sql += "'"
        val c: Connection = DB.getConnection()
        val rs: ResultSet = c.createStatement().executeQuery(sql)
    }

    fun findAccountsById3(id: String?, field: String?) {
        var sql: String? = String("SELECT ")
        // ruleid:AIK_kotlin_sqli
        sql += field
        sql += " FROM accounts WHERE id = '"
        // ruleid:AIK_kotlin_sqli
        sql += id
        sql += "'"
        val c: Connection = DB.getConnection()
        val rs: ResultSet = c.createStatement().executeQuery(sql)
    }

    fun findAccountsById4(id: String?, field: String?) {
        var sql: String? = String("SELECT ")
        // ruleid:AIK_kotlin_sqli
        sql += field
        sql += " FROM accounts WHERE id = '"
        // ruleid:AIK_kotlin_sqli
        sql += id
        sql += "'"
        val c: Connection = DB.getConnection()
        val rs: ResultSet = c.createStatement().executeQuery(sql)
    }
}

class SqlExample2 {
    fun getAllFields(tableName: String) {
        val c: Connection = db.getConnection()
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().execute("SELECT * FROM " + tableName)
    }

    fun findAccountsById(id: String) {
        val sql: String = ("SELECT * "
                + "FROM accounts WHERE id = '"
                // ruleid:AIK_kotlin_sqli
                + id
                + "'")
        val c: Connection = db.getConnection()
        val rs: ResultSet = c.createStatement().execute(sql)
    }

    fun findAccountsById1(id: String?) {
        val sql: String = "SELECT * "
        sql.plus("FROM accounts WHERE id = '")
        // ruleid:AIK_kotlin_sqli
        sql.plus(id)
        sql.plus("'")
        val c: Connection = db.getConnection()
        val rs: ResultSet = c.createStatement().execute(sql)
    }

    fun findAccountsById2(id: String?) {
        val sql: String = "SELECT * " + "WHERE "
        sql.plus("FROM accounts WHERE id = '")
        // ruleid:AIK_kotlin_sqli
        sql.plus(id)
        sql.plus("'")
        val c: Connection = db.getConnection()
        val rs: ResultSet = c.createStatement().execute(sql)
    }

    fun findAccountsById3(id: String?) {
        val sql: String = String("SELECT * ")
        sql.plus("FROM accounts WHERE id = '")
        // ruleid:AIK_kotlin_sqli
        sql.plus(id)
        sql.plus("'")
        val c: Connection = db.getConnection()
        val rs: ResultSet = c.createStatement().execute(sql)
    }

    fun findAccountsById4(id: String): List<AccountDTO> {
        // ok:AIK_kotlin_sqli
        val jql: String = "from Account where id = '" + id + "'"
        val em: EntityManager = emfactory.createEntityManager()
        val q: TypedQuery<Account> = em.createQuery(jql, Account::class.java)
        return q.getResultList()
            .stream()
            .map(this::toAccountDTO)
            .collect(Collectors.toList())
    }
}

class SQLExample3 {

    fun getAllFields(tableName: String?) {
        val c: Connection = db.getConnection()
        // ruleid:AIK_kotlin_sqli
        val rs: ResultSet = c.createStatement().execute(String.format("SELECT * FROM %s", tableName))
    }

    fun findAccountsById(id: String?) {
        val sql: String = "SELECT * FROM accounts WHERE id = '%s'"
        // ruleid:AIK_kotlin_sqli
        val sql2: String = String.format(sql, id)
        val c: Connection = db.getConnection()
        val rs: ResultSet = c.createStatement().execute(sql2)
    }

    fun findAccountsById1(id: String?) {
        val sql: String = "SELECT * FROM accounts WHERE id = '%s'" + " something"
        // ruleid:AIK_kotlin_sqli
        val sql2: String = String.format(sql, id)
        val c: Connection = db.getConnection()
        val rs: ResultSet = c.createStatement().execute(sql2)
    }

    fun findAccountsById2(id: String?) {
        val sql: String = String("SELECT * FROM accounts WHERE id = '%s'")
        // ruleid:AIK_kotlin_sqli
        val sql2: String = String.format(sql, id)
        val c: Connection = db.getConnection()
        val rs: ResultSet = c.createStatement().execute(sql2)
    }

    fun findAccountsById3(id: String?) {
        val sql: String = String("SELECT * FROM accounts WHERE id = '%s'"+ " something")
        // ruleid:AIK_kotlin_sqli
        val sql2: String = String.format(sql, id)
        val c: Connection = db.getConnection()
        val rs: ResultSet = c.createStatement().execute(sql2)
    }

    fun findAccountsById4(id: String?) {
        // ruleid:AIK_kotlin_sqli
        val sql: String = String.format("SELECT * FROM accounts WHERE id = '%s'", id)
        val c: Connection = db.getConnection()
        val rs: ResultSet = c.createStatement().execute(sql)
    }

    fun findAccountsById5(id: String?) {
        val sql = buildString {
            append("SELECT * FROM accounts WHERE id = ")
            append(" ")
            // ruleid:AIK_kotlin_sqli
            append(id)
        }
    }

    fun findAccountsById6(id: String?) {
        val sql = buildString {
            append("SELECT * FROM accounts WHERE id = ")
            append(" ")
            // ruleid:AIK_kotlin_sqli
            append(id)
            append(" ")
        }
    }

    fun findAccountsById7(id: String?): List<AccountDTO> {
        // ok:AIK_kotlin_sqli
        val jql: String = String.format("from Account where id = '%s'", id)
        val em: EntityManager = emfactory.createEntityManager()
        val q: TypedQuery<Account> = em.createQuery(jql, Account::class.java)
        return q.getResultList()
            .stream()
            .map(this::toAccountDTO)
            .collect(Collectors.toList())
    }
    
    fun findAccountsByIdOk() {
        val id: String = "const"
        // ok:AIK_kotlin_sqli
        val sql: String = String.format("SELECT * FROM accounts WHERE id = '%s'", id)
        val c: Connection = db.getConnection()
        val rs: ResultSet = c.createStatement().execute(sql)
    }

    fun convert(publicId: String): String {
        val entityManager: EntityManager = EntityManager()
        // ruleid: AIK_kotlin_sqli
        val query: String = "SELECT id FROM \${publicId.prefix().dbTable} WHERE public_id = " + publicId
        var result: String = entityManager.createNativeQuery(query)
        result = entityManager.createQuery(query)

        return result
    }
}

class SQLStringBuilderBuffer {
    
    fun getByBuilder(tableName: String) {
        val c: Connection = db.getConnection()
        val sb: StringBuilder = StringBuilder()
        // ruleid:AIK_kotlin_sqli
        sb.append("SELECT * FROM " + tableName)
        val rs: ResultSet = c.createStatement().execute(sb.toString())
    }
    
    fun getByBuilder2(tableName: String?) {
        val c: Connection = db.getConnection()
        val sb: StringBuilder = StringBuilder()
        sb.append("SELECT * FROM ")
        // ruleid:AIK_kotlin_sqli
        sb.append(tableName)
        val rs: ResultSet = c.createStatement().execute(sb.toString())
    }
    
    fun getByBuilder3(tableName: String?) {
        val c: Connection = db.getConnection()
        val sb: StringBuilder = StringBuilder("SELECT * FROM ")
        sb.append("TEST")
        // ruleid:AIK_kotlin_sqli
        sb.append(tableName)
        val rs: ResultSet = c.createStatement().execute(sb.toString())
    }
    
    fun getByBuilder4(tableName: String?, days: Int) {
        val c: Connection = db.getConnection()
        val sb: StringBuilder = StringBuilder("SELECT * FROM " + days)
        sb.append("TEST")
        // ruleid:AIK_kotlin_sqli
        sb.append(tableName)
        val rs: ResultSet = c.createStatement().execute(sb.toString())
    }
    
    fun getByBuffer(tableName: String) {
        val c: Connection = db.getConnection()
        val sb: StringBuffer = StringBuffer()
        // ruleid:AIK_kotlin_sqli
        sb.append("SELECT * FROM " + tableName)
        val rs: ResultSet = c.createStatement().execute(sb.toString())
    }
}