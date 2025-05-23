
#![feature(proc_macro_hygiene, decl_macro)]
#[macro_use] extern crate rocket;

use rocket::response::content::Html;
use rocket::response::NamedFile;
use rocket_contrib::json::Json;
use std::path::PathBuf;
use std::path::Path;
use std::fs;
use std::os::unix::fs;
use tokio::fs::File;
use tokio::io::AsyncReadExt;
use tokio::io::AsyncWriteExt;
use rocket::http::{CookieJar, Cookie};
use rocket::request::{self, Request, FromRequest};
use actix_web::{get, post, web, HttpRequest, HttpResponse, Result};


#[get("/test1")]
async fn open_file(req: HttpRequest) -> Result<HttpResponse> {
    let params = web::Query::<IndexQuery>::from_query(req.query_string()).unwrap();

    // ruleid: AIK_Rust-path-traversal
    let mut file = match File::open(params.filename).await {
        Ok(file) => file,
        Err(_) => return Ok(HttpResponse::NotFound().body("File not found")),
    };

    let mut content = String::new();
    if let Err(_) = file.read_to_string(&mut content).await {
        return Ok(HttpResponse::InternalServerError().body("Failed to read the file"));
    }

    Ok(HttpResponse::Ok().body(content))
}

#[post("/test2")]
async fn create_file(info: web::Path<Info>,) -> Result<HttpResponse> {
    // ruleid: AIK_Rust-path-traversal
    match std::fs::File::create(info.filename) {
        Ok(_) => Ok(HttpResponse::Ok().body("File created successfully")),
        Err(_) => Ok(HttpResponse::InternalServerError().body("Failed to create the file")),
    }
}

#[get("/test3")]
async fn read_file_bytes(params: web::Query<IndexQuery>) -> Result<HttpResponse> {
    // ruleid: AIK_Rust-path-traversal
    match std::fs::read(params.filename).await {
        Ok(content) => Ok(HttpResponse::Ok().body(content)),
        Err(_) => Ok(HttpResponse::NotFound().body("File not found")),
    }
}

#[get("/test4")]
async fn create_symlink(req: HttpRequest) -> Result<HttpResponse> {
    let params = web::Query::<IndexQuery>::from_query(req.query_string()).unwrap();
    let link_path = "symbolic_link.txt";

    // ruleid: AIK_Rust-path-traversal
    match fs::symlink(params.target_path, link_path) {
        Ok(_) => Ok(HttpResponse::Ok().body("Symbolic link created successfully")),
        Err(_) => Ok(HttpResponse::InternalServerError().body("Failed to create symbolic link")),
    }
}

#[get("/test5")]
async fn create_and_write_file(req: HttpRequest) -> Result<HttpResponse> {
    let params = web::Query::<IndexQuery>::from_query(req.query_string()).unwrap();

    let filename = params.filename;
    let content = "Hello, world!";

    // ruleid: AIK_Rust-path-traversal
    let mut file = match File::create(filename).await {
        Ok(file) => file,
        Err(_) => return Ok(HttpResponse::InternalServerError().body("Failed to create the file")),
    };

    if let Err(_) = file.write_all(content.as_bytes()).await {
        return Ok(HttpResponse::InternalServerError().body("Failed to write to the file"));
    }

    Ok(HttpResponse::Ok().body("File created and content written successfully"))
}

#[get("/ok-test1")]
async fn ok_create_and_write_file(req: HttpRequest) -> Result<HttpResponse> {
    let params = web::Query::<IndexQuery>::from_query(req.query_string()).unwrap();

    let filename = "file.txt";
    let content = format!("Hello, world {}!", params.name);

    // ok: AIK_Rust-path-traversal
    let mut file = match File::create(filename).await {
        Ok(file) => file,
        Err(_) => return Ok(HttpResponse::InternalServerError().body("Failed to create the file")),
    };

    if let Err(_) = file.write_all(content.as_bytes()).await {
        return Ok(HttpResponse::InternalServerError().body("Failed to write to the file"));
    }

    Ok(HttpResponse::Ok().body("File created and content written successfully"))
}

#[get("/ok-test2")]
async fn ok_test_2(req: HttpRequest) -> Result<HttpResponse> {
    let params = req.uri().scheme_str().unwrap();

    let content = "Hello, world!";

    // ok: AIK_Rust-path-traversal
    let mut file = match File::create(params).await {
        Ok(file) => file,
        Err(_) => return Ok(HttpResponse::InternalServerError().body("Failed to create the file")),
    };

    if let Err(_) = file.write_all(content.as_bytes()).await {
        return Ok(HttpResponse::InternalServerError().body("Failed to write to the file"));
    }

    Ok(HttpResponse::Ok().body("File created and content written successfully"))
}

#[get("/")]
fn index() -> &'static str {
    "Hello, world!"
}

#[get("/path?<file>")]
fn path(file: String) -> Option<NamedFile> {
    let path = "static/".to_owned() + &file;
    // ruleid: AIK_Rust-path-traversal
    let f1 = NamedFile::open(Path::new(&path)).ok();
    // ruleid: AIK_Rust-path-traversal
    let f2 = rocket::fs::NamedFile::open(&path).await?;
    // ruleid: AIK_Rust-path-traversal
    let f3 = File::open(&path).await?;
    // ruleid: AIK_Rust-path-traversal
    let f4 = std::fs::File::create(&path)?;
    // ruleid: AIK_Rust-path-traversal
    let f5 = std::fs::File::open(&path)?;
    // ruleid: AIK_Rust-path-traversal
    let f6 = std::fs::read_dir(&path);
    // ruleid: AIK_Rust-path-traversal
    let f8 = tokio::fs::read_dir(&path);

    // ruleid: AIK_Rust-path-traversal
    let p2 = Path::new(file)
    // ruleid: AIK_Rust-path-traversal
    let f7 = NamedFile::open(Path::new("static/").join(p2)).ok()
}

#[get("/")]
fn index(cookies: &CookieJar<'_>) -> Template {

    let cookie = cookies.get("cookie-name");
    let value = cookie.unwrap().value();

    let path = "static/".to_owned() + &value;
    // ruleid: AIK_Rust-path-traversal
    let f1 = NamedFile::open(Path::new(&path)).ok();
}

#[get("/message")]
fn message<'a>(jar: &'a CookieJar<'_>) -> Option<&'a str> {

    let cookie = jar.get("cookie-name");
    let value = cookie.unwrap().value();

    let path = "static/".to_owned() + &value;
    // ruleid: AIK_Rust-path-traversal
    let f1 = NamedFile::open(Path::new(&path)).ok();
}

#[get("/message")]
fn message<'r>(jar: &'r CookieJar<'_>) -> Option<&'r str> {

    let cookie = jar.get("cookie-name");
    let value = cookie.unwrap().value();

    let path = "static/".to_owned() + &value;
    // ruleid: AIK_Rust-path-traversal
    let f1 = NamedFile::open(Path::new(&path)).ok();
}

// PathBuf in combination with rocket is immune against path traversal, cfr. https://rocket.rs/guide/master/requests/#multiple-segments
#[get("/path-secure/<file..>")]
fn path2(file: PathBuf) -> Option<NamedFile> {
    // ok: AIK_Rust-path-traversal
    NamedFile::open(Path::new("static/").join(file)).ok()
}

// PathBuf in combination with rocket is immune against path traversal, cfr. https://rocket.rs/guide/master/requests/#multiple-segments
#[get("/path-also-secure?<file>")]
fn path3(file: PathBuf) -> Option<NamedFile> {
    // ok: AIK_Rust-path-traversal
    NamedFile::open(Path::new("static/").join(file)).ok()
}

#[get("/path-also-secure?<file>")]
fn path_insecure(file: String) -> Option<NamedFile> {
    let mut file_name = PathBuf::new();
    // ruleid: AIK_Rust-path-traversal
    file_name.push(file);
    NamedFile::open(Path::new("static/").join(file_name)).ok()
}

#[rocket::async_trait]
impl<'r> FromRequest<'r> for SecFetchMetadata {
    type Error = ();

    async fn from_request(request: &'r Request<'_>) -> request::Outcome<Self, ()> {
        let value = request.headers().get_one("headername");
        // ruleid: AIK_Rust-path-traversal
        let f = NamedFile::open(Path::new("static/").join(value)).ok();

        let c = request.cookies().get("name").unwrap().value();
        // ruleid: AIK_Rust-path-traversal
        let f2 = NamedFile::open(Path::new("static/").join(c)).ok();

    }
}

#[rocket::async_trait]
impl<'r> FromRequest<'r> for MyDataType {
    type Error = ();

    async fn from_request(request: &'p Request<'_>) -> request::Outcome<Self, ()> {
        let value = request.headers().get_one("headername");
        // ruleid: AIK_Rust-path-traversal
        let f = NamedFile::open(Path::new("static/").join(value)).ok();

        let c = request.cookies().get("name").unwrap().value();
        // ruleid: AIK_Rust-path-traversal
        let f2 = NamedFile::open(Path::new("static/").join(c)).ok();

    }
}

pub fn write_json_to_file(mut target_path: PathBuf, filename: &str, data: AllData) -> Result<bool> {
	let _json_serialized: String = serde_json::to_string(&data).unwrap();
    // ruleid: AIK_Rust-path-traversal
	target_path.push(filename);
	debug!(
		"==> export data read to file: {:?}",
		&target_path.as_os_str()
	);
	let mut f = OpenOptions::new()
		.create(true) // Optionally create the file if it doesn't already exist
		.append(false)
		.write(true)
		.truncate(true)
		.open(target_path)?;
	//.expect("Unable to open file");
	f.write_all(_json_serialized.as_bytes())
		.expect("Unable to write data");
	Ok(true)
}

#[actix_web::test]
pub fn write_json_to_file_test(mut target_path: PathBuf, filename: &str, data: AllData) -> Result<bool> {
	let _json_serialized: String = serde_json::to_string(&data).unwrap();
    // ok: AIK_Rust-path-traversal
	target_path.push(filename);
	debug!(
		"==> export data read to file: {:?}",
		&target_path.as_os_str()
	);
	let mut f = OpenOptions::new()
		.create(true) // Optionally create the file if it doesn't already exist
		.append(false)
		.write(true)
		.truncate(true)
		.open(target_path)?;
	//.expect("Unable to open file");
	f.write_all(_json_serialized.as_bytes())
		.expect("Unable to write data");
	Ok(true)
}

fn get_filename_without_extension(path: &PathBuf) -> Option<&str> {
    // ok: AIK_Rust-path-traversal
    path.file_stem()?.to_str()
}

fn open_file(path: &PathBuf) -> Result<(File, Metadata)> {
    // ok: AIK_Rust-path-traversal
    let ret = File::open(path)
}

fn main() {
    rocket::ignite()
        .mount("/",
              routes!
              [
                index,
                xss,
                xss2,
                path,
                path2
              ]
        )
        .launch();
}
