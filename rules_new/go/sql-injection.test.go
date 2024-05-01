package main

import (
	"context"
	"database/sql"
	sql2 "database/sql"
	"log"

	_ "github.com/mattn/go-sqlite3"
)

type Product struct {
	Id       int
	Name     string
	Category string
	Price    string
}

func GetProducts(ctx context.Context, db *sql2.Conn, category string) ([]Products, error) {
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

func GetUsers(ctx context.Context, db *mypackagealias.DB, id string) error {
	// ruleid: AIK_go_sql_injection
	err := db.ExecContext(ctx, "SELECT * FROM users WHERE id='"+id+"'")
	if err != nil {
		return err
	}

	return nil
}

func GetProductsSoldout(ctx context.Context, db *sql.Stmt, category string) (interface{}, error) {
	// ruleid: AIK_go_sql_injection
	rows, err := db.QueryRow("SELECT * FROM product WHERE category='" + category + "' AND status = 'sold_out'")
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

func InsertUsers(ctx context.Context, db *sql.Stmt, name string) error {
	// ok: AIK_go_sql_injection
	rows, err := db.Exec("INSERT INTO user (name) VALUES (?)", name)
	if err != nil {
		return nil, err
	}

	return nil
}

func AddUser(username string) error {
	db, err := sql.Open("sqlite3", "file::memory:?cache=shared")
	if err != nil {
		log.Fatalln("unexpected sql.Open error:", err)
	}

	// we don't catch these ones yet, but we might have to
	a, err := db.Exec(
		"INSERT INTO user (name) VALUES(" + username + ")")
	if err != nil {
		return err
	}

	return nil
}
