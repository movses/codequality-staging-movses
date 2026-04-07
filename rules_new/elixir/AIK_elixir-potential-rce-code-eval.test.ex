defmodule UserDefdRoutes.CodeInputController do
  use UserDefdRoutes.Web, :controller

  # ensure all dependencies are started manually.
  {:ok, _started} = Application.ensure_all_started(:postgrex)
  # ok: AIK_elixir-potential-rce-code-eval
  {_, config_file} = Code.eval_file("Plsm.configs")
  configs = %Plsm.Configs{database: config_file[:database], project: config_file[:project]}

  def run_cli(argv \\ System.argv()) do
    case Boombox.Utils.CLI.parse_argv(argv) do
      {:args, args} -> run(args)
      # ruleid: AIK_elixir-potential-rce-code-eval
      {:script, script} -> Code.eval_file(script)
    end
  end

  def index(conn, _params) do
    # ok: AIK_elixir-potential-rce-code-eval
    render(conn, "index.html")
  end

  def load(conn, params) do
    IO.puts("code: #{params["load"]["code_text"]}")
    # ruleid: AIK_elixir-potential-rce-code-eval
    Code.eval_string("#{params["load"]["code_text"]}")
    # ok: AIK_elixir-potential-rce-code-eval
    Code.eval_quoted_with_env("#{params["load"]["config_file"]}")
    render(conn, "index.html")
  end
end

defmodule CompileTime.UsingMacro do
  @moduledoc """
  eval_quoted inside __using__ macro.
  Only runs when `use CompileTime.UsingMacro` is compiled — not at runtime.
  FALSE POSITIVE if flagged by the taint rule.
  """

  defmacro __using__(opts) do
    # ok: AIK_elixir-potential-rce-code-eval
    {config, _} = Code.eval_quoted(opts, [], __CALLER__)

    table_name = Keyword.fetch!(config, :table)
    primary_key = Keyword.get(config, :primary_key, :id)

    quote do
      def table_name, do: unquote(table_name)
      def primary_key, do: unquote(primary_key)
    end
  end
end

defmodule Dangerous.RuntimeMacro do
  defmacro make_eval_endpoint(name) do
    quote do
      def unquote(env) do
        # ruleid: AIK_elixir-potential-rce-code-eval
        Code.eval_string(env)
      end
    end
  end

  def run_async(user_code) do
    # ruleid: AIK_elixir-potential-rce-code-eval
    Task.async(fn -> Code.eval_quoted(user_code) end)
  end
end

# Sobelow Unit Tests
defmodule SobelowTest.RCE.CodeModuleTest do
  use ExUnit.Case
  import Sobelow, only: [vuln?: 1]
  alias Sobelow.RCE.CodeModule

  @evil_funcs [:eval_string, :eval_file, :eval_quoted]

  test "Code Execution in Code functions" do
    Enum.each(@evil_funcs, fn evil_func ->
      func = """
      def func(eval_input) do
        Code.#{evil_func}(eval_input)
      end
      """

      {_, ast} = Code.string_to_quoted(func)

      assert CodeModule.parse_def(ast, evil_func) |> vuln?
    end)
  end

  test "Safe Code functions" do
    Enum.each(@evil_funcs, fn evil_func ->
      func = """
      def func() do
        Code.#{evil_func}("IO.inspect(1)")
      end
      """

      {_, ast} = Code.string_to_quoted(func)

      refute CodeModule.parse_def(ast, evil_func) |> vuln?
    end)
  end
end

defmodule Vulnerable.EvalString do
  @moduledoc """
  Demonstrates unsafe use of Code.eval_string with user-controlled input.
  All examples below should be flagged by the opengrep rule.
  """

  def execute_expression(conn) do
    expr = conn.params["expression"]
    # ruleid: AIK_elixir-potential-rce-code-eval
    {result, _binding} = Code.eval_string(expr)
    result
  end

  def run_query_param(conn) do
    # ruleid: AIK_elixir-potential-rce-code-eval
    conn.query_params["code"]
    |> Code.eval_string()
  end

  def eval_with_bindings(conn) do
    code = conn.body_params["code"]
    binding = [x: conn.body_params["x"]]
    # ruleid: AIK_elixir-potential-rce-code-eval
    Code.eval_string(code, binding)
  end

  def eval_uploaded_script(conn) do
    path = conn.params["script_path"]
    content = File.read!(path)
    # ruleid: AIK_elixir-potential-rce-code-eval
    Code.eval_string(content)
  end

  def run_cli(argv \\ System.argv()) do
    case argv do
      # todoruleid: AIK_elixir-potential-rce-code-eval
      ["--eval", code | _] -> Code.eval_string(code)
      _ -> :noop
    end
  end

  def handle_call({:run, code}, _from, state) do
    # ruleid: AIK_elixir-potential-rce-code-eval
    result = Code.eval_string(code)
    {:reply, result, state}
  end

  def eval_remote_script(url) do
    %{body: body} = HTTPoison.get!(url)
    # ruleid: AIK_elixir-potential-rce-code-eval
    Code.eval_string(body)
  end
end

defmodule Vulnerable.EvalFile do
  @moduledoc """
  Demonstrates unsafe use of Code.eval_file with user-controlled paths.
  Path traversal + RCE combined threat.
  """

  def run_script(conn) do
    script = conn.params["script"]
    # ruleid: AIK_elixir-potential-rce-code-eval
    Code.eval_file(script)
  end

  def run_cli(argv \\ System.argv()) do
    case argv do
      # todoruleid: AIK_elixir-potential-rce-code-eval
      ["--script", script | _] -> Code.eval_file(script)
      _ -> :noop
    end
  end

  def run_env_script do
    # should be covered in the tainted rule
    path = System.get_env("STARTUP_SCRIPT")
    # todoruleid: AIK_elixir-potential-rce-code-eval
    Code.eval_file(path)
  end
end

defmodule Vulnerable.EvalQuoted do
  @moduledoc """
  Demonstrates unsafe use of Code.eval_quoted where the AST is constructed
  from user-controlled input at runtime.
  """
  def eval_user_ast(conn) do
    code = conn.params["code"]
    ast = Code.string_to_quoted!(code)
    # ruleid: AIK_elixir-potential-rce-code-eval
    Code.eval_quoted(ast)
  end

  def eval_piped(conn) do
    # ruleid: AIK_elixir-potential-rce-code-eval
    conn.params["code"]
    |> Code.string_to_quoted!()
    |> Code.eval_quoted()
  end

  def eval_interpolated(conn) do
    user_expr = conn.params["expr"]
    ast = Code.string_to_quoted!(user_expr)

    quoted =
      quote do
        result = unquote(ast)
        result
      end

    # ruleid: AIK_elixir-potential-rce-code-eval
    Code.eval_quoted(quoted)
  end

  def run_stored_script(script_id) do
    script = Repo.get!(Script, script_id)
    ast = Code.string_to_quoted!(script.code)
    # ruleid: AIK_elixir-potential-rce-code-eval
    Code.eval_quoted(ast)
  end
end

defmodule CompileTime.MacroDSL do
  @moduledoc """
  Examples of eval_quoted inside defmacro bodies.
  These execute ONLY at compile time — block is a frozen AST from the call site.
  The opengrep rule will flag these; they are FALSE POSITIVES.
  """
  defmacro mappings(do: block) do
    # ok: AIK_elixir-potential-rce-code-eval
    {result, _binding} = Code.eval_quoted(block, [], __CALLER__)
    Macro.escape(result)
  end

  defmacro define_schema(name, do: schema_block) do
    # ok: AIK_elixir-potential-rce-code-eval
    {fields, _} = Code.eval_quoted(schema_block, [], __CALLER__)

    quote do
      def schema_fields(unquote(name)), do: unquote(Macro.escape(fields))
    end
  end

  defmacro generate_routes(do: routes_block) do
    # ok: AIK_elixir-potential-rce-code-eval
    {routes, _} = Code.eval_quoted(routes_block, [], __CALLER__)

    for {method, path, handler} <- routes do
      quote do
        def unquote(method)(unquote(path)), do: unquote(handler).call()
      end
    end
  end
end

defmodule Avoid.Macro.Env do
  defp process_option(params, key, fallback \\ [], %Macro.Env{} = env) do
    Keyword.update(
      params,
      key,
      fallback,
      fn item ->
        item
        # ok: AIK_elixir-potential-rce-code-eval
        |> Code.eval_quoted([], env)
        |> elem(0)
      end
    )
  end
end
