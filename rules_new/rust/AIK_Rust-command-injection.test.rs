use std::io;
use std::process::Command;
use std::os::windows::process::CommandExt; 

fn main(input_taint) {
    println!("Please enter the command input:");
   // let mut user_input = String::new();



    let cmd_with_args = Command::new("cmd.exe")
                        .args(["/C", "test.bat", &input_taint])
                        .output()
                        .expect("Failed to execute command");
    
    let cmd_with_raw_arg = Command::new("cmd.exe")
                        .raw_arg(format!("/C test.bat {}", input_taint).as_str())
                        .raw_arg(input_taint)
                        .output()
                        .expect("Failed to execute command");

}

fn vector_cmd_injection(path: String) {

    let mut cmd = Command::new("python3");
    // ruleid:
    cmd.args(vec![
        "-c".into(), 
        format!("import os; print(os.listdir('{}'))", path)
    ])

}

fn vector_cmd_injection2(path: String) {
    let mut cmd = Command::new("python3");
    // ok:
    cmd.args(vec![
        "-c".into(), 
        "import os, sys; print(os.listdir(sys.argv[1]))".into(),
        path
    ]);
}

pub(crate) fn edit_file(editor: String, path: &String) -> anyhow::Result<()> {
    if editor == "code" {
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

    let status = std::process::Command::new(copy_script)
        .args(copy_args);
    
    status
}

fn raw_cmd_injection(args: String) {
    let command = Command::new("Cmd.exe").args(&args);
    command
}

fn run_script(
    my_script_path: &str,
    user_name: &str,
) -> Result<std::process::Output, std::io::Error> {
    use std::io::{Error, ErrorKind};
    use std::os::windows::process::CommandExt;
    use std::process::Command;

    // Create the command line, making sure to quote the script path.
    // This assumes the fixed arguments have been tested to work with the script we're using.
    let mut cmd_args = format!(r#""{my_script_path}" "--features=[a,b,c]""#);

    // Make sure the user name is safe. In particular we need to be
    // cautious of ascii symbols that cmd may interpret specially.
    // Here we only allow alphanumeric characters.
    if !user_name.chars().all(|c| c.is_alphanumeric()) {
        return Err(Error::new(ErrorKind::InvalidInput, "invalid user name"));
    }

    // now we have validated the user name, let's add that too.
    cmd_args.push_str(" --user ");
    cmd_args.push_str(user_name);

    // call cmd.exe and return the output
    Command::new("cmd.exe")
        .arg("/c")
        // surround the entire command in an extra pair of quotes, as required by cmd.exe.
        .raw_arg(&format!("\"{cmd_args}\""))
        .raw_arg(user_name)
        .output()
}

pub fn new_job(url: String) {
    thread::spawn(move || {
    let _child = Command::new("cmd.exe")
    .arg("/C")
    .arg("ping")
    .arg(&url)
    .arg("-t")
    .spawn()
    .expect("Couldn't run &arg");
    });
}