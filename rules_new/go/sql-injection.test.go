package main

import (
	"context"
	"database/sql"
	"fmt"
	"log"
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

func CheckIfUserExists(user User) error {
	// ruleid: AIK_go_sql_injection
	rows, err := db.Query("SELECT * FROM users WHERE username = " + user.name)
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
	q := fmt.Sprintf("SELECT name FROM users where name = ?")
	// ok: AIK_go_sql_injection
	_, err = db.PrepareContext(context.Background(), q, user.name)
	if err != nil {
		log.Fatal(err)
	}
	return

}

func CheckIfUserExists2(user User) error {
	// ruleid: AIK_go_sql_injection
	rows, err := db.Query("SELECT * FROM users WHERE username = " + pq.QuoteIdentifier(user.name))
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	return nil
}

func GetProducts(ctx context.Context, db *sql.Conn, category string) ([]Product, error) {
	// ruleid: AIK_go_sql_injection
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
	// ruleid: AIK_go_sql_injection
	_, err := db.ExecContext(ctx, "SELECT * FROM users WHERE id='"+id+"'")
	if err != nil {
		return err
	}

	return nil
}

func GetProductsSoldout(ctx context.Context, db *sql.Stmt, category string) error {
	// ruleid: AIK_go_sql_injection
	_ = db.QueryRow("SELECT * FROM product WHERE category='" + category + "' AND status = 'sold_out'")
	return nil
}

func InsertUsers(ctx context.Context, db *sql.Stmt, name string) error {
	// ok: AIK_go_sql_injection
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

	q := fmt.Sprintf("SELECT * FROM foo where name = '%s'", username)
	// ruleid: AIK_go_sql_injection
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
	q := fmt.Sprintf("select * from cars where name = '%s'", name2)
	// ruleid: AIK_go_sql_injection
	rows, err := tx.QueryContext(context.Background(), q)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
	if err := tx.Commit(); err != nil {
		panic(err)
	}
}

func SelectUser(username string) {
	var album string
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	q := fmt.Sprintf("SELECT name FROM users where '%s' = ?", username)
	// ruleid: AIK_go_sql_injection
	stmt, err := db.PrepareContext(context.Background(), q)
	if err != nil {
		log.Fatal(err)
	}
	// ruleid: AIK_go_sql_injection
	stmt.QueryRow(fmt.Sprintf("%s", username), username).Scan(&album)
	if err != nil {
		if err == sql.ErrNoRows {
			log.Fatal(err)
		}
	}
	defer stmt.Close()
}

func SelectUsername(username string) {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	q := "SELECT name FROM users WHERE username = '" + username + "'"
	// ruleid: AIK_go_sql_injection
	_, err = db.Exec(q, "params")
	if err != nil {
		panic(err)
	}
}

const staticQuery = "SELECT * FROM foo WHERE age < 32"

func main() {
	db, err := sql.Open("sqlite3", ":memory:")
	if err != nil {
		panic(err)
	}
	// ok: AIK_go_sql_injection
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

	q := fmt.Sprintf("SELECT * FROM %s where id = 1", pq.QuoteIdentifier(name))
	// ok: AIK_go_sql_injection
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
	q := fmt.Sprintf("SELECT * FROM %s where id = 1", name)
	// ruleid: AIK_go_sql_injection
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
	// ruleid: AIK_go_sql_injection
	rows, err := db.QueryContext(context.Background(), "select * from foo where name = "+name)
	if err != nil {
		panic(err)
	}
	defer rows.Close()
}
