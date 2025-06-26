defmodule Fragments.Potions do
  alias Fragments.Repo
  alias Fragments.Potion
  alias Fragments.Review

  import Ecto.Query

  def a_get_fruit(min_q) do
    from(
      f in Fruit,
      where:
      # ok: AIK_elixir-potential-sql-injection-fragments
        f.quantity >= ^min_q and
          f.secret == false
    )
    |> Repo.all()
  end


  def b_get_fruit(min_q) do
    from(
      f in Fruit,
      # ruleid: AIK_elixir-potential-sql-injection-fragments
      where: fragment("f0.quantity >= #{min_q} AND f0.secret = FALSE")
    )
    |> Repo.all()
  end

  def c_get_fruit(min_q) do
    from(
      f in Fruit,
        left_join: fruit_basket_query in subquery(fruit_store_query),
        on: fruit_basket_query.id == f.id,
      # ok: AIK_elixir-potential-sql-injection-fragments
        where: is_nil(min_q),
      # ok: AIK_elixir-potential-sql-injection-fragments
        where: fragment("f0.quantity >= ? AND f0.secret = FALSE", min_q)
    )
    |> Repo.all()
  end


  def get_reviews(juice_id) do
    from(r in Review,
      # ruleid: AIK_elixir-potential-sql-injection-fragments
      where: r.juice_id == juice_id)
    |> Repo.all()
    |> Repo.preload(:user)
  end

  def clear_old_sessions do
    from(s in Session,
      # ok: AIK_elixir-potential-sql-injection-fragments
      where: fragment("not ? @> ?::timestamp", s.effective_range, ^Timex.now())
    )
    |> Repo.delete_all()
  end

  def get_reviews(conn, %{"sql" => sql}) do
    from(r in Review,
      # ruleid: AIK_elixir-potential-sql-injection-fragments
      where: sql)
    |> Repo.all()
  end
end
