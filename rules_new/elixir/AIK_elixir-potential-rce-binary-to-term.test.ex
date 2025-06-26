defmodule Paginator.Cursor do
  @moduledoc false

  def decode(nil), do: nil

  def decode(encoded_cursor) do
    encoded_cursor
    |> Base.url_decode64!()
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    |> :erlang.binary_to_term([:safe])
  end

  def decodeFixed(encoded_cursor) do
    encoded_cursor
    |> Base.url_decode64!()
    # ok: AIK_elixir-potential-rce-binary-to-term
    |> Plug.Crypto.non_executable_binary_to_term([:safe])
  end
end

defmodule MoreTestCases do
  defp parse_metadata(encoded_metadata) do
    encoded_metadata
    |> Base.url_decode64!()
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    |> :erlang.binary_to_term()
  end

  defp decompress_hit(hit) do
    hit
    |> Base.decode64!()
    |> :zlib.gunzip()
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    |> :erlang.binary_to_term()
  end
end

###### Reference from Git compare showing both vulnerable code and its mitigation
#https://github.com/duffelhq/paginator/commit/bf45e92602e517c75aea0465efc35cd661d9ebf8#diff-32921cf1556d76573a1958c0ddee5bf2ff7c6e31ba091a716ba7f68d4f5dc473R9 ###
