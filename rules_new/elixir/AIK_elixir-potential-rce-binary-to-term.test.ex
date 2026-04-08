###### Reference from Git compare showing both vulnerable code and its mitigation
# https://github.com/duffelhq/paginator/commit/bf45e92602e517c75aea0465efc35cd661d9ebf8#diff-32921cf1556d76573a1958c0ddee5bf2ff7c6e31ba091a716ba7f68d4f5dc473R9 ###
defmodule Paginator.Cursor do
  @moduledoc false

  def decode(nil), do: nil

  def decode(encoded_cursor) do
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    encoded_cursor
    |> Base.url_decode64!()
    |> :erlang.binary_to_term([:safe])
  end

  def decodeFixed(encoded_cursor) do
    encoded_cursor
    |> Base.url_decode64!()
    # ok: AIK_elixir-potential-rce-binary-to-term
    |> Plug.Crypto.non_executable_binary_to_term([:safe])
  end
end

def deserialize_data(data) when is_list(data) do
  for line <- data do
    # todo: AIK_elixir-potential-rce-binary-to-term opengrep problem
    line
    |> Base.decode64!()
    |> :erlang.binary_to_term()
  end
end

defmodule MoreTestCases do
  defp parse_metadata(encoded_metadata) do
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    encoded_metadata
    |> Base.url_decode64!()
    |> :erlang.binary_to_term()
  end

  defp decompress_hit(hit) do
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    hit
    |> Base.decode64!()
    |> :zlib.gunzip()
    |> :erlang.binary_to_term()
  end
end

defmodule FooBar.Utils.Converter do
  @alphanumerics Enum.concat([?A..?Z, ?a..?z, ?0..?9])

  @replacements :foo_bar
                |> :code.priv_dir()
                |> Path.join("replacements.etf")
                |> File.read!()
                # ok: AIK_elixir-potential-rce-binary-to-term
                |> :erlang.binary_to_term()

  def load_config_from_network(socket) do
    {:ok, payload} = :gen_tcp.recv(socket, 0)
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    :erlang.binary_to_term(payload)
  end

  def decode_user_payload(base64_input) do
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    base64_input
    |> Base.decode64!()
    |> :erlang.binary_to_term()
  end

  def load_cache(cache_path) do
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    cache_path
    |> File.read!()
    |> :erlang.binary_to_term()
  end

  def fetch_from_cache(key) do
    {:ok, value} = Redix.command(:redix, ["GET", key])
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    :erlang.binary_to_term(value)
  end

  def fetch_from_cache do
    [ok, value] = System.argv()
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    :erlang.binary_to_term(value)
  end

  def fetch_from_cache(key) do
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    :erlang.binary_to_term(System.get_env("test"))
  end

  def main do
    path = IO.read(:line) |> String.trim()
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    :erlang.binary_to_term(path)
  end

  def safe_decode(binary) when is_binary(binary) do
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    :erlang.binary_to_term(binary, [:safe])
  rescue
    ArgumentError -> {:error, :unsafe_term}
  end

  def verified_decode(binary, hmac_signature) do
    expected = :crypto.mac(:hmac, :sha256, app_secret(), binary)

    if Plug.Crypto.secure_compare(expected, hmac_signature) do
      # ok: AIK_elixir-potential-rce-binary-to-term
      {:ok, :erlang.binary_to_term(binary, [:safe])}
    else
      {:error, :invalid_signature}
    end
  end

  def load_config_safe(socket) do
    {:ok, payload} = :gen_tcp.recv(socket, 0)
    Jason.decode!(payload)
  end

  def load_internal_state(path) do
    # ruleid: AIK_elixir-potential-rce-binary-to-term
    path
    |> File.read!()
    |> :erlang.binary_to_term([:safe])
  end

  def load_replacements do
    :foo_bar
    |> :code.priv_dir()
    |> Path.join("replacements.etf")
    |> File.read!()
    # ok: AIK_elixir-potential-rce-binary-to-term
    |> :erlang.binary_to_term([:safe])
  end

  defp transliterate([codepoint | rest], acc, ignored_codepoints)
       when codepoint in @alphanumerics do
    transliterate(rest, [<<codepoint>> | acc], ignored_codepoints)
  end

  defp transliterate([codepoint | rest], acc, ignored_codepoints) do
    if codepoint in ignored_codepoints do
      transliterate(rest, [<<codepoint::utf8>> | acc], ignored_codepoints)
    else
      case Map.get(@replacements, codepoint) do
        nil -> transliterate(rest, acc, ignored_codepoints)
        replacement -> transliterate(rest, [replacement | acc], ignored_codepoints)
      end
    end
  end

  defp transliterate([], acc, _ignored_codepoints),
    do: acc |> Enum.reverse() |> IO.iodata_to_binary()

  defp app_secret do
    Application.fetch_env!(:foo_bar, :secret_key_base)
  end
end
