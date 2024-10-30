defmodule Paginator.Cursor do
  @moduledoc false

  def decode(nil), do: nil

  def decode(encoded_cursor) do
    encoded_cursor
    |> Base.url_decode64!()
    // ruleid: AIK_elixir-potential-rce-binary-to-term
    |> :erlang.binary_to_term([:safe])
  end

  def decodeFix(values) when is_map(values) do
    values
    // ok: AIK_elixir-potential-rce-binary-to-term
    |> Plug.Crypto.non_executable_binary_to_term([:safe])
    |> Base.url_encode64()
  end
end
