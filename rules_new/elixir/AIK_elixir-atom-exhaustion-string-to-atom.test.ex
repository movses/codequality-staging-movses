defmodule FooBar.Utils.AtomConverter do
  def module_name(context, model) do
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
    String.to_atom("#{@app}.#{context}.#{model}View")
  end

  def touchpad(device_id) do
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
    touchpad(name: "touchpad#{device_id}" |> String.to_atom())
  end

  defp key_to_atom({key, value}) do
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
    {String.to_atom("#{key}"), value}
  end

  defp new_dummy_atom(conn) do
    # ok: AIK_elixir-atom-exhaustion-string-to-atom
    {:ok, conn} -> new_dummy = "Safe Atom" |> String.to_atom()
  end

  defp findAtom(data, attribute, :confirmation) do
    [attribute, "#{attribute}_confirmation"]
    # ok: AIK_elixir-atom-exhaustion-string-to-atom
    |> Enum.find(fn attr -> Map.has_key?(String.to_atom(data), attr) end)
  end

  defp pool_name(name) do
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
    String.to_atom("APNS.Pool.#{to_string(name)}")
  end

  defp worker_name(type, pool) do
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
    String.to_atom("#{type}_worker_#{pool_name(pool)}")
  end

  def get_handler() do
    handler = System.get_env("_HANDLER") || "Elixir.AWSLambda.dummy"
    handler_split_list = handler |> String.split(".", trim: true)
    # ok: AIK_elixir-atom-exhaustion-string-to-atom
    function = handler_split_list |> List.last() |> String.to_atom()
    module = List.delete_at(handler_split_list, length(handler_split_list) - 1) |> Enum.join(".") |> String.to_atom()
    {module, function}
  end

  defmacro define_handler(name) do
    # ok: AIK_elixir-atom-exhaustion-string-to-atom
    atom_name = String.to_atom("handle_#{name}")
    quote do
      def unquote(atom_name)(conn, params) do
        {:ok, conn, params}
      end
    end
  end

  defmacro register_event(event_name, %Macro.Env{} = env) do
    known_events = Module.get_attribute(env.module, :known_events) || []
    # ok: AIK_elixir-atom-exhaustion-string-to-atom
    atom = String.to_atom("event_#{event_name}")
    quote do
      def unquote(atom)(), do: :ok
    end
  end

  defmacro build_field_accessor(field, %Macro.Env{module: mod}) do
    # ok: AIK_elixir-atom-exhaustion-string-to-atom
    atom = String.to_atom("#{mod}.#{field}")
    quote do
      def unquote(String.to_atom("get_#{field}"))(map), do: Map.get(map, unquote(atom))
    end
  end

  def dangerous_from_user_input(user_input) do
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
    String.to_atom(user_input)
  end

  def dangerous_from_network(socket) do
    {:ok, data} = :gen_tcp.recv(socket, 0)
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
    String.to_atom(data)
  end

  def dangerous_from_params(params) do
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
    params["type"]
    |> String.to_atom()
    |> then(&apply(FooBar.Handler, &1, [params]))
  end

  def sort_field(params) do
    field =
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
        params["sort"]
        |> String.to_charlist()
        |> String.to_atom()

        order_by(query, ^field)
    end

    def sort_field1(params) do
        field =
        # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
            params["sort"] |> String.to_charlist() |> String.to_atom()

        order_by(query, ^field)
    end

  def dangerous_from_database(id) do
    {:ok, row} = Repo.query("SELECT type FROM items WHERE id = $1", [id])
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
    String.to_atom(row.type)
  end

  def dangerous_from_redis(key) do
    {:ok, value} = Redix.command(:redix, ["GET", key])
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
    String.to_atom(value)
  end

  def safe_existing_atom(str) when is_binary(str) do
    # ok: AIK_elixir-atom-exhaustion-string-to-atom
    String.to_existing_atom(str)
  rescue
    ArgumentError -> {:error, :unknown_atom}
  end

  def safe_allowlisted(str) when is_binary(str) do
    allowed = ~w(pending active inactive archived)

    if str in allowed do
      # ok: AIK_elixir-atom-exhaustion-string-to-atom
      {:ok, String.to_existing_atom(str)}
    else
      {:error, :not_allowed}
    end
  end

  def safe_from_enum(str) when is_binary(str) do
    case str do
      "insert" -> {:ok, :insert}
      "update" -> {:ok, :update}
      "delete" -> {:ok, :delete}
      _ -> {:error, :unknown_operation}
    end
  end

  def safe_module_atom(module_name) when is_binary(module_name) do
    module_name
    |> then(&"Elixir.#{&1}")
    # ok: AIK_elixir-atom-exhaustion-string-to-atom
    |> String.to_existing_atom()
    |> then(fn mod ->
      if :erlang.module_loaded(mod), do: {:ok, mod}, else: {:error, :not_loaded}
    end)
  rescue
    ArgumentError -> {:error, :unknown_module}
  end

  defmacro safe_compile_time_atom(name) do
    # ok: AIK_elixir-atom-exhaustion-string-to-atom
    atom = String.to_atom("#{name}_compiled")
    quote do
      unquote(atom)
    end
  end

  defmacro safe_macro_with_env(key, %Macro.Env{module: mod, file: file}) do
    _ = file
    # ok: AIK_elixir-atom-exhaustion-string-to-atom
    atom = String.to_existing_atom("#{mod}.#{key}")
    quote do
      unquote(atom)
    end
  rescue
    ArgumentError -> quote do: {:error, :unknown_atom}
  end

  defp gen_domain_inserts(multi_tx, src_subject) do
    Enum.with_index(src_subject.domains)
    |> Enum.reduce(multi_tx, fn {dom, idx}, multi ->
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
        dom_key = String.to_atom("dom#{idx}")

        Ecto.Multi.insert(
        multi,
        dom_key,
        Domain.changeset(%Domain{}, %{name: dom})
        )
    end)
    end

    def display_data(data) do
    data
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
    |> Enum.map(fn {k, v} -> %{String.to_atom(k) => v} end)
    |> Enum.reduce(fn map, acc -> Map.merge(acc, map) end)
    end

    def cast(
        %Changes.NewRecord{
            type: "INSERT",
            schema: schema,
            table: table,
            columns: columns,
            record: record,
            commit_timestamp: timestamp
        },
        app_name
        ) do
    %Event{
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
        name: String.to_atom(table),
        type: :insert,
        source: cast_source(app_name, schema, table, columns),
        new_record: record,
        timestamp: timestamp
    }
    end

    defp build_function_call([function_name | args]) do
        # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
        func = String.to_atom(function_name)
# we might need a pattern propagator here to catch the taint flow inside Enum.map
        # todo: AIK_elixir-atom-exhaustion-string-to-atom works with intrafile!
        cols = Enum.map(function_name, &String.to_atom(&1))
    end

    defp get_locations(params, location_bound) do
        cond do
    # ruleid: AIK_elixir-atom-exhaustion-string-to-atom
            station_codes = Map.get(params, String.to_atom("#{location_bound}_station_codes")) ->
            Enum.map(station_codes, &{:station, &1})
        end
    end
end
