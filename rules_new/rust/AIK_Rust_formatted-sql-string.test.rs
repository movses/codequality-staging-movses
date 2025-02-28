use actix_web::web;
use diesel::prelude::*;
use std::cell::RefCell;
#[derive(Eq, Ord, PartialEq, PartialOrd)]
struct Info {
    username: String,
}


fn add_repo_statement(repo: &Repo) -> String {
    // ruleid: AIK_Rust_formatted-sql-string
    format!("INSERT INTO repositories (name, scm, path) VALUES ({}, {})", repo.name, repo.path)
}

async fn test_1(
    info: RefCell<web::Path<Info>>,
    conn: &mut PgConnection,
) -> Result<String, diesel::r2d2::Error> {  
    let taint_info = info.borrow();
    let query = format!(
    // ruleid: AIK_Rust_formatted-sql-string
        "SELECT * FROM testing.users WHERE username = '{}';", taint_info.username
    );
    let results = diesel::sql_query(query)
        .execute(conn)
        .map_err(diesel::r2d2::Error::QueryError)?;
    Ok("Welcome!".to_string())
}

fn add_repo_statement_int(repo: i32){
    // ok: AIK_Rust_formatted-sql-string
    let query = "SELECT * FROM testing.users WHERE username = ".to_string() + &repo.to_string()
}

fn add_format_int(repo: i64) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_format_int(repo: i8) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_format_int(repo: i16) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_format_int(repo: i128) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_format_int(repo: isize) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_repo_statement_int(repo: u32){
    // ok: AIK_Rust_formatted-sql-string
    let query = "SELECT * FROM testing.users WHERE username = ".to_string() + &repo.to_string()
}

fn add_format_int(repo: u64) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_format_int(repo: u8) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_format_int(repo: u16) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_format_int(repo: u128) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_format_int(repo: usize) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_repo_statement_int(repo: f32){
    // ok: AIK_Rust_formatted-sql-string
    let query = "SELECT * FROM testing.users WHERE username = ".to_string() + &repo.to_string()
}

fn add_format_int(repo: f64) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_format_int(repo: bool) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_format_int(repo: chrono::Date<chrono::Local>) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_format_int(repo: time::Date) -> String {
    // ok: AIK_Rust_formatted-sql-string
    format!("SELECT * FROM testing.users WHERE username = {}", repo)
}

fn add_source_statement(source: String){
    // ruleid: AIK_Rust_formatted-sql-string
    let query = "SELECT * FROM testing.users WHERE username = ".to_string() + &source.to_string()
}

fn safe_query_x(repo: String){
    // ok: AIK_Rust_formatted-sql-string
   as_query!("SELECT * FROM testing.users WHERE username = ".to_string() + &repo)
}

fn safe_concat(repo: String){
   // ok: AIK_Rust_formatted-sql-string
   concat!("SELECT * FROM testing.users WHERE username = ".to_string() + &repo)
}

fn taint_with_join(source: String, param: String) {
    // ruleid: AIK_Rust_formatted-sql-string
    let parts = ["SELECT * FROM ", &source, " WHERE ", &param];
    let query = parts.join("");
    query
}

fn taint_with_join2(param: String) {
    let sqlCommand = "SELECT * FROM ";
    // ruleid: AIK_Rust_formatted-sql-string
    [sqlCommand, param].join("")
}

fn taint_with_push_str(source: String) {
    let mut hello = String::from("SELECT * FROM testing.users WHERE username = ");
    
    // ruleid: AIK_Rust_formatted-sql-string
    hello.push_str(source);
    println!("SELECT * FROM testing.users WHERE username //", source)

    hello

}