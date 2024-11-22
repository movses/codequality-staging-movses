defmodule vulnerable_ListToAtom do
  def module_name(context, model) do
    # ruleid: AIK_elixir-potential-dos-atom-exhaustion-string-to-atom
    String.to_atom("#{@app}.#{context}.#{model}View")
  end

  def touchpad(device_id) do
    # ruleid: AIK_elixir-potential-dos-atom-exhaustion-string-to-atom
    touchpad(name: "touchpad#{device_id}" |> String.to_atom())
  end

  defp key_to_atom({key, value}) do
    # ruleid: AIK_elixir-potential-dos-atom-exhaustion-string-to-atom
    {String.to_atom("#{key}"), value}
  end

  defp new_dummy_atom(conn) do
    # ok: AIK_elixir-potential-dos-atom-exhaustion-string-to-atom
    {:ok, conn} -> new_dummy = "Safe Atom" |> String.to_atom()
  end

  defp findAtom(data, attribute, :confirmation) do
    [attribute, "#{attribute}_confirmation"]
    # ok: AIK_elixir-potential-dos-atom-exhaustion-string-to-atom
    |> Enum.find(fn attr -> Map.has_key?(String.to_atom(data), attr) end)
  end

  def setupApplication do
    use GenServer

    defp pool_name(name) do
    # ok: AIK_elixir-potential-dos-atom-exhaustion-string-to-atom
      String.to_atom("APNS.Pool.#{to_string(name)}")
    end

    defp worker_name(type, pool) do
    # ok: AIK_elixir-potential-dos-atom-exhaustion-string-to-atom
      String.to_atom("#{type}_worker_#{pool_name(pool)}")
    end

    def get_handler() do
      handler = System.get_env("_HANDLER") || "Elixir.AWSLambda.dummy"
      handler_split_list = handler |> String.split(".", trim: true)
    # ok: AIK_elixir-potential-dos-atom-exhaustion-string-to-atom
      function = handler_split_list  |> List.last() |> String.to_atom()
      module = List.delete_at(handler_split_list, length(handler_split_list)-1) |> Enum.join(".") |> String.to_atom()
      {module, function}
    end
  end

end
