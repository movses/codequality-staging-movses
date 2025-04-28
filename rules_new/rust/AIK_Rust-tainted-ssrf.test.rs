use actix_web::{get, App, HttpResponse, HttpServer, Responder, Error, web, HttpRequest};
use serde::{Deserialize, Serialize};

use reqwest::Client;

#[derive(Deserialize, Serialize)]
struct IndexQuery {
    hello: String
}

#[get("/test1")]
async fn test_1(
    req: HttpRequest,
    client: web::Data<Client>
) -> Result<impl Responder, Error> {
    let params = web::Query::<IndexQuery>::from_query(req.query_string()).unwrap();

    // ruleid: AIK_Rust-tainted-ssrf
    let resp = client.get("http://" + String::from(params.hello))
      .send()
      .await?;

    println!("body = {:?}", resp);

    Ok(HttpResponse::Ok().body("Hello world!!!"))
}

#[post("/test2")]
async fn test_2(
  info: web::Path<Info>,
) -> Result<String> {
  let client = reqwest::Client::new();
  // ruleid: AIK_Rust-tainted-ssrf
  let resp = client.delete(info.hello)
    .send()
    .await?;

  println!("body = {:?}", resp);

  Ok(HttpResponse::Ok().body("Hello world!!!"))
}

#[post("/test3")]
async fn test_3(
  info: web::Path<Info>,
  client: web::Data<Client>,
) -> Result<String> {
  // ruleid: AIK_Rust-tainted-ssrf
  let resp = client.put(format!("https://{}", info.hello))
    .send()
    .await?;

  println!("body = {:?}", resp);

  Ok(HttpResponse::Ok().body("Hello world!!!"))
}

#[post("/test4")]
async fn test_4(
  params: web::Query<IndexQuery>,
  col: web::Data<Collection<User>>,
) -> impl Responder {
  let client = reqwest::Client::new();
  let uri = std::fmt::format("http://{}", params);
  // ruleid: AIK_Rust-tainted-ssrf
  let resp = client.post(uri)
    .send()
    .await?;

  println!("body = {:?}", resp);

  Ok(HttpResponse::Ok().body("Hello world!!!"))
}


#[post("/ok_test1")]
async fn ok_test_1(
  info: web::Path<Info>,
  col: web::Data<Collection<User>>,
) -> Result<String> {
  let client = reqwest::Client::new();
  // todook: AIK_Rust-tainted-ssrf
  let resp = client.delete(format!("http://www.example.com/{}", info.hello))
    .send()
    .await?;

  println!("body = {:?}", resp);

  Ok(HttpResponse::Ok().body("Hello world!!!"))
}

#[post("/ok_test2")]
async fn ok_test_2(
  info: web::Path<Info>,
  col: web::Data<Collection<User>>,
) -> Result<String> {
  let client = reqwest::Client::new();
  // todook: AIK_Rust-tainted-ssrf
  let resp = client.delete(format!("http://www.example.com/{}/123/{}", "name", info.hello))
    .send()
    .await?;

  println!("body = {:?}", resp);

  Ok(HttpResponse::Ok().body("Hello world!!!"))
}

#[post("/ok_test3")]
async fn ok_test3(
  params: web::Query<IndexQuery>,
  col: web::Data<Collection<User>>,
) -> impl Responder {
  let client = reqwest::Client::new();
  let uri = "http://www.foobar.com/yo?q=" + String::from(params.hello);
  // ok: AIK_Rust-tainted-ssrf
  let resp = client.delete(uri)
    .send()
    .await?;

  println!("body = {:?}", resp);

  Ok(HttpResponse::Ok().body("Hello world!!!"))
}

use std::collections::HashMap;
use std::net::SocketAddr;

use bytes::{Buf, Bytes};
use http_body_util::{BodyExt, Full};
use hyper::server::conn::http1;
use hyper::service::service_fn;
use hyper::{body::Incoming, header, Method, Request, Response, StatusCode};
use tokio::net::{TcpListener, TcpStream};


use reqwest::Client;

use url::form_urlencoded;

type GenericError = Box<dyn std::error::Error + Send + Sync>;
type Result<T> = std::result::Result<T, GenericError>;
type BoxBody = http_body_util::combinators::BoxBody<Bytes, hyper::Error>;

async fn api_sqli_check1(pool: Pool, req: Request<Incoming>) -> Result<Response<BoxBody>> {
    let whole_body = req.collect().await?.aggregate();
    let mut data: serde_json::Value = serde_json::from_reader(whole_body.reader())?;

    let client = reqwest::Client::new();
    // ruleid: AIK_Rust-tainted-ssrf
    let resp = client.get("http://" + String::from(data.hello))
      .send()
      .await?;

    println!("body = {:?}", resp);
    Ok("ok!")
}

async fn api_sqli_check2(client: Client, req: Request<Incoming>) -> Result<Response<BoxBody>> {
    let whole_body = req.collect().await?.aggregate();
    let mut data: serde_json::Value = serde_json::from_reader(whole_body.reader())?;

    let client = reqwest::Client::new();
    // ruleid: AIK_Rust-tainted-ssrf
    let resp = client.post(data.hello)
      .send()
      .await?;

    println!("body = {:?}", resp);
    Ok("ok!")
}

async fn api_sqli_check3(req: Request<Incoming>) -> Result<Response<BoxBody>> {
    let client: Client = pool.get().await.unwrap();
    let data = req.uri().query().unwrap();

    let client = reqwest::Client::new();
    // ruleid: AIK_Rust-tainted-ssrf
    let resp = client.put(format!("https://{}", data))
        .send()
        .await?;

    println!("body = {:?}", resp);
    Ok("ok!")
}

async fn api_sqli_check4(client: Client, req: Request<Incoming>) -> Result<Response<BoxBody>> {
    let whole_body = req.collect().await?.aggregate();
    let mut data: serde_json::Value = serde_json::from_reader(whole_body.reader())?;

    let uri = format!("http://{}", data);
    // ruleid: AIK_Rust-tainted-ssrf
    let resp = client.delete(uri).send().await?;
    Ok("ok!")
}

async fn ok_api1(req: Request<Incoming>) -> Result<Response<BoxBody>> {
    let whole_body = req.collect().await?.aggregate();
    let mut data: serde_json::Value = serde_json::from_reader(whole_body.reader())?;
    let client = reqwest::Client::new();
    // todook: AIK_Rust-tainted-ssrf
    let resp = client.get(format!("https://www.example.com/{}", data.hello))
        .send()
        .await?;

    println!("body = {:?}", resp);
    Ok("ok!")
}

async fn ok_api2(client: Client, req: Request<Incoming>) -> Result<Response<BoxBody>> {
    let data = req.uri().scheme_str();

    let client = reqwest::Client::new();
    // ok: AIK_Rust-tainted-ssrf
    let uri = "http://www.foobar.com/yo?q=" + String::from(data.hello);
    let resp = client.post(uri)
        .send()
        .await?;

    println!("body = {:?}", resp);
    Ok("ok!")
}

use rocket::fairing::AdHoc;
use rocket::response::{Debug, status::Created};
use rocket::serde::{Serialize, Deserialize, json::Json};

use reqwest::Client;
use rocket::Request;

type Result<T, E = Debug<diesel::result::Error>> = std::result::Result<T, E>;

#[derive(Database)]
#[database("diesel_mysql")]
struct Db(MysqlPool);

#[derive(Debug, Clone, Deserialize, Serialize, Queryable, Insertable)]
#[serde(crate = "rocket::serde")]
struct Post {
    #[serde(skip_deserializing)]
    id: Option<i64>,
    title: String,
    text: String,
    #[serde(skip_deserializing)]
    published: bool,
}

diesel::table! {
    posts (id) {
        id -> Nullable<BigInt>,
        title -> Text,
        text -> Text,
        published -> Bool,
    }
}

#[post("/test1", data = "<post>")]
async fn test1(client: Client, post: Json<Post>) -> Result<Created<Json<Post>>> {
    // ruleid: AIK_Rust-tainted-ssrf
    let resp = client.get("http://" + String::from(post.title))
      .send()
      .await?;

    println!("body = {:?}", resp);

    Ok(Created::new("/").body(post))
}

#[post("/test2")]
async fn test2(mut db: Connection<Db>, post: Form<Post>) -> Option<Json<Post>> {
    let client = reqwest::Client::new();
    // ruleid: AIK_Rust-tainted-ssrf
    let resp = client.put(post.title)
        .send()
        .await?;

    println!("body = {:?}", resp);
    Json(Post {})
}

#[get("/test3")]
async fn test3(client: Client, id: String) -> Option<Json<Post>> {
    // ruleid: AIK_Rust-tainted-ssrf
    let resp = client.post(format!("https://{}", id))
        .send()
        .await?;

    println!("body = {:?}", resp);

    Json(Post {})
}

#[post("/test4")]
async fn test4(request: &'r Request<'_>, mut db: Connection<Db>) -> Option<Json<Post>> {
    let value = request.uri().query();
    let client = reqwest::Client::new();
    let uri = format!("http://{}", value);
    // ruleid: AIK_Rust-tainted-ssrf
    let resp = client.delete(uri)
        .send()
        .await?;

    println!("body = {:?}", resp);

    Json(Post {})
}

#[get("/ok-test1")]
async fn ok_test1(mut db: Connection<Db>, id: String) -> Option<Json<Post>> {
    let client = reqwest::Client::new();
    // todook: AIK_Rust-tainted-ssrf
    let resp = client.get(format!("https://www.example.com/{}", id))
        .send()
        .await?;

    println!("body = {:?}", resp);
    Json(Post {})
}

#[get("/ok-test2")]
async fn ok_test2(client: Client, request: &'r Request<'_>) -> Option<Json<Post>> {
    let value = request.real_ip().unwrap();
    // ok: AIK_Rust-tainted-ssrf
    let uri = "http://www.foobar.com/yo?q=" + String::from(value);
    let resp = client.put(uri)
        .send()
        .await?;

    println!("body = {:?}", resp);
    Json(Post {})
}

