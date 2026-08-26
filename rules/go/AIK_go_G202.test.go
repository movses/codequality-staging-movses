package main

import (
	"context"
	"database/sql"
	"fmt"
	"log"
	"os"
	"regexp"
	"strings"
	
	"github.com/volatiletech/strmangle"
	"gorm.io/gorm"
)

type Product struct {
	Id       int
	Name     string
	Category string
	Price    string
}

type User struct {
	name string
	id   int64
}

const(
GLOBAL = "SELECT * FROM users WHERE username = "
)

func CheckIfUserExists(user User) error {
	// ruleid: AIK_go_G202
	rows, err := db.Query(GLOBAL + user.name + " AND password =123")
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil
}

func SelectUser(user User) {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ok: AIK_go_G202
	q := fmt.Sprintf("SELECT name FROM users where name = ?")
	_, err = db.PrepareContext(context.Background(), q, user.name)
	if err != nil {
		log.Fatal(err)
	}
	return

}

func CheckIfUserExists2(user User) error {
	// ok: AIK_go_G202
	rows, err := db.Query("SELECT * FROM users WHERE username = " + pq.QuoteIdentifier(user.name))
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil
}

func GetProducts(ctx context.Context, db *sql.Conn, category string) ([]Product, error) {
	// ruleid: AIK_go_G202
	rows, err := db.QueryContext(ctx, "SELECT * FROM product WHERE category=1"+category)
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	var products []Product
	for rows.Next() {
		var product Product
		if err := rows.Scan(&product.Id, &product.Name, &product.Category, &product.Price); err != nil {
			return nil, err
		}
		products = append(products, product)
	}
	return products, nil
}

func GetUsers(ctx context.Context, db *sql.DB, id string) error {
	// ruleid: AIK_go_G202
	_, err := db.ExecContext(ctx, "SELECT * FROM users WHERE id='"+id+"'")
	if err != nil {
		return err
	}

	return nil
}

func GetProductsSoldout(ctx context.Context, db *sql.Stmt, category string) error {
	// ruleid: AIK_go_G202
	_ = db.QueryRow("SELECT * FROM product WHERE category='" + category + "' AND status = 'sold_out'")
	return nil
}

func InsertUsers(ctx context.Context, db *sql.Stmt, name string) error {
	// ok: AIK_go_G202
	_, err := db.Exec("INSERT INTO user (name) VALUES (?)", name)
	if err != nil {
		return err
	}

	return nil
}

func AddUser(username string) error {
	db, err := sql.Open("sqlite3", "file::memory:?cache=shared")
	if err != nil {
		log.Fatalln("unexpected sql.Open error:", err)
	}

	// ruleid: AIK_go_G202
	q := fmt.Sprintf("SELECT * FROM foo where name = '%s'", username)
	_, err = db.Exec(q)
	if err != nil {
		return err
	}

	return nil
}

func AddCar(name2 string) {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	tx, err := db.Begin()
	if err != nil {
		panic(err)
	}
	defer tx.Rollback()
	// ruleid: AIK_go_G202
	q := fmt.Sprintf("select * from cars where name = '%s'", name2)
	rows, err := tx.QueryContext(context.Background(), q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
	if err := tx.Commit(); err != nil {
		panic(err)
	}
}

func SelectUsername(username string) {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	q := "SELECT name FROM users WHERE username = '" + username + "'"
	_, err = db.Exec(q, "params")
	if err != nil {
		panic(err)
	}
}

// ok: AIK_go_G202
const staticQuery = "SELECT * FROM foo WHERE age < 32"

func main() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	rows, err := db.Query(staticQuery)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func main2(name string) {
	db, err := sql.Open("postgres", "localhost")
	if err != nil {
		panic(err)
	}

	// ok: AIK_go_G202
	q := fmt.Sprintf("SELECT * FROM %s where id = 1", pq.QuoteIdentifier(name))
	rows, err := db.Query(q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func main3(name string) {
	db, err := sql.Open("postgres", "localhost")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	q := fmt.Sprintf("SELECT * FROM %s where id = 1", name)
	rows, err := db.Query(q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func main4(name string) {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	rows, err := db.QueryContext(context.Background(), "select * from foo where name = "+name)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func bad1() {
	db, err := sql.Open("mysql", "theUser:thePassword@/theDbName")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	query = "SELECT name FROM users WHERE age=" + req.FormValue("age")
	db.Query(query)
}

func bad1() {
	db, err := sql.Open("mysql", "theUser:thePassword@/theDbName")
	if err != nil {
		panic(err)
	}
	b := []byte("SELECT name FROM users WHERE age=")
	// ruleid: AIK_go_G202
	b = append(b, req.FormValue("age")...)
	query := string(b)

	db.Query(query)
}

func bad1() {
	db, err := sql.Open("mysql", "theUser:thePassword@/theDbName")
	if err != nil {
		panic(err)
	}
	var builder strings.Builder
	builder.WriteString("SELECT name FROM users WHERE age=")
	// ruleid: AIK_go_G202
	builder.WriteString(req.FormValue("age"))
	query := builder.String()

	db.Query(query)
}

func bad2(db *sql.DB) {
	query = "SELECT name FROM users WHERE age="
	// ruleid: AIK_go_G202
	query += req.FormValue("age")
	db.QueryRow(query)
}

func good3(db *sql.DB) {
	// ok: AIK_go_G202
	query = fmt.Sprintf("SELECT * FROM users WHERE email='%s';", email)
	db.Exec(query)
}

func bad4(db *sql.DB) {
	// ruleid: AIK_go_G202
	db.Exec("SELECT name FROM users WHERE age=" + req.FormValue("age"))
}

func good5(db *sql.DB) {
	// ok: AIK_go_G202
	db.Exec(fmt.Sprintf("SELECT * FROM users WHERE email='%s';", email))
}

func ok1(db *sql.DB) {
	// ok: AIK_go_G202
	query = fmt.Sprintf("SELECT * FROM users WHERE email=hello;")
	db.Exec(query)
}

func ok2(db *sql.DB) {
	// ok: AIK_go_G202
	query = "SELECT name FROM users WHERE age=" + "3"
	db.Query(query)
}

func ok3(db *sql.DB) {
	// ok: AIK_go_G202
	query = "SELECT name FROM users WHERE age="
	query += "3"
	db.Query(query)
}

func ok4(db *sql.DB) {
	// ok: AIK_go_G202
	db.Exec("INSERT INTO users(name, email) VALUES($1, $2)",
		"Jon Calhoun", "jon@calhoun.io")
}

func ok5(db *sql.DB) {
	// ok: AIK_go_G202
	db.Exec("SELECT name FROM users WHERE age=" + "3")
}

func ok6(db *sql.DB) {
	// ok: AIK_go_G202
	db.Exec(fmt.Sprintf("SELECT * FROM users WHERE email=hello;"))
}

func bad6() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	q := fmt.Sprintf("SELECT * FROM foo where name = '%s'", os.Args[1])
	rows, err := db.Query(q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func bad7() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	q := fmt.Sprintf("select * from foo where name = '%s'", os.Args[1])
	rows, err := db.Query(q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func bad8() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	q := fmt.Sprintf("select * from foo where name = '%s'", os.Args[1])
	rows, err := db.QueryContext(context.Background(), q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func bad9() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	tx, err := db.Begin()
	if err != nil {
		panic(err)
	}
	defer tx.Rollback()
	// ruleid: AIK_go_G202
	q := fmt.Sprintf("select * from foo where name = '%s'", os.Args[1])
	rows, err := tx.QueryContext(context.Background(), q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
	if err := tx.Commit(); err != nil {
		panic(err)
	}
}

func ok7() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// TODO should be ok
	// ruleid: AIK_go_G202
	q := fmt.Sprintf("SELECT * FROM foo where id = %d", os.Args[1])
	rows, err := db.Query(q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

// ok: AIK_go_G202
const staticQuery = "SELECT * FROM foo WHERE age < 32"

func ok8() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	rows, err := db.Query(staticQuery)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func ok9() {
	db, err := sql.Open("postgres", "localhost")
	if err != nil {
		panic(err)
	}
	// ok: AIK_go_G202
	q := fmt.Sprintf("SELECT * FROM %s where id = 1", pq.QuoteIdentifier(os.Args[1]))
	rows, err := db.Query(q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()

	// ok: AIK_go_G202
	sql := fmt.Sprintf("UPDATE `action_history` SET %s WHERE %s",
		strmangle.SetParamNames("`", "`", 0, os.Args[1]),
		strmangle.WhereClauseRepeated(string(dialect.LQ), string(dialect.RQ), 0, actionHistoryPrimaryKeyColumns, len(o)))

}

const Table = "foo"

func ok10() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ok: AIK_go_G202
	q := fmt.Sprintf("SELECT * FROM %s where id = 1", Table)
	rows, err := db.Query(q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func bad10() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	q := fmt.Sprintf("SELECT * FROM foo where\n name = '%s'", os.Args[1])
	rows, err := db.Query(q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func bad11() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	q := fmt.Sprintf("SELECT * FROM foo where\nname = '%s'", os.Args[1])
	rows, err := db.Query(q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func bad12() {
	var name string
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	q := fmt.Sprintf("SELECT name FROM users where id = '%s'", os.Args[1])
	row := db.QueryRow(q)
	err = row.Scan(&name)
	if err != nil {
		panic(err)
	}
	defer db.Close()
}

func bad13() {
	var name string
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	q := fmt.Sprintf("SELECT name FROM users where id = '%s'", os.Args[1])
	err = db.QueryRow(q).Scan(&name)
	if err != nil {
		panic(err)
	}
	defer db.Close()
}

func ok11() {
	var album string
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ok: AIK_go_G202
	stmt, err := db.Prepare("SELECT * FROM album WHERE id = ?")
	if err != nil {
		log.Fatal(err)
	}
	stmt.QueryRow(fmt.Sprintf("%s", os.Args[1])).Scan(&album)
	if err != nil {
		if err == sql.ErrNoRows {
			log.Fatal(err)
		}
	}
	defer stmt.Close()
}

func bad16() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}

	// ruleid: AIK_go_G202
	q := "INSERT INTO foo (name) VALUES ('" + os.Args[0] + "')"
	rows, err := db.Query(q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func bad17() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	rows, err := db.Query("SELECT * FROM foo WHERE name = " + os.Args[1])
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func bad18() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	rows, err := db.Query("select * from foo where name = " + os.Args[1])
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func bad18() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ok: AIK_go_G202
	rows, err := db.Query("select(from foo where name = " + os.Args[1])
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func bad20() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	rows, err := db.QueryContext(context.Background(), "select * from foo where name = "+os.Args[1])
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func bad21() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	tx, err := db.Begin()
	if err != nil {
		panic(err)
	}
	defer tx.Rollback()
	// ruleid: AIK_go_G202
	rows, err := tx.QueryContext(context.Background(), "select * from foo where name = "+os.Args[1])
	if err != nil {
		panic(err)
	}
	defer rows.Close()
	if err := tx.Commit(); err != nil {
		panic(err)
	}
}

func bad22() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G202
	rows, err := db.Query("SELECT * FROM foo" + "WHERE name = " + os.Args[1])
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

// ok: AIK_go_G202
var staticQuery2 = "SELECT * FROM foo WHERE age < "

func ok12() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	rows, err := db.Query(staticQuery2 + "32")
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}

func main() {
	db, err := sql.Open("mysql", "user:password@/dbname")
	if err != nil {
		panic(err.Error())
	}
	defer db.Close()

	var userInput string
	fmt.Println("Enter username:")
	fmt.Scanln(&userInput)

	var userID string
	// ruleid: AIK_go_G202
	query := fmt.Sprintf("SELECT id FROM users WHERE username = '%s'", userInput) // SQL Injection 취약점
	err = db.QueryRow(query).Scan(&userID)
	if err != nil {
		panic(err.Error())
	}
	fmt.Println("User ID:", userID)
}

func processPrompt(db *sql.DB, userPrompt string) (string, []string, error) {
	// Regular expression to match @UUID
	re := regexp.MustCompile(`@([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})`)
	// Find all matches
	matches := re.FindAllStringSubmatch(userPrompt, -1)
	if len(matches) == 0 {
		// No UUIDs found, return the original prompt and an empty slice of LoraUrls
		return "children's book illustration, " + userPrompt, []string{}, nil
	}
	// Extract UUIDs
	uuids := make([]string, len(matches))
	for i, match := range matches {
		uuids[i] = match[1]
	}
	// Prepare the query
	query := fmt.Sprintf("SELECT CharacterId, TriggerWord, LoraUrl FROM CharactersV2 WHERE CharacterId IN (%s)",
		// ruleid: AIK_go_G202
		strings.Join(uuids, ","))
	// Convert []string to []interface{} for db.Query
	args := make([]interface{}, len(uuids))
	for i, v := range uuids {
		args[i] = v
	}
	// Execute the query
	rows, err := db.Query(query, args...)
	if err != nil {
		return "", nil, fmt.Errorf("database query failed: %v", err)
	}
	defer rows.Close()
	// Map to store UUID to CharacterV2
	characterMap := make(map[string]structs.CharacterV2)
	// Map to store unique LoraUrls
	uniqueLoraUrls := make(map[string]struct{})
	// Scan the results
	for rows.Next() {
		var char structs.CharacterV2
		if err := rows.Scan(&char.ID, &char.TriggerWord, &char.LoraUrl); err != nil {
			return "", nil, fmt.Errorf("error scanning row: %v", err)
		}
		characterMap[char.ID] = char
		if char.LoraUrl != "" {
			uniqueLoraUrls[char.LoraUrl] = struct{}{}
		}
	}
	if err := rows.Err(); err != nil {
		return "", nil, fmt.Errorf("error iterating rows: %v", err)
	}
	// Replace UUIDs with TriggerWords
	processedPrompt := re.ReplaceAllStringFunc(userPrompt, func(match string) string {
		uuid := strings.TrimPrefix(match, "@")
		if char, ok := characterMap[uuid];
		 ok {
			return char.TriggerWord
		}
		// If UUID not found in database, leave it as is
		return match
	})
	// Convert unique LoraUrls map to slice
	loraUrls := make([]string, 0, len(uniqueLoraUrls))
	for url := range uniqueLoraUrls {
		loraUrls = append(loraUrls, url)
	}
	// Prepend the constant part of the prompt
	finalPrompt := "children's book illustration, " + processedPrompt
	return finalPrompt, loraUrls, nil
}

func (db *Database) getAlarmIds(alarm AlarmRow) ([]int64, error) {
	// ok: AIK_go_G202
	query := `SELECT id FROM alarms WHERE
		batteryNo = ? AND stringNo = ? AND containerNo = ? AND
		logicalAddress = ? AND physicalAddress = ? AND wiring = ? AND
		measurementType = ? AND element = ?`
	args := []interface{}{
		alarm.BatteryNo, alarm.StringNo, alarm.ContainerNo,
		alarm.LogicalAddress, alarm.PhysicalAddress,
		int(alarm.Wiring),
		int(alarm.Measurement),
		int(alarm.Element),
	}
	if !alarm.StartTime.IsZero() {
		query += ` AND startTime = ?`
		args = append(args, alarm.StartTime.UTC())
	}
	if !alarm.EndTime.IsZero() {
		query += ` AND endTime = ?`
		args = append(args, alarm.EndTime.UTC())
	} else {
		query += ` AND endTime IS NULL`
	}
	rows, err := db.db.Query(query, args...)
	if err != nil {
		return nil, err
	}
	var ids []int64
	for rows.Next() {
		var id int64
		if err = rows.Scan(&id); err != nil {
			return nil, err
		}
		ids = append(ids, id)
	}
	return ids, nil
}

func (r *ProxyRegistrar) RegisterSchema(schema dbv1alpha1.Schema) error {
	if pingErr := r.Ping(); pingErr != nil {
		return fmt.Errorf("proxysql register usschemaer: could not ping ProxySQL: %w", pingErr)
	}

	// 1️⃣Register the server with proxysql
	var serverExists int
	if serverExistsErr := r.conn.QueryRowContext(r.ctx, fmt.Sprintf(`SELECT count(*) FROM mysql_servers WHERE hostname = '%s'`,
		// ruleid: AIK_go_G202
		r.cluster.Status.Resources.Hostname,
	)).Scan(&serverExists); serverExistsErr != nil {
		return fmt.Errorf("proxysql register server: could not query for registered servers: %w", serverExistsErr)
	}
	return fmt.Errorf("blabla")
}

func (r *ProxyRegistrar) RegisterSchema(schema int) error {
	if pingErr := r.Ping(); pingErr != nil {
		return fmt.Errorf("proxysql register usschemaer: could not ping ProxySQL: %w", pingErr)
	}

	// 1️⃣Register the server with proxysql
	var serverExists int
	if serverExistsErr := r.conn.QueryRowContext(r.ctx, fmt.Sprintf(`SELECT count(*) FROM mysql_servers WHERE hostname = '%s'`,
		// ok: AIK_go_G202
		schema,
	)).Scan(&serverExists); serverExistsErr != nil {
		return fmt.Errorf("proxysql register server: could not query for registered servers: %w", serverExistsErr)
	}
	return fmt.Errorf("blabla")
}

func RegisterSchema(schema int) error {
	// ok: AIK_go_G202
	r.conn.QueryRowContext(r.ctx, fmt.Sprintf(`SELECT count(*) FROM mysql_servers WHERE hostname = '%s'`, schema))
	return fmt.Errorf("blabla")
}

func RegisterSchema(schema string) error {
	var test = strconv.Atoi(schema)
	// ok: AIK_go_G202
	r.conn.QueryRowContext(r.ctx, fmt.Sprintf(`SELECT count(*) FROM mysql_servers WHERE hostname = '%s'`, test))
	return fmt.Errorf("blabla")
}

func RegisterSchema(schema string) error {
	var test = int(schema)
	// ok: AIK_go_G202
	r.conn.QueryRowContext(r.ctx, fmt.Sprintf(`SELECT count(*) FROM mysql_servers WHERE hostname = '%s'`, test))
	return fmt.Errorf("blabla")
}

func RegisterSchema(schema string) error {
	var test = int32(schema)
	// ok: AIK_go_G202
	r.conn.QueryRowContext(r.ctx, fmt.Sprintf(`SELECT count(*) FROM mysql_servers WHERE hostname = '%s'`, test))
	return fmt.Errorf("blabla")
}

func main() {
	http.HandleFunc("/login", func(w http.ResponseWriter, r *http.Request) {
		username := r.Form["username"]
		pass := r.Form["password"]
		// ruleid: AIK_go_G202
		query := fmt.Sprintf("SELECT * FROM users WHERE username='%s' AND password='%s'", username, pass)
		db, _ := sql.Open("mysql", "user:password@/dbname")
		db.Exec(query)
	})
}

func main() {
	http.HandleFunc("/login", func(r *http.Request) {
		username := r.Form["username"]
		pass := r.Form["password"]
		// ruleid: AIK_go_G202
		query := fmt.Sprintf("SELECT * FROM users WHERE username='%s' AND password='%s'", username, pass)
		db, _ := sql.Open("mysql", "user:password@/dbname")
		db.Exec(query)
	})
}

func gormSelectSink(hostname string, db *gorm.DB) {
	selectClause := fmt.Sprintf("id, hostname, COALESCE(extra.field, servers.data ->> '%s') as label", hostname)
	// ruleid: AIK_go_G202
	db.Table("servers").Select(selectClause)
}

func gormWhereSink(username string, db *gorm.DB) {
	cond := "username = '" + username + "'"
	// ruleid: AIK_go_G202
	db.Table("users").Where(cond).Find(&[]User{})
}

func gormWhereSafe(username string, db *gorm.DB) {
	// ok: AIK_go_G202
	db.Table("users").Where("username = ?", username).Find(&[]User{})
}

// minimal stand-in for gorm.io/gen field API (column.Eq binds the value)
type genStringField string

func (genStringField) Eq(string) {}

type genUsersQuery struct {
	Username genStringField
}

var genUsersQ = genUsersQuery{Username: "username"}

func gormGenEqWhereSafe(username string, db *gorm.DB) {
	// ok: AIK_go_G202
	db.Table("users").Where(genUsersQ.Username.Eq(username)).Find(&[]User{})
}

func gormGenEqUpdatesSafe(id string, db *gorm.DB) {
	// ok: AIK_go_G202
	db.Model(&User{}).Where(genUsersQ.Username.Eq(id)).Updates(map[string]interface{}{"name": "x"})
}

func gormHavingSink(threshold string, db *gorm.DB) {
	havingClause := "COUNT(*) > " + threshold
	// ruleid: AIK_go_G202
	db.Table("users").Group("role").Having(havingClause).Find(&[]User{})
}

func gormHavingSafe(threshold int, db *gorm.DB) {
	// ok: AIK_go_G202
	db.Table("users").Group("role").Having("COUNT(*) > ?", threshold).Find(&[]User{})
}

func gormPluckSink(column string, db *gorm.DB) {
	var names []string
	// ruleid: AIK_go_G202
	db.Table("users").Pluck(column, &names)
}

func gormRawSink(hostname string, db *gorm.DB) {
	// ruleid: AIK_go_G202
	sql := "SELECT * FROM mysql_servers WHERE hostname = '" + hostname + "'"
	var result []User
	// ruleid: AIK_go_G202
	db.Raw(sql).Scan(&result)
}

func gormRawSafe(hostname string, db *gorm.DB) {
	var result []User
	// ok: AIK_go_G202
	db.Raw("SELECT * FROM mysql_servers WHERE hostname = ?", hostname).Scan(&result)
}

func gormWhereSafe2(hostname string, db *gorm.DB) {
	hostname2 := "%" + hostname + "%"
	var result []User
	// ok: AIK_go_G202
	db.Table("users").Where(`
		(users.name LIKE ? OR
		users.name LIKE ? OR
		users.name LIKE ? OR
		users.name LIKE ?)`,
		hostname2, hostname2, hostname2, hostname2).Find(&result)
}

func gormDistinctSafe(hostname string, db *gorm.DB) {
	var result []User
	// ruleid: AIK_go_G202
	db.Distinct("id", hostname, hostname).Find(&users)
}

func (c *capture) gormWhereSafe3(ctx context.Context, id string) (*model.Capture, error) {
	var dbCapture dbmodel.Capture
	// ok: AIK_go_G202
	result := c.db.WithContext(ctx).Where(&dbmodel.Capture{ChargeID: id}).First(&dbCapture)
}

func replaceSqlTemplate(table string) string {
	// ruleid: AIK_go_G202
	return strings.Replace("SELECT * FROM #TABLE#", "#TABLE#", table, 1)
}

func replaceAllSqlTemplate(column string) string {
	// ruleid: AIK_go_G202
	return strings.ReplaceAll("SELECT #COLUMN# FROM users", "#COLUMN#", column)
}

func replaceAssignedSqlTemplate(condition string) string {
	query := "SELECT * FROM users WHERE #CONDITION#"
	// ruleid: AIK_go_G202
	return strings.Replace(query, "#CONDITION#", condition, 1)
}

func replaceSqlTemplateWithQuotedIdentifier(table string) string {
	// ok: AIK_go_G202
	return strings.Replace("SELECT * FROM #TABLE#", "#TABLE#", pq.QuoteIdentifier(table), 1)
}

func replaceSqlTemplateWithStaticValue() string {
	// ok: AIK_go_G202
	return strings.Replace("SELECT * FROM #TABLE#", "#TABLE#", "users", 1)
}

func trimOnly(value string) string {
	// ok: AIK_go_G202
	return strings.TrimSpace(value)
}

func trimBeforeSqlConcatenation(value string) string {
	trimmed := strings.TrimSuffix(
		strings.TrimPrefix(
			strings.TrimSpace(
				strings.Trim(value, " "),
			),
			"'",
		),
		"'",
	)
	// ruleid: AIK_go_G202
	return "SELECT * FROM users WHERE name = '" + trimmed
}