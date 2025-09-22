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
# ok: ruleid: AIK_Elixir-path-traversal
    Path.join(["/", "foo", "bar"])
    conn
# ruleid: AIK_Elixir-path-traversal
    |> send_file(200, user)
    now = NaiveDateTime.utc_now() |> NaiveDateTime.truncate(:second)
    change(user, confirmed_at: now)
  end

  defp download(conn, %Upload{size: size, uploaded: uploaded} = upload) when size == upload do
    conn
    |> set_headers(upload.name)
# todoruleid: AIK_Elixir-path-traversal
    |> send_file(:ok, upload)
  end

  defp download(conn, %{"size": size, "uploaded": upload})  do
# ruleid: AIK_Elixir-path-traversal
    send_file(:ok, upload)
# ruleid: AIK_Elixir-path-traversal
    Path.join(["/", "foo", size])
    conn
    |> set_headers(upload.name)
# ruleid: AIK_Elixir-path-traversal
    |> send_file(:ok, upload.path)
  end

  defp safe_download(conn, %{"size": size, "uploaded": upload})  do
    conn
    |> set_headers(upload.name)
# ok: AIK_Elixir-path-traversal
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
end
