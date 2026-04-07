defmodule like_injections do

  import Ecto.Query

  defp build_query_type(:string, field, dynamic, search_terms) do
    match = "%" <> String.downcase(search_terms) <> "%"
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([q], like(fragment("LOWER(?)", field(q, ^field)), match) or ^dynamic)
  end

  def search(%{q: q}) do
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(t.name, q))
  end

  def search(%{"filter" => %{"name" => name}}) do
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(name, q))
  end

  def handle(%User{name: name} = user) do
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(name, q))
  end

  def handle(%User{name: name} = user) do
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(user.name, q))
  end

  def handle(%User{name: name}) do
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(name, q))
  end

  def run([command | _]) do
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(name, command))
  end

  def run(name \\ "default") do
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(name, command))
  end

  def filter(query, params) do
    params
    |> Map.get("name")
    |> then(fn name ->
    # ruleid: AIK_elixir-potential-sql-like-injection
        where(query, [u], like(u.name, ^name))
    end)
  end

  def run(name) when is_binary(name) do
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(name, command))
  end

  def run(opts) do
    cmd = Keyword.get(opts, :cmd)
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(name, cmd))
    # todo: AIK_elixir-potential-sql-like-injection
    Enum.map(cmd, &String.to_atom(&1))
  end

  Enum.map(params["fields"], fn field ->
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(name, field))
  end)

  Enum.map(data, fn {k, v} ->
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(name, k))
  end)

  def run({cmd, arg}) do
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(name, arg))
  end

  def org_for_domain(domain) do
    if Utils.free_email_domain?(domain) do
      nil
    else
      domain_like = "%,#{domain},%"
    # ruleid: AIK_elixir-potential-sql-like-injection
      Repo.one(from o in Organization, where: o.domain == ^domain or like(o.domains, domain_like))
    end
  end

  def filter_name(name) when is_bitstring(name) do
    value = "%" <> name <> "%"
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(t.name, ^value))
  end

  def filter_name(name) when is_bitstring(name) do
    value =
        name |> String.replace("%", "\\%")
    # ok: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(t.name, ^value))
  end

  def filter_name(name) when is_bitstring(name) do
    value =
        name
        |> String.replace("%", "\\%")
    # ok: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(t.name, ^value))
  end

  def get_goals(query, user_id) do
    from g in query,
    # ok: AIK_elixir-potential-sql-like-injection
    where: like(g.content, "%#Goal") and g.user_id == ^user_id,
    order_by: [desc: g.updated_at],
    preload: [:steps]
  end

  def queryInject(%{"sql" => sql}) do
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(t.name, ^sql))
  end

  def queryInject(%{"sql" => sql}) do
    # ruleid: AIK_elixir-potential-sql-like-injection
    dynamic([t], like(t.name, ^sql))
  end

  defp filter_by(query, :name, %{name: name}) do
    like_cond = "%#{name}%"
    # ruleid: AIK_elixir-potential-sql-like-injection
    where(query, [org], like(org.name, ^like_cond))
  end

  def user(id) do
    group = id
    permissions = from(g in Pls.Repo.Group,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: g.name |> like(^("%." <> group)),
      preload: :permissions)
    |> Pls.Repo.all
    |> Enum.map(&(%{&1 | name: &1.name |> String.split(".") |> Enum.drop(-1) |> Enum.join(".")}))

    permissions = from(g in Pls.Repo.Group,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: g.name |> like(("%." <> group)),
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

  def vuln1(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(r.title, "%#{term}%")
  end

  def vuln2(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(r.title, "%#{term}%")
  end

  def vuln3(term) do
    pattern = "%#{term}%"

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(r.title, pattern)
  end

  def vuln4(term) do
    pattern = "%#{term}%"

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(r.title, pattern)
  end

  def vuln5(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(r.title, "%" <> term <> "%")
  end

  def vuln6(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(r.title, "%" <> term <> "%")
  end

  def vuln7(term) do
    prefix = "%"
    suffix = "%"

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(r.title, prefix <> term <> suffix)
  end

  def vuln8(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(r.title, term <> "%")
  end

  def vuln9(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(r.title, "%" <> term)
  end

  def vuln10(term) do
    pattern = "%" <> term <> "%"

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(r.title, pattern)
  end

  def vuln11(term) do
    pattern = "%" <> term

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(r.title, pattern)
  end

  def vuln12(term) do
    pattern = term <> "%"

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(r.title, pattern)
  end

  def vuln13(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(term, "%abc%")
  end

  def vuln14(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(term, "%abc%")
  end

  def vuln15(term) do
    value = term

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(value, "%abc%")
  end

  def vuln16(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(term, term)
  end

  def vuln17(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(term, term)
  end

  def vuln18(term) do
    pattern = "%#{term}%"

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(term, pattern)
  end

  def vuln19(term) do
    from r in Review,
      where:
    # ruleid: AIK_elixir-potential-sql-like-injection
        like(r.title, "%#{term}%") or
    # ruleid: AIK_elixir-potential-sql-like-injection
        like(r.comment, "%#{term}%")
  end

  def vuln20(term) do
    from r in Review,
      where:
    # ruleid: AIK_elixir-potential-sql-like-injection
        ilike(r.title, "%#{term}%") or
    # ruleid: AIK_elixir-potential-sql-like-injection
        ilike(r.comment, "%#{term}%")
  end

  def vuln21(term) do
    search = "%" <> term <> "%"

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(r.title, search)
  end

  def vuln22(term) do
    search = "%" <> term <> "%"

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(r.title, search)
  end

  def vuln23(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(fragment("LOWER(title || '#{term}')"), "%abc%")
  end

  def vuln24(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(r.title, fragment("'%#{term}%'"))
  end

  def vuln25(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(fragment("title || '#{term}'"), "%abc%")
  end

  def vuln26(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(r.title, fragment("'%#{term}%'"))
  end

  def vuln27(term) do
    pattern = "%" <> term <> "%"

    from r in Review,
      where:
    # ruleid: AIK_elixir-potential-sql-like-injection
        like(r.title, pattern) and
    # ruleid: AIK_elixir-potential-sql-like-injection
        like(r.comment, pattern)
  end

  def vuln28(term) do
    from r in Review,
      where:
    # ruleid: AIK_elixir-potential-sql-like-injection
        like(r.title, "%#{term}%") and
    # ruleid: AIK_elixir-potential-sql-like-injection
        ilike(r.comment, "%#{term}%")
  end

  def vuln29(term) do
    search = "%#{term}%"

    from r in Review,
      where:
    # ruleid: AIK_elixir-potential-sql-like-injection
        like(r.title, search)
  end

  def vuln30(term) do
    search = "%#{term}%"

    from r in Review,
      where:
    # ruleid: AIK_elixir-potential-sql-like-injection
        ilike(r.title, search)
  end

  def vuln112(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(fragment("LOWER('#{term}')"), "%")
  end

  def vuln115(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(fragment("LOWER(title || '#{term}')"), "%")
  end

  def vuln117(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(fragment("metadata->>'#{term}'"), "%test%")
  end

  def vuln110(term) do
    from r in Review,
      where:
        like(
    # ruleid: AIK_elixir-potential-sql-like-injection
          fragment("LOWER(title || '#{term}')"),
          "%a%"
        )
  end

  def vuln116(term) do
    from r in Review,
      where:
        like(
    # ruleid: AIK_elixir-potential-sql-like-injection
          fragment("LOWER(CONCAT(title,'#{term}'))"),
          "%x%"
        )
  end

  def vuln127(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(fragment(term), "%abc%")
  end

  def vuln118(term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(r.title, fragment("'%#{term}%'"))
  end

  def vuln125(term) do
    from r in Review,
      where:
        like(
          fragment("LOWER(title)"),
    # ruleid: AIK_elixir-potential-sql-like-injection
          fragment("LOWER('%#{term}%')")
        )
  end

 def vuln221(field_name, term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(field(r, ^field_name), "%#{term}%")
  end

  def vuln222(field_name, term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(field(r, ^field_name), "%#{term}%")
  end

  def vuln223(field_name, term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(field(r, ^field_name), "%" <> term <> "%")
  end

  def vuln224(field_name, term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(field(r, ^field_name), "%" <> term <> "%")
  end

  def vuln225(field_name, term) do
    pattern = "%#{term}%"

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(field(r, ^field_name), pattern)
  end

  def vuln226(field_name, term) do
    pattern = "%" <> term <> "%"

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(field(r, ^field_name), pattern)
  end

  def vuln227(field_name, term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(field(r, ^field_name), term)
  end

  def vuln228(field_name, term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(field(r, ^field_name), term)
  end

  def vuln229(field1, field2, term) do
    from r in Review,
      where:
    # ruleid: AIK_elixir-potential-sql-like-injection
        like(field(r, ^field1), "%#{term}%") or
    # ruleid: AIK_elixir-potential-sql-like-injection
        like(field(r, ^field2), "%#{term}%")
  end

  def vuln2210(field1, field2, term) do
    pattern = "%" <> term <> "%"

    from r in Review,
      where:
    # ruleid: AIK_elixir-potential-sql-like-injection
        ilike(field(r, ^field1), pattern) or
    # ruleid: AIK_elixir-potential-sql-like-injection
        ilike(field(r, ^field2), pattern)
  end

  def vuln2211(field_name, term) do
    from r in Review,
      where:
    # ruleid: AIK_elixir-potential-sql-like-injection
        like(field(r, ^field_name), "%#{term}%") and
        r.published == true
  end

  def vuln2212(field_name, term) do
    pattern = "%#{term}%"

    from r in Review,
      where:
        r.active == true and
    # ruleid: AIK_elixir-potential-sql-like-injection
        ilike(field(r, ^field_name), pattern)
  end

  def vuln2213(field_name, term) do
    value = field(r, ^field_name)

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(value, "%#{term}%")
  end

  def vuln2214(field_name, term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(field(r, ^field_name), fragment("'%#{term}%'"))
  end

  def vuln2215(field_name, term) do
    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(field(r, ^field_name), fragment("'%#{term}%'"))
  end

  def vuln2216(field_name, term) do
    from r in Review,
      where:
        like(
    # ruleid: AIK_elixir-potential-sql-like-injection
          fragment("?::text", field(r, ^field_name)),
    # ruleid: AIK_elixir-potential-sql-like-injection
          "%#{term}%"
        )
  end

  def vuln2217(field_name, term) do
    f = field(r, ^field_name)
    pattern = "%#{term}%"

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: like(f, pattern)
  end

  def vuln2218(field_name, term) do
    f = field(r, ^field_name)

    from r in Review,
    # ruleid: AIK_elixir-potential-sql-like-injection
      where: ilike(f, "%" <> term <> "%")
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

end
