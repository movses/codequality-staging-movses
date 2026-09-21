class BaseController < ActionController::Base
  def test_redirect
    output = params[:output]
    #ruleid: AIK_ruby_BRAKE0014
    system("gs -dPDFA=2 -dBATCH -dNOPAUSE -dNOOUTERSAVE -dUseCIEColor #{color_process} -sDEVICE=pdfwrite -dPDFACompatibilityPolicy=1 -sOutputFile=#{output.path} #{input.path}")
    #ruleid: AIK_ruby_BRAKE0014
    Process.spawn(" -sOutputFile=#{output.path}")
    #ruleid: AIK_ruby_BRAKE0014
    system "sfdisk --print-id #{output} 1 | grep 8e"
    #ruleid: AIK_ruby_BRAKE0014
    `cd #{tempdir}; zip #{output} *.xml *.pdf`
    #ruleid: AIK_ruby_BRAKE0014
    output = `#{params[:output]} 2>&1`.chomp
    #ruleid: AIK_ruby_BRAKE0014
    output = `#{cookies[:output]} 2>&1`
    #ruleid: AIK_ruby_BRAKE0014
    output = `#{cookies.signed[:user_id]} 2>&1`
    #ruleid: AIK_ruby_BRAKE0014
    output = `#{request.env[:output]} 2>&1`
    #ruleid: AIK_ruby_BRAKE0014
    popen(request.env[:output])
    #ruleid: AIK_ruby_BRAKE0014
    open(request.env[:output])
    #ruleid: AIK_ruby_BRAKE0014
    Kernel.open(request.env[:output])
    #ok: AIK_ruby_BRAKE0014
    popen([request.env[:output]])
    #ruleid: AIK_ruby_BRAKE0014
    popen(["bash", "-c", request.env[:output]])
    #ruleid: AIK_ruby_BRAKE0014
    pipeline([request.env[:output]])
    #ruleid: AIK_ruby_BRAKE0014
    pipeline(["bash", "-c", request.env[:output]])
    #ok: AIK_ruby_BRAKE0014
    pipeline(["safe", "bla", request.env[:output]])
    #ruleid: AIK_ruby_BRAKE0014
    exec([request.env[:output]])
    #ruleid: AIK_ruby_BRAKE0014
    system("sh", "-c", params[:output])
    #ok: AIK_ruby_BRAKE0014
    exec("safe", "bla", params[:output])
  end

  def test_calls2 user_input
    # ruleid: AIK_ruby_BRAKE0014
    result = `foo #{user_input} bar`
  end

  def self.test_calls3 user_input
    # ruleid: AIK_ruby_BRAKE0014
    result = `foo #{user_input} bar`
  end

  def opts(data) = Array(data).join(" ") # process options

  def test_calls4(user_input)
    opts = [user_input, "-c"] # local var
    # ruleid: AIK_ruby_BRAKE0014
    system("ls #{opts}")
  end

  def test_calls(user_input)
    # ruleid: AIK_ruby_BRAKE0014
    result = `foo #{user_input} bar`

    # ruleid: AIK_ruby_BRAKE0014
    result2 = %x{foo #{user_input} bar}

    # ruleid: AIK_ruby_BRAKE0014
    cmd = `foo #{user_input} bar #{smth_else}`

    # ok: AIK_ruby_BRAKE0014
    cmd = `foo #{user_input.shellescape} bar #{smth_else}`

    # ok: AIK_ruby_BRAKE0014
    smth = `ls testdir`.split[1]

    # ok: AIK_ruby_BRAKE0014
    ok_cmd = `echo oops && exit 99`

    hardcode = "testdir"
    # ok: AIK_ruby_BRAKE0014
    ok_cmd2 = %{ls #{hardcode} -lah}

    # ok: AIK_ruby_BRAKE0014
    system("identify -format '%wx%h' #{user_input.shellescape}")

    # ok: AIK_ruby_BRAKE0014
    system("identify -format '%wx%h' #{user_input.shelljoin}")
    # ok: AIK_ruby_BRAKE0014
    system("identify -format '%wx%h' #{Shellwords.escape(user_input)}")
    # ok: AIK_ruby_BRAKE0014
    system("identify -format '%wx%h' #{Shellwords.join(user_input)}")
    # ok: AIK_ruby_BRAKE0014
    system("identify -format '%wx%h' #{Shellwords.shellescape(user_input)}")
    # ok: AIK_ruby_BRAKE0014
    system("identify -format '%wx%h' #{Shellwords.shelljoin(user_input)}")

    # ok: AIK_ruby_BRAKE0014
    open("identify -format '%wx%h' #{user_input.shellescape}")

    # ok: AIK_ruby_BRAKE0014
    open("identify -format '%wx%h' #{user_input.shelljoin}")
    # ok: AIK_ruby_BRAKE0014
    open("identify -format '%wx%h' #{Shellwords.escape(user_input)}")
    # ok: AIK_ruby_BRAKE0014
    open("identify -format '%wx%h' #{Shellwords.join(user_input)}")
    # ok: AIK_ruby_BRAKE0014
    open("identify -format '%wx%h' #{Shellwords.shellescape(user_input)}")
    # ok: AIK_ruby_BRAKE0014
    open("identify -format '%wx%h' #{Shellwords.shelljoin(user_input)}")

    shellwords_escape = Shellwords.escape(user_input)
    # ok: AIK_ruby_BRAKE0014
    open("identify -format '%wx%h' #{shellwords_escape}")

    command = [
      user_input,
      "access",
      "tcp",
      "--service-token-id",
      body["service_token_id"],
      "--service-token-secret",
      body["service_token_secret"],
      "--hostname",
      body["tunnel_hostname"],
      "--url",
      "tcp://localhost:#{local_port}",
      "--destination",
      destination(body),
      "--loglevel",
      "debug",
      "--logfile",
      log_file,
    ]

    command2 = [
      "makesafe",
      user_input,
      "access",
      "tcp",
      "--service-token-id",
      body["service_token_id"],
      "--service-token-secret",
      body["service_token_secret"],
      "--hostname",
      body["tunnel_hostname"],
      "--url",
      "tcp://localhost:#{local_port}",
      "--destination",
      destination(body),
      "--loglevel",
      "debug",
      "--logfile",
      log_file,
    ]

    # ruleid: AIK_ruby_BRAKE0014
    @pid = Process.spawn(*command, out: $stdout, err: $stdout)
    # ok: AIK_ruby_BRAKE0014
    @pid = Process.spawn(*command2, out: $stdout, err: $stdout)

  end

  def customer_fp(table, db)
    db_cluster = db.db_cluster
    # ok: AIK_ruby_BRAKE0014
    Open3.capture3(
      {"PGPASSWORD" => db_cluster.master_password},
      "pg_repack", "--elevel=WARNING", "-h", db.host, "-t", table, db.name
    )
  end
  
  def env_hash_single_pair(table, password)
    # ok: AIK_ruby_BRAKE0014
    Open3.capture3({"PGPASSWORD" => password}, "pg_repack", "-t", table)
  end
  
  def env_hash_keyword_key(table, password)
    # ok: AIK_ruby_BRAKE0014
    Open3.capture3({PGPASSWORD: password}, "pg_repack", "-t", table)
  end
  
  def capture2_env_hash(arg)
    # ok: AIK_ruby_BRAKE0014
    Open3.capture2({"FOO" => arg}, "echo", "ok")
  end
  
  def spawn_env_hash(arg)
    # ok: AIK_ruby_BRAKE0014
    Process.spawn({"FOO" => arg}, "echo", "ok")
  end
  
  def system_env_hash(arg)
    # ok: AIK_ruby_BRAKE0014
    system({"FOO" => arg}, "echo", "ok")
  end
  
  def shell_string(user)
    # ruleid: AIK_ruby_BRAKE0014
    Open3.capture3(user)
  end
  
  def shell_interpolated(user)
    # ruleid: AIK_ruby_BRAKE0014
    Open3.capture3("echo #{user}")
  end
  
  def tainted_executable(user)
    # ruleid: AIK_ruby_BRAKE0014
    Open3.capture3(user, "--help")

    env = { 'GNUPGHOME' => user }
    # ok: AIK_ruby_BRAKE0014
    stdout, stderr, status = Open3.capture3(env, *cmd, binmode: true)
    Rails.logger.error { "PGP: #{cmd}: #{stderr}" } if !status.success?
  end
  
  def system_shell_string(user)
    # ruleid: AIK_ruby_BRAKE0014
    system("echo #{user}")
  end
  
  def backticks(user)
    # ruleid: AIK_ruby_BRAKE0014
    `echo #{user}`
  end
  
  def bash_c(user)
    # ruleid: AIK_ruby_BRAKE0014
    system("bash", "-c", user)
  end
  
end