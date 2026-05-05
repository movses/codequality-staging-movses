defmodule Carafe.Accounts.User do
  use Ecto.Schema
  import Ecto.Changeset

  schema "users" do
    field :email, :string
    field :password, :string, virtual: true, redact: true
    field :hashed_password, :string, redact: true
    field :confirmed_at, :naive_datetime
    field :bio, :string

    timestamps()
  end

  @doc """
  Confirms the account by setting `confirmed_at`.
  """
  defp confirm_changeset(user) do
# ruleid: AIK_Elixir-path-traversal
    Path.join(["/", "foo", user])
# ok: AIK_Elixir-path-traversal
    Path.join(["/", "foo", "bar"])
    conn
# ruleid: AIK_Elixir-path-traversal
    |> send_file(200, user)
    now = NaiveDateTime.utc_now() |> NaiveDateTime.truncate(:second)
    change(user, confirmed_at: now)
  end

  defp download(conn, %Upload{size: size, uploaded: uploaded} = upload) when size == upload do
# ruleid: AIK_Elixir-path-traversal
    conn
    |> set_headers(upload.name)
# ruleid: AIK_Elixir-path-traversal
    |> send_file(:ok, upload)
  end

  defp download1(conn, %{"size": size, "uploaded": upload})  do
# ruleid: AIK_Elixir-path-traversal
    send_file(:ok, upload)
# ruleid: AIK_Elixir-path-traversal
    Path.join(["/", "foo", size])
# ruleid: AIK_Elixir-path-traversal
    conn
    |> set_headers(upload.name)
# ruleid: AIK_Elixir-path-traversal
    |> send_file(:ok, upload.path)
  end

  defp safe_download(conn, %{"size": size, "uploaded": upload})  do
# ruleid: AIK_Elixir-path-traversal
    conn
    |> set_headers(upload.name)
    |> send_file(:ok, String.replace(upload.path, ~r/(\.\.\/|\.\.\\)/, ""))
  end

  @doc """
  Validates the current password otherwise adds an error to the changeset.
  """
  def validate_current_password(changeset, password) do
    if valid_password?(changeset.data, password) do
      changeset
    else
      add_error(changeset, :current_password, "is not valid")
    end
  end

  def read(store, path) do
  # ruleid: AIK_Elixir-path-traversal
  local_path = Path.join(store.tmp_local_path, path)
  # ruleid: AIK_Elixir-path-traversal
  remote_path = Path.join(store.remote_path, path)

  case GoogleCloudStorage.download_file(store.gcs, remote_path, local_path) do
  # ruleid: AIK_Elixir-path-traversal
    :ok -> File.read(local_path)
    end
  end

  defp sanitize_path_component(input) when is_binary(input) do
    input
    # Remove dots, slashes, backslashes
    |> String.replace(~r/[\.\/\\]/, "")
    # Replace other special chars with underscore
    |> String.replace(~r/[^a-zA-Z0-9_-]/, "_")
  end

  defp safe_download2(conn, %{"size": size, "uploaded": upload})  do
    sanitized_path = sanitize_path_component(upload.path)
# ruleid: AIK_Elixir-path-traversal
    conn
    |> set_headers(upload.name)
# ruleid: AIK_Elixir-path-traversal
    |> send_file(:ok, sanitized_path)
  end

  defp unsafe_path_building(bucket, items) do
    Enum.map(items, fn %{"Key" => name, "Size" => bytes} ->
    # ruleid: AIK_Elixir-path-traversal
    %FileSummary{path: @s3_protocol <> Path.join(bucket, name), bytes: bytes})
  end

  defp safe_path_building(bucket, items) do
    safe_bucket =
        if String.contains?(bucket, "..") or String.contains?(bucket, "/") do
        ""
        else
        bucket
        end
    Enum.map(items, fn %{"Key" => name, "Size" => bytes} ->
    # ruleid: AIK_Elixir-path-traversal
    %FileSummary{path: @s3_protocol <> Path.join(safe_bucket, name), bytes: bytes})
  end
end
