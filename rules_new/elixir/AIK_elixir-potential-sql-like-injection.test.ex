defmodule like_injections do

  import Ecto.Query

  defp build_query_type(:string, field, dynamic, search_terms) do
    match = "%" <> String.downcase(search_terms) <> "%"
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([q], like(fragment("LOWER(?)", field(q, ^field)), ^match) or ^dynamic)
  end

  def org_for_domain(domain) do
    if Utils.free_email_domain?(domain) do
      nil
    else
      domain_like = "%,#{domain},%"
    # ruleid: AIK_elixir-potential-sql-like-injection
      Repo.one(from o in Organization, where: o.domain == ^domain or like(o.domains, ^domain_like))
    end
  end

  def filter_name(name) when is_bitstring(name) do
    value = "%" <> name <> "%"
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(t.name, ^value))
  end

  def get_goals(query, user_id) do
    from g in query,
    # ok: AIK_elixir-potential-sql-like-injection
    where: like(g.content, "%#Goal") and g.user_id == ^user_id,
    order_by: [desc: g.updated_at],
    preload: [:steps]
  end

  def user(id) do
    group = id
    permissions = from(g in Pls.Repo.Group,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: g.name |> like(^("%." <> group)),
      preload: :permissions)
    |> Pls.Repo.all
    |> Enum.map(&(%{&1 | name: &1.name |> String.split(".") |> Enum.drop(-1) |> Enum.join(".")}))

    from(u in Pls.Repo.User,
      where: u.uid == ^uid,
      preload: [groups: :permissions])
    |> Pls.Repo.all
    |> Enum.flat_map(&Map.get &1, :groups)
    |> Enum.concat(permissions)
    |> Enum.map(&parse_group &1)
    |> Enum.reduce(%{}, fn({name, permissions}, map) ->
        Map.update map, name, permissions, &Enum.uniq(Enum.concat &1, permissions)
      end)
  end

  defp apply_latest_status_filter(query, latest_status) do
    # ruleid: AIK_elixir-potential-sql-like-injection
    from(u in query, where: ilike(u.latest_status, ^"%#{latest_status}%"))
  end

  defp do_where(binding, {field, search_operation, value, operator_opts})
      when search_operation in [:starts_with, :ends_with, :contains] do
    value =
      value
      |> String.replace("%", "\\%")
      |> String.replace("_", "\\_")

    value =
      case search_operation do
        :starts_with -> "#{value}%"
        :ends_with -> "%#{value}"
        :contains -> "%#{value}%"
      end

    case Keyword.get(operator_opts, :case, :sensitive) do
      :sensitive ->
    # ok: AIK_elixir-potential-sql-like-injection
        Ecto.Query.dynamic([{^binding, x}], like(field(x, ^field), ^value))

      case_sensitivity when case_sensitivity in [:insensitive, :i] ->
    # ok: AIK_elixir-potential-sql-like-injection
        Ecto.Query.dynamic([{^binding, x}], ilike(field(x, ^field), ^value))
    end
  end

  def search_users(search) do
    candidate_user_ids = not_registered_user_ids()

    query =
      from( member in Member,
        right_join: account in Account,
          on: [id: member.user_id],
    # ruleid: AIK_elixir-potential-sql-like-injection
        where: like(member.last_name,  ^"%#{search}%")
    # ruleid: AIK_elixir-potential-sql-like-injection
            or ilike(member.first_name, ^"%#{search}%")
    # ok: AIK_elixir-potential-sql-like-injection
            or like(account.email,     ^"%gmail%"),
        select:
        %{
          id: account.id,
          email: account.email,
          last_name: member.last_name,
          first_name: member.first_name
        }
      )

    Repo.all(query)
    |> Enum.filter(&(Enum.member?(candidate_user_ids, &1.id)))
    |> Enum.map(fn map -> Enum.reduce([:last_name, :first_name], map, fn key, acc -> Map.put(acc, key, (if is_nil(map[key]), do: "", else: map[key])) end) end)
    end
end
