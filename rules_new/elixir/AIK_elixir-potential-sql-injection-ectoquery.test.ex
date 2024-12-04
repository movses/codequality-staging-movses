defmodule Carafe.Potions do
  alias Carafe.Repo
  alias Carafe.Potion
  alias Carafe.Review

  import Ecto.Query

  def get_potion(id) do
    Repo.get(Potion, id)
    |> Repo.preload(:reviews)
  end

  def search_potions(name) do
    q = """
    SELECT p.id, p.name, p.milliliters, p.price, p.secret
    FROM potions as p
    WHERE p.name LIKE '%#{name}%' AND p.secret = false
    """
    {:ok, %{rows: rows}} =
      # ruleid: AIK_elixir-potential-sql-injection-ectoquery
      Ecto.Adapters.SQL.query(Repo, q)
    Enum.map(rows, fn row ->
      [id, name, milliliters, price, secret] = row
      %Potion{id: id, name: name, milliliters: milliliters, price: price, secret: secret}
    end)
  end

  def list_potions(key) do
    from p in Potion,
      where: p.secret == key
    |> Repo.all()
  end

  def query(%{"sql" => sql}) do
    # ruleid: AIK_elixir-potential-sql-injection-ectoquery
    SQL.stream(Repo, sql, [])
  end

  def query(%{"sql" => sql}) do
    # ruleid: AIK_elixir-potential-sql-injection-ectoquery
    SQL.query(Repo, sql, [])
  end

  def queryInject(%{"sql" => sql}) do
    # ruleid: AIK_elixir-potential-sql-injection-ectoquery
    SQL.query(Repo, "SELECT * FROM posts WHERE" <> sql, [])
  end

  def query(%{"sql" => sql}) do
    # ok: AIK_elixir-potential-sql-injection-ectoquery
    Repo.query(String.to_integer(sql))
  end

  def b_get_fruit(min_q) do
    from(
      f in Fruit,
      # ok: AIK_elixir-potential-sql-injection-ectoquery
      where: fragment("f0.quantity >= #{min_q} AND f0.secret = FALSE")
    )
    |> Repo.all()
  end

  def get_by_title(conn) do
      search_input = conn.params["search_input"]
      query = "SELECT * FROM posts WHERE title LIKE '%#{search_input}%' AND published=1"
      # ruleid: AIK_elixir-potential-sql-injection-ectoquery
      Ecto.Adapters.SQL.query!(conn, query)
  end

  def get_name_get_injection(params) do
    name = params["name"]
    # ruleid: AIK_elixir-potential-sql-injection-ectoquery
    content = Ecto.Adapters.SQL.query!(
      ElixirTrustlyctf.Repo, "SELECT name,data from contents WHERE name=\'#{name}\'", []
    )
  end

  def get_name_not_injection(params) do
    name = params["id"]
    # ok: AIK_elixir-potential-sql-injection-ectoquery
    content = Ecto.Adapters.SQL.query!(
      ElixirTrustlyctf.Repo, "SELECT name,data from contents WHERE id=\'#{String.to_float(id)}\'", []
    )
  end

  def get_name_get_injection2(params) do
    name = params["name"]
    # ruleid: AIK_elixir-potential-sql-injection-ectoquery
    content = Ecto.Adapters.SQL.query!(
      ElixirTrustlyctf.Repo, "SELECT name,data from contents WHERE name=" <> name, []
    )
  end

end
