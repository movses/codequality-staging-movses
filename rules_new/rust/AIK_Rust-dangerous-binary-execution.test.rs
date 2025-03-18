use std::env;
use std::process::Command;

match env::current_exe() {
    // just printing the path
    // ok: AIK_Rust-dangerous-binary-execution
    Ok(exe_path) => println!("Path of this executable is: {}",
                             exe_path.display()),
    Err(e) => println!("failed to get current exe path: {e}"),
};

// we can't just flag any env::current_exe() calls
// ok: AIK_Rust-dangerous-binary-execution
let exe = env::current_exe();

pub fn load_npm_vfs(root_dir_path: PathBuf) -> Result<FileBackedVfs, AnyError> {
  let file_path = std::env::current_exe().unwrap();
  // ruleid: AIK_Rust-dangerous-binary-execution
  let mut file = std::fs::File::open(file_path)?;
  file.seek(SeekFrom::End(-(TRAILER_SIZE as i64)))?;
  let mut trailer = [0; TRAILER_SIZE];
  file.read_exact(&mut trailer)?;
  let trailer = Trailer::parse(&trailer)?.unwrap();
  file.seek(SeekFrom::Start(trailer.npm_vfs_pos))?;
  let mut vfs_data = vec![0; trailer.npm_vfs_len() as usize];
  file.read_exact(&mut vfs_data)?;
  let mut dir: VirtualDirectory = serde_json::from_slice(&vfs_data)
}

impl ShellCommand for NpmPackageBinCommand {
  fn execute(
    &self,
    context: ShellCommandContext,
  ) -> LocalBoxFuture<'static, ExecuteResult> {
    let mut args = vec![
      "run".to_string(),
      "-A".to_string(),
      if self.npm_package.name == self.name {
        format!("npm:{}", self.npm_package)
      } else {
        format!("npm:{}/{}", self.npm_package, self.name)
      },
    ];
    args.extend(context.args);
    let executable_command = deno_task_shell::ExecutableCommand::new(
      "deno".to_string(),
    // ruleid: AIK_Rust-dangerous-binary-execution
      std::env::current_exe().unwrap(),
    );
    executable_command.execute(ShellCommandContext { args, ..context })
  }
}

fn vulnerable_example() {
    let exe_path = env::current_exe().expect("Failed to get current executable path");
    println!("Stored executable path: {:?}", exe_path);

    // ruleid: AIK_Rust-dangerous-binary-execution
    let output = Command::new(exe_path)
        .arg("--some-arg")
        .output()
        .expect("Failed to execute process");

    println!("Output: {:?}", output);
}

#[tokio::test(flavor = "multi_thread", worker_threads = 1)]
fn vulnerable_example_test() {
    let exe_path = env::current_exe().expect("Failed to get current executable path");
    println!("Stored executable path: {:?}", exe_path);

    // ok: AIK_Rust-dangerous-binary-execution
    let output = Command::new(exe_path)
        .arg("--some-arg")
        .output()
        .expect("Failed to execute process");

    println!("Output: {:?}", output);
}

fn vulnerable_example2() {
    let exe_path = env::current_exe().expect("Failed to get current executable path");
    println!("Stored executable path: {:?}", exe_path);


    let output = Command::new("sh")
        .arg("-c")
        .arg("--some-arg")
    // ruleid: AIK_Rust-dangerous-binary-execution
        .arg(exe_path)
        .output()
        .expect("Failed to execute process");

    println!("Output: {:?}", output);
}

fn safe_example() {
    let exe_path = env::current_exe().unwrap();

    let mut expected_path = PathBuf::new();
    expected_path.push("/mysecurepath");

    match exe_path {
    Ok(expected_path) => {
        println!("Path of this executable is: {}", exe_path.display());
        // todook: AIK_Rust-dangerous-binary-execution
        let output = Command::new(exe_path)
            .arg("--some-arg")
            .output()
            .expect("Failed to execute process");

        println!("Output: {:?}", output);
    },
    Err(e) => println!("failed to get current exe path: {e}"),
    }
}