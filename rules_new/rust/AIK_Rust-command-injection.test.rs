use std::io;
use std::process::Command;
use std::os::windows::process::CommandExt; 

fn main(input_taint: String) {
    println!("Please enter the command input:");

    // ruleid: AIK_Rust-command-injection
    let cmd_with_args = Command::new("cmd.exe")
                        .args(["/C", "test.bat", &input_taint])
                        .output()
                        .expect("Failed to execute command");
    
    // ruleid: AIK_Rust-command-injection
    let cmd_with_raw_arg = Command::new("cmd.exe")
                        .raw_arg(format!("/C test.bat {}", input_taint).as_str())
                        .raw_arg(input_taint)
                        .output()
                        .expect("Failed to execute command");

}

fn vector_cmd_injection(path: String) {

    let mut cmd = Command::new("python3");
    // should be tuned after opengrep issue fixed
    // ok: AIK_Rust-command-injection
    cmd.args(vec![
        "-c".into(), 
        format!("import os; print(os.listdir('{}'))", path)
    ])

}

fn vector_cmd_injection2(path: String) {
    let mut cmd = Command::new("python3");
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
    let command = Command::new("Cmd.exe").args(&args);
    command
}

#[test]
fn raw_cmd_injection(args: String) {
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
    use std::io::{Error, ErrorKind};
    use std::os::windows::process::CommandExt;
    use std::process::Command;

    let mut cmd_args = format!(r#""{my_script_path}" "--features=[a,b,c]""#);

    cmd_args.push_str(" --user ");
    cmd_args.push_str(user_name);

    // ruleid: AIK_Rust-command-injection
    Command::new("cmd.exe")
        .arg("/c")
        .raw_arg(&format!("\"{cmd_args}\""))
        .output()
}

pub fn new_job(url: String) {
    thread::spawn(move || {
    // ruleid: AIK_Rust-command-injection
    let _child = Command::new("cmd.exe")
    .arg("/C")
    .arg("ping")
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