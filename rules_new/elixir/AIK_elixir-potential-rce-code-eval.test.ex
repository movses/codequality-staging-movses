defmodule UserDefdRoutes.CodeInputController do
  use UserDefdRoutes.Web, :controller

  # ensure all dependencies are started manually.
  {:ok, _started} = Application.ensure_all_started(:postgrex)
  # ok: AIK_elixir-potential-rce-code-eval
  {_,config_file} = Code.eval_file("Plsm.configs")
  configs = %Plsm.Configs { database: config_file[:database], project: config_file[:project] }

  def run_cli(argv \\ System.argv()) do
    case Boombox.Utils.CLI.parse_argv(argv) do
      {:args, args} -> run(args)
      # ruleid: AIK_elixir-potential-rce-code-eval
      {:script, script} -> Code.eval_file(script)
    end
  end

  def index(conn, _params) do
    # ok: AIK_elixir-potential-rce-code-eval
    render conn, "index.html"
  end

  def load(conn, params) do
    IO.puts "code: #{params["load"]["code_text"]}"
    # ruleid: AIK_elixir-potential-rce-code-eval
    Code.eval_string("#{params["load"]["code_text"]}")
    # ruleid: AIK_elixir-potential-rce-code-eval
    Code.eval_quoted("#{params["load"]["code_text"]}")
    # ok: AIK_elixir-potential-rce-code-eval
    Code.eval_quoted_with_env("#{params["load"]["config_file"]}")
    render conn, "index.html"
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
