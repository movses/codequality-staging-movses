defmodule UserDefdRoutes.CodeInputController do
  use UserDefdRoutes.Web, :controller

  def index(conn, _params) do
    // ok: AIK_elixir-potential-rce-code-eval
    render conn, "index.html"
  end

  def load(conn, params) do
    IO.puts "code: #{params["load"]["code_text"]}"
    // ruleid: AIK_elixir-potential-rce-code-eval
    Code.eval_string("#{params["load"]["code_text"]}")
    render conn, "index.html"
  end
end
