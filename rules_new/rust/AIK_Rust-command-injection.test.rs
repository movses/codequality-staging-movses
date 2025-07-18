use std::io;
use std::io::{Error, ErrorKind};
use std::process::Command;
use std::os::windows::process::CommandExt; 
use std::collections::HashMap;
use std::net::SocketAddr;

use ::config::Config;
use deadpool_postgres::{Pool, Client};
use dotenv::dotenv;

use bytes::{Buf, Bytes};
use http_body_util::{BodyExt, Full};
use hyper::server::conn::http1;
use hyper::service::service_fn;
use hyper::{body::Incoming, header, Method, Request, Response, StatusCode};
use tokio::net::{TcpListener, TcpStream};
use tokio_postgres::NoTls;

use url::form_urlencoded;

type GenericError = Box<dyn std::error::Error + Send + Sync>;
type Result<T> = std::result::Result<T, GenericError>;
type BoxBody = http_body_util::combinators::BoxBody<Bytes, hyper::Error>;

pub fn kill(&mut self) -> io::Result<ExitStatus> {
        #[cfg(not(target_os = "windows"))]
        {
            info!("calling graceful shutdown of aeron archive [pid={}]", self.child.id());
// ok: AIK_Rust-command-injection
            Command::new("kill")
                .arg("-INT")
                .arg(self.child.id().to_string())
                .stdout(Stdio::inherit())
                .stderr(Stdio::inherit())
                .status()
                .map(|_| ())?;
            let start = Instant::now();
            while self.running() && start.elapsed().as_secs() < 5 {}
        }
        if self.running() {
            if let Err(e) = self.child.kill() {
                error!("Failed to kill Java process: {}", e);
            }
        }
        Ok(self.child.try_wait()?.unwrap_or_default())
    }


fn main(input_taint: String) {
    println!("Please enter the command input:");

// ok: AIK_Rust-command-injection
    let cmd_test = Command::new("kill");

// ok: AIK_Rust-command-injection
    Command::new("kill");

    let cmd_with_args = Command::new("cmd.exe")
    // ruleid: AIK_Rust-command-injection
                        .args(["/C", "test.bat", &input_taint])
                        .output()
                        .expect("Failed to execute command");
    
    let cmd_with_raw_arg = Command::new("cmd.exe")
        // ruleid: AIK_Rust-command-injection
                        .raw_arg(format!("/C test.bat {}", input_taint).as_str())
        // ruleid: AIK_Rust-command-injection
                        .raw_arg(input_taint)
                        .output()
                        .expect("Failed to execute command");

}

fn vector_cmd_injection(path: String) {
    let mut cmd = Command::new("python3");
    // ok: AIK_Rust-command-injection
    cmd.args(vec![
        "-c".into(), 
        format!("import os; print(os.listdir('{}'))", path)
    ])
}

fn vector_cmd_injection2(path: String) {
    let mut cmd = Command::new("path");
    // ok: AIK_Rust-command-injection
    cmd.args(vec![
        "-c".into(), 
        "import os, sys; print(os.listdir(sys.argv[1]))".into(),
        path
    ]);
}

pub(crate) fn edit_file(editor: String, path: &String) -> anyhow::Result<()> {
    if editor == "code" {
      // ruleid: AIK_Rust-command-injection
        let status = Command::new(editor)
            .arg("--wait")
            .arg(&path)
            .status()
            .expect("Failed to open editor");

        if !status.success() {
            eprintln!("Failed to open editor");
            return Err(anyhow::anyhow!("Failed to open editor"));
        }
    } else {
      // ruleid: AIK_Rust-command-injection
        let status = Command::new(editor)
            .arg(&path)
    }

    Ok(())
}

pub fn container_copy(
    &mut self,
    name: &str,
    copy_args: &[String],
    registry: Option<&str>,
) -> Result<()> {
    let spec = self.container_build(name)?;

    let _logprogress = self
        .log_progress
        .without_newline(&format!("Copying {name} container"));

    let copy_script = self.run_nix(
        "nix",
        &[
            "build",
            "--print-out-paths",
            "--no-link",
            &format!(".#devenv.containers.{name}.copyScript"),
        ],
        &command::Options::default(),
    )?;

    let copy_script = String::from_utf8_lossy(&copy_script.stdout)
        .to_string()
        .trim()
        .to_string();

    let copy_args = [
        spec,
        registry.unwrap_or("false").to_string(),
        copy_args.join(" "),
    ];

    self.logger
        .info(&format!("Running {copy_script} {}", copy_args.join(" ")));

    // ruleid: AIK_Rust-command-injection
    let status = std::process::Command::new(copy_script)
        .args(copy_args);
    
    status
}

fn raw_cmd_injection(args: String) {
    // ruleid: AIK_Rust-command-injection
    let command = Command::new("Cmd.exe").args("/C", &args);
    command
}

#[test]
fn raw_cmd_injection(args: String) {
    // no flag, should be ok
    // ok: AIK_Rust-command-injection
    let command = Command::new("Cmd.exe").args(&args);
    command
}

fn run_script_safe(
    user_name: &str,
) -> Result<std::process::Output, std::io::Error> {
    use std::io::{Error, ErrorKind};
    use std::os::windows::process::CommandExt;
    use std::process::Command;

    if user_name.chars().all(|c| c.is_alphanumeric()) {
      let mut cmd_args = format!(r#""C:\\" "--features=[a,b,c]""#);
      cmd_args.push_str(" --user ");
      cmd_args.push_str(user_name);
      // is inside a char validation
      // ok: AIK_Rust-command-injection
      Command::new("cmd.exe")
          .arg("/c")
          .raw_arg(&format!("\"{cmd_args}\""))
          .raw_arg(user_name)
          .output()
    }

    // Deny by Default best practice

    return Err(Error::new(ErrorKind::InvalidInput, "invalid user name"));
}

fn run_script_unsafe(
    my_script_path: &str,
    user_name: &str,
) -> Result<std::process::Output, std::io::Error> {
    let mut cmd_args = format!(r#""{my_script_path}" "--features=[a,b,c]""#);

    cmd_args.push_str(" --user ");
    cmd_args.push_str(user_name);

    let mut vuln_cmd = Command::new("cmd.exe")
        .arg("/c")
    // ruleid: AIK_Rust-command-injection
        .raw_arg(user_name)
        .output();

    // ok: AIK_Rust-command-injection
    let mut ok_cmd = Command::new("cmd.exe")
        .args(cmd_args)
        .output();
}

pub fn new_job(url: String) {
    thread::spawn(move || {
    let _child = Command::new("cmd.exe")
    .arg("/C")
    .arg("ping")
    // ruleid: AIK_Rust-command-injection
    .arg(&url)
    .arg("-t")
    .spawn()
    .expect("Couldn't run &arg");
    });
}

pub fn git_clone(url: String) {
    if url {
      thread::spawn(move || {
    // ok: AIK_Rust-command-injection
        let _child = Command::new("cmd.exe")
        .arg("/C")
        .arg("ping")
        .arg("https://www.github.com/user/repo.git")
        .arg("-t")
        .spawn()
        .expect("Couldn't run &arg");
        });
  }
}

#[get("/hack")]
async fn hackz(
    req: HttpRequest,
) -> Result<impl Responder, Error> {
    let params = web::Query::<IndexQuery>::from_query(req.query_string()).unwrap();

    // ruleid: AIK_Rust-command-injection
    let cmd = Command::new(&params);

    let command: String = format!("{}", &params); 

    // ruleid: AIK_Rust-command-injection
    let cmd2 = Command::new(&command);

    // ok: AIK_Rust-command-injection
    let cmd3 = Command::new("cd")
        // .arg("-v")
        .args(["-c", arg, &params]);


    let cmd4 = Command::new("sh")
        .arg("-c")
    // ruleid: AIK_Rust-command-injection
        .arg(&params);

    let output = cmd
        .output()
        .expect(format!("Failed to execute `sh -c {params}`").as_str());

    let stdout: String = String::from_utf8(output.stdout).unwrap();
    let stderr: String = String::from_utf8(output.stderr).unwrap();

    format!("stdout: `{}`\n\nstderr: `{}`", &stdout.trim(), stderr.trim())

    let body = reqwest::get(format!("https://{}", params.hello))
        .await
        .unwrap()
        .text()
        .await.unwrap();

    println!("body = {:?}", body);

    Ok(HttpResponse::Ok().body("Hello world!!!"))
}

async fn command_injection1(req: Request<Incoming>) -> Result<Response<BoxBody>> {
    // ruleid: AIK_Rust-command-injection
    let cmd = Command::new(req.uri().query());

    let urlQuery = if let Some(q) = req.uri().query() {
        q
    } else {
        ""
    };

    let params = form_urlencoded::parse(urlQuery.as_bytes())
        .into_owned()
        .collect::<HashMap<String,String>>();

    let name = params.get("name");

    // ruleid: AIK_Rust-command-injection
    let cmd = Command::new(name);

    Ok("ok!")
}

async fn command_injection2(req: Request<Incoming>) -> Result<Response<BoxBody>> {
   let whole_body = req.collect().await?.aggregate();
    let mut data: serde_json::Value = serde_json::from_reader(whole_body.reader())?;

    let command: String = format!("{}", &data["name"]); 
    // ruleid: AIK_Rust-command-injection
    let cmd2 = Command::new(&data["name"]);

    // todoruleid: AIK_Rust-command-injection
    let todocmd2 = Command::new(&command);

    Ok("ok!")
}

async fn command_injection3(req: Request<Incoming>) -> Result<Response<BoxBody>> {
    let whole_body = req.collect().await?.aggregate();
    let mut data: serde_json::Value = serde_json::from_reader(whole_body.reader())?;

    let command = "get_id_" + String::from(data["name"]) + "";
   
    let mut cmd = Command::new("sh");
    cmd.arg("-c")
    // ruleid: AIK_Rust-command-injection
        .arg(&command); 
    
    let mut cmdVector = Command::new("sh");
    // ruleid: AIK_Rust-command-injection
    cmd.args(["-c", &command]);

    Ok("ok!")
}

async fn command_injection4(req: Request<Incoming>) -> Result<Response<BoxBody>> {
    let whole_body = req.collect().await?.aggregate();
    let mut data: serde_json::Value = serde_json::from_reader(whole_body.reader())?;

    let query = String::from("SELECT * FROM testing.users WHERE username = '");
    query.push_str(data["name"]);

    // ruleid: AIK_Rust-command-injection
    let mut cmd = Command::new("sh").arg("-c").arg(&data["arg"]);

    // ok: AIK_Rust-command-injection
    let mut cmd2 = Command::new("mysql").args(["-c", &query]);

  // ok: AIK_Rust-command-injection
    let cmd3 = Command::new("postgress")
        .arg(&query);

// ok: AIK_Rust-command-injection
    let cmd61 = Command::new("ls")
        .arg("-l")
        .arg(&query);

// ok: AIK_Rust-command-injection
    let cmd62 = Command::new("foobash")
        .arg("-c")
        .arg(&query);

    Ok("ok!")
}

async fn ok_api1(req: Request<Incoming>) -> Result<Response<BoxBody>> {
    let whole_body = req.collect().await?.aggregate();
    let mut data: serde_json::Value = serde_json::from_reader(whole_body.reader())?;

// ok: AIK_Rust-command-injection
    let mut cmd7 = Command::new("cat")
        .arg(data);

    let mut cmd8 = Command::new("sh")
        .arg("-c")
        // ruleid: AIK_Rust-command-injection
        .arg(data);

    let mut cmd8 = Command::new("echo")
        // ok: AIK_Rust-command-injection
        .arg(data);

    do_smth(results);
    Ok("ok!")
}

use std::process::Command;

#[macro_use]
extern crate rocket;

#[get("/")]
fn index() -> &'static str {
    "Hello, world!"
}

#[get("/user/<id>")]
fn get_user(id: String) -> String {
    let output = Command::new("cmd")
        .arg("/C")
    // ruleid: AIK_Rust-command-injection
        .arg(&id)
        .output()
        .expect(format!("Failed to execute `cat {id}`").as_str());
    println!("{:?}", output);

    let stdout: String = String::from_utf8(output.stdout).unwrap();
    let stderr: String = String::from_utf8(output.stderr).unwrap();

    format!(
        "stdout: `{}`\n\nstderr: `{}`",
        &stdout.trim(),
        stderr.trim()
    )
}

#[get("/item/<id>")]
fn get_item(id: String) -> String {
    // ruleid: AIK_Rust-command-injection
    let cmd = Command::new(&id);

    let command: String = format!("{}", &id); 
    // ruleid: AIK_Rust-command-injection
    let cmd2 = Command::new(&command);
    
    let cmd3 = Command::new("sh")
    // ruleid: AIK_Rust-command-injection
        .args(["-c", arg, &id]);
    
    let cmd4 = Command::new("sh")
        .arg("-c")
        // ruleid: AIK_Rust-command-injection
        .arg(&id);

    let output = cmd
        .output()
        .expect(format!("Failed to execute `sh -c {id}`").as_str());

    let stdout: String = String::from_utf8(output.stdout).unwrap();
    let stderr: String = String::from_utf8(output.stderr).unwrap();

    format!(
        "stdout: `{}`\n\nstderr: `{}`",
        &stdout.trim(),
        stderr.trim()
    )
}

#[launch]
fn rocket() -> _ {
    rocket::build()
        .mount("/hello", routes![index])
        .mount("/", routes![get_user])
        .mount("/", routes![get_item])
}
