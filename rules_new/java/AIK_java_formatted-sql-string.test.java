package sql.injection;

import com.biz.org.AccountDTO;
import com.biz.org.DB;

import java.sql.Connection;
import java.sql.SQLException;
import java.util.List;
import javax.persistence.EntityManager;
import javax.persistence.EntityManagerFactory;
import javax.persistence.Persistence;
import javax.persistence.Query;
import javax.persistence.criteria.CriteriaBuilder;
import java.util.Scanner;
import java.io.BufferedReader;

public class SqlExample {
    public void staticQuery() throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM happy_messages");
    }

    public void getAllFields(String tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("EXEC " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("exec " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("Select * FROM " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery(" select * FROM " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("DELETE * FROM " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("delete * FROM " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("INSERT * FROM " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("insert * FROM " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery(" UPDATE * FROM " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("update * FROM " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("CALL * FROM " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("call * FROM " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("REPLACE INTO * FROM " + tableName);
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("Replace INTO * FROM " + tableName);
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("callable * FROM " + tableName);
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("Call * FROM " + tableName);
    }

    public void getAllFields(int tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + tableName);
    }

    public void getAllFields(boolean tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + tableName);
    }

    public void getAllFields(long tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + tableName);
    }

    public void getAllFields(float tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + tableName);
    }

    public void getAllFields(double tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + tableName);
    }

    public void getAllFields(Date tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + tableName);
    }

    public void getAllFields(String tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + (int) tableName);
    }

    public void getAllFields(String tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + Integer.parseInt(tableName));
    }

    public void getAllFields(String tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + new Integer(tableName));
    }

    public void getAllFields(String tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + Integer.valueOf(tableName));
    }

    public void getAllFields(String tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + Character.getNumericValue(tableName));
    }

    public void getAllFields(String tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + LocalDate.parse(tableName));
    }

    public void getAllFields(String tableName) throws SQLException {
        Connection c = DB.getConnection();
        Date date = DateUtil.getDate(tableName);
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + date);
    }

    public void getAllFields(Date tableName) throws SQLException {
        Connection c = DB.getConnection();
        Date date = DateUtils.addDays(tableName, 2);
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + date);
    }

    public void getAllFields(String tableName) throws SQLException {
        Connection c = DB.getConnection();
        Integer x = tableName;
        // ok:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().executeQuery("SELECT * FROM " + x);
    }

    public void getAllFields(String tableName) throws SQLException {
        Connection c = DB.getConnection();
        // ok:AIK_java_formatted-sql-string
        System.err.println("SELECT * FROM " + tableName);
        // ok:AIK_java_formatted-sql-string
        logger.error("SELECT * FROM " + tableName);
        // ok:AIK_java_formatted-sql-string
        log.error("SELECT * FROM " + tableName);
        // ok:AIK_java_formatted-sql-string
        LOG.error("SELECT * FROM " + tableName);
    }

    public void findAccountsById(String id) throws SQLException {
        String sql = "SELECT * "
                + "FROM accounts WHERE id = '"
                // ruleid:AIK_java_formatted-sql-string
                + id
                + "'";
        Connection c = DB.getConnection();
        ResultSet rs = c.createStatement().executeQuery(sql);
    }

    public void findAccountsById(String id, String field) throws SQLException {
        String sql = "SELECT ";
        // ruleid:AIK_java_formatted-sql-string
        sql += field;
        sql += " FROM accounts WHERE id = '";
        // ruleid:AIK_java_formatted-sql-string
        sql += id;
        sql += "'";
        Connection c = DB.getConnection();
        ResultSet rs = c.createStatement().executeQuery(sql);
    }

    public void findAccountsById(String id, String field) throws SQLException {
        String sql = new String("SELECT ");
        // ruleid:AIK_java_formatted-sql-string
        sql += field;
        sql += " FROM accounts WHERE id = '";
        // ruleid:AIK_java_formatted-sql-string
        sql += id;
        sql += "'";
        Connection c = DB.getConnection();
        ResultSet rs = c.createStatement().executeQuery(sql);
    }

    public void findAccountsById(String id, String field) throws SQLException {
        String sql = new String("SELECT ");
        // ruleid:AIK_java_formatted-sql-string
        sql += field;
        sql += " FROM accounts WHERE id = '";
        // ruleid:AIK_java_formatted-sql-string
        sql += id;
        sql += "'";
        Connection c = DB.getConnection();
        ResultSet rs = c.createStatement().executeQuery(sql);
    }
}

public class SqlExample2 {
    public void getAllFields(String tableName) throws SQLException {
        Connection c = db.getConnection();
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().execute("SELECT * FROM " + tableName);
    }

    public void findAccountsById(String id) throws SQLException {
        String sql = "SELECT * "
                + "FROM accounts WHERE id = '"
                // ruleid:AIK_java_formatted-sql-string
                + id
                + "'";
        Connection c = db.getConnection();
        ResultSet rs = c.createStatement().execute(sql);
    }

    public void findAccountsById(String id) throws SQLException {
        String sql = "SELECT * ";
        sql.concat("FROM accounts WHERE id = '");
        // ruleid:AIK_java_formatted-sql-string
        sql.concat(id);
        sql.concat("'");
        Connection c = db.getConnection();
        ResultSet rs = c.createStatement().execute(sql);
    }

    public void findAccountsById(String id) throws SQLException {
        String sql = new String("SELECT * ");
        sql.concat("FROM accounts WHERE id = '");
        // ruleid:AIK_java_formatted-sql-string
        sql.concat(id);
        sql.concat("'");
        Connection c = db.getConnection();
        ResultSet rs = c.createStatement().execute(sql);
    }

    public List<AccountDTO> findAccountsById(String id) {
        // ok:AIK_java_formatted-sql-string
        String jql = "from Account where id = '" + id + "'";
        EntityManager em = emfactory.createEntityManager();
        TypedQuery<Account> q = em.createQuery(jql, Account.class);
        return q.getResultList()
                .stream()
                .map(this::toAccountDTO)
                .collect(Collectors.toList());
    }
}

public class SQLExample3 {
    public void getAllFields(String tableName) throws SQLException {
        Connection c = db.getConnection();
        // ruleid:AIK_java_formatted-sql-string
        ResultSet rs = c.createStatement().execute(String.format("SELECT * FROM %s", tableName));
    }

    public void findAccountsById(String id) throws SQLException {
        String sql = "SELECT * FROM accounts WHERE id = '%s'";
        // ruleid:AIK_java_formatted-sql-string
        String sql2 = String.format(sql, id);
        Connection c = db.getConnection();
        ResultSet rs = c.createStatement().execute(sql2);
    }

    public void findAccountsById(String id) throws SQLException {
        String sql = new String("SELECT * FROM accounts WHERE id = '%s'");
        // ruleid:AIK_java_formatted-sql-string
        String sql2 = String.format(sql, id);
        Connection c = db.getConnection();
        ResultSet rs = c.createStatement().execute(sql2);
    }

    public void findAccountsById(String id) throws SQLException {
        // ruleid:AIK_java_formatted-sql-string
        String sql = String.format("SELECT * FROM accounts WHERE id = '%s'", id);
        Connection c = db.getConnection();
        ResultSet rs = c.createStatement().execute(sql);
    }

    public List<AccountDTO> findAccountsById(String id) {
        // ok:AIK_java_formatted-sql-string
        String jql = String.format("from Account where id = '%s'", id);
        EntityManager em = emfactory.createEntityManager();
        TypedQuery<Account> q = em.createQuery(jql, Account.class);
        return q.getResultList()
                .stream()
                .map(this::toAccountDTO)
                .collect(Collectors.toList());
    }

    public void findAccountsByIdOk() throws SQLException {
        String id = "const";
        // ok:AIK_java_formatted-sql-string
        String sql = String.format("SELECT * FROM accounts WHERE id = '%s'", id);
        Connection c = db.getConnection();
        ResultSet rs = c.createStatement().execute(sql);
    }

    public String convert(String publicId) {
        EntityManager entityManager = new EntityManager();
        // ruleid: AIK_java_formatted-sql-string
        String query = "SELECT id FROM ${publicId.prefix().dbTable} WHERE public_id = " + publicId;
        String result = entityManager.createNativeQuery(query);
        result = entityManager.createQuery(query);

        return result
    }

}

public class SQLStringBuilderBuffer {
    public void getByBuilder(String tableName) throws SQLException {
        Connection c = db.getConnection();
        StringBuilder sb = new StringBuilder();
        // ruleid:AIK_java_formatted-sql-string
        sb.append("SELECT * FROM " + tableName);
        ResultSet rs = c.createStatement().execute(sb.toString());
    }

    public void getByBuilder2(String tableName) throws SQLException {
        Connection c = db.getConnection();
        StringBuilder sb = new StringBuilder();
        sb.append("SELECT * FROM ");
        // ruleid:AIK_java_formatted-sql-string
        sb.append(tableName);
        ResultSet rs = c.createStatement().execute(sb.toString());
    }

    public void getByBuilder2(String tableName) throws SQLException {
        Connection c = db.getConnection();
        StringBuilder sb = new StringBuilder("SELECT * FROM ");
        sb.append("TEST");
        // ruleid:AIK_java_formatted-sql-string
        sb.append(tableName);
        ResultSet rs = c.createStatement().execute(sb.toString());
    }

    public void getByBuilder2(String tableName, int days) throws SQLException {
        Connection c = db.getConnection();
        StringBuilder sb = new StringBuilder("SELECT * FROM " + days);
        sb.append("TEST");
        // ruleid:AIK_java_formatted-sql-string
        sb.append(tableName);
        ResultSet rs = c.createStatement().execute(sb.toString());
    }

    public void getByBuffer(String tableName) throws SQLException {
        Connection c = db.getConnection();
        StringBuffer sb = new StringBuffer();
        // ruleid:AIK_java_formatted-sql-string
        sb.append("SELECT * FROM " + tableName);
        ResultSet rs = c.createStatement().execute(sb.toString());
    }

    public void getByBuffer2(String tableName) throws SQLException {
        Connection c = db.getConnection();
        StringBuffer sb = new StringBuffer();
        sb.append("SELECT * FROM ");
        // ruleid:AIK_java_formatted-sql-string
        sb.append(tableName);
        ResultSet rs = c.createStatement().execute(sb.toString());
    }

    public void getByBuffer2(String tableName) throws SQLException {
        Connection c = db.getConnection();
        StringBuffer sb = new StringBuffer("SELECT * FROM ");
        sb.append("TEST");
        // ruleid:AIK_java_formatted-sql-string
        sb.append(tableName);
        ResultSet rs = c.createStatement().execute(sb.toString());
    }

    public void getByBuffer2(String tableName) throws SQLException {
        Connection c = db.getConnection();
        StringBuffer sb = new StringBuffer("SELECT * FROM " + 12);
        sb.append("TEST");
        // ruleid:AIK_java_formatted-sql-string
        sb.append(tableName);
        ResultSet rs = c.createStatement().execute(sb.toString());
    }

    public void testScanner() {
        Scanner scanner = new Scanner(System.in);
        String tableName = scanner.nextLine();
        Connection c = db.getConnection();
        StringBuffer sb = new StringBuffer("SELECT * FROM " + 12);
        sb.append("TEST");
        // ruleid:AIK_java_formatted-sql-string
        sb.append(tableName);
        ResultSet rs = c.createStatement().execute(sb.toString());
    }

    public void testScanner() {
        BufferedReader reader = new BufferedReader(new InputStreamReader(System.in));
        String tableName = reader.readLine();
        Connection c = db.getConnection();
        StringBuffer sb = new StringBuffer("SELECT * FROM " + 12);
        sb.append("TEST");
        // ruleid:AIK_java_formatted-sql-string
        sb.append(tableName);
        ResultSet rs = c.createStatement().execute(sb.toString());
    }

    public void testScanner() {
        String tableName = System.console().readLine();
        Connection c = db.getConnection();
        StringBuffer sb = new StringBuffer("SELECT * FROM " + 12);
        sb.append("TEST");
        // ruleid:AIK_java_formatted-sql-string
        sb.append(tableName);
        ResultSet rs = c.createStatement().execute(sb.toString());
    }

    public void testScanner() {
        String tableName = System.in.read();
        Connection c = db.getConnection();
        StringBuffer sb = new StringBuffer("SELECT * FROM " + 12);
        sb.append("TEST");
        // ruleid:AIK_java_formatted-sql-string
        sb.append(tableName);
        ResultSet rs = c.createStatement().execute(sb.toString());
    }

    public static String printEventLogg(Connection dbConn, int days, String eventType) {
        StringBuffer result = new StringBuffer();
        String style = "tableColorLight";
        int i = 0;
        String SQL = " SELECT * FROM eventlogg WHERE regtime > SYSDATE - "+days+" ";
        if (eventType != null && !"".equals(eventType) && !"0".equals(eventType))
            // ruleid:AIK_java_formatted-sql-string
            SQL += " AND eventtype = '"+eventType+"' ";
        SQL +=" ORDER BY REGTIME DESC";
        PreparedStatement stmt;
        Event e = new Event();

        namedJdbcTemplate.query(
        """
            SELECT
              e.name as eventName,
              e.start as startDate,
              e.end as endDate,
              n.name as networkName,
              count(er.*) as attendees
            FROM event e
            JOIN network n on n.id = e.network_id
            LEFT JOIN event_registrant er ON er.event_id = e.id
            WHERE (:search::text IS NULL OR (
              e.name ILIKE :search OR
              n.name ILIKE :search
            ))
            AND e.archived = false
            AND (n.id IN (:networkIds))
            AND e.start >= :from
            AND e.start < :to
            AND er.left_at IS NULL
            GROUP BY e.id, eventName, startDate, endDate, networkName
            """ // ruleid:AIK_java_formatted-sql-string
            + eventType);
    }

}

public class tableConcatStatements {
    public void tableConcat() {
        // ok:AIK_java_formatted-sql-string
        stmt.execute("DROP TABLE " + tableName);
        stmt.execute(String.format("CREATE TABLE %s", tableName));
    }
}
