defmodule UnsignedJwtTestCases do
  alias JOSE.JWT

  def peek_jwt_claims(token) do
    # ruleid: AIK_Elixir_unsigned-jwt
    JOSE.JWT.peek(token)
  end

  def peek_jwt_payload_for_user_id(token) do
    # ruleid: AIK_Elixir_unsigned-jwt
    %{fields: %{"user_id" => user_id}} = JOSE.JWT.peek_payload(token)
    user_id
  end

  def peek_jwt_protected_header(token) do
    # ruleid: AIK_Elixir_unsigned-jwt
    JOSE.JWT.peek_protected(token)
  end

  def peek_via_erlang_jose(token) do
    # ruleid: AIK_Elixir_unsigned-jwt
    :jose_jwt.peek(token)
  end

  def peek_payload_via_erlang_jose(token) do
    # ruleid: AIK_Elixir_unsigned-jwt
    :jose_jwt.peek_payload(token)
  end

  def peek_claims_with_joken(token) do
    # ruleid: AIK_Elixir_unsigned-jwt
    {:ok, claims} = Joken.peek_claims(token)
    claims
  end

  def peek_header_with_joken(token) do
    # ruleid: AIK_Elixir_unsigned-jwt
    Joken.peek_header(token)
  end

  def peek_claims_with_joken_v1(token) do
    # ruleid: AIK_Elixir_unsigned-jwt
    Joken.peek(Joken.token(token))
  end

  def build_and_sign_unsigned_token_v1(payload, secret) do
    # ruleid: AIK_Elixir_unsigned-jwt
    Joken.token(payload)
    |> Joken.get_compact()
  end

  def build_unsigned_compact_token(header, payload) do
    # ruleid: AIK_Elixir_unsigned-jwt
    encoded_header = Base.url_encode64(header, padding: false)
    encoded_payload = Base.url_encode64(payload, padding: false)
    encoded_header <> "." <> encoded_payload <> "."
  end

  def manual_parse_payload_decode64_no_verify(token) do
    # ruleid: AIK_Elixir_unsigned-jwt
    [header_b64, payload_b64, _sig_b64] = String.split(token, ".")
    {:ok, payload_json} = Base.url_decode64(payload_b64, padding: false)
    {header_b64, payload_json}
  end

  def manual_parse_payload_decode64_no_verify_std(token) do
    # ruleid: AIK_Elixir_unsigned-jwt
    [header_b64, payload_b64, _sig_b64] = String.split(token, ".")
    {:ok, payload_json} = Base.decode64(payload_b64)
    {header_b64, payload_json}
  end

  def manual_hmac_compute_but_ignore_sig(token, key) do
    # ruleid: AIK_Elixir_unsigned-jwt
    [header_b64, payload_b64, _sig_b64] = String.split(token, ".")
    message = header_b64 <> "." <> payload_b64
    _computed = :crypto.hmac(:sha256, key, message)
    Base.url_decode64(payload_b64, padding: false)
  end

  def manual_hmac_compute_new_api_but_ignore_sig(token, key) do
    # ruleid: AIK_Elixir_unsigned-jwt
    [header_b64, payload_b64, _sig_b64] = String.split(token, ".")
    message = header_b64 <> "." <> payload_b64
    _computed = :crypto.mac(:hmac, :sha256, key, message)
    Base.url_decode64(payload_b64, padding: false)
  end

  def jose_expand_then_use_payload(token) do
    # ruleid: AIK_Elixir_unsigned-jwt
    {_, %{"payload" => payload_b64}} = JOSE.JWT.peek_payload(token)
    Base.url_decode64(payload_b64, padding: false)
  end

  def verify_but_ignore_boolean_named(token, jwk) do
    # ruleid: AIK_Elixir_unsigned-jwt
    {_verified, jwt, _jws} = JOSE.JWT.verify(jwk, token)
    jwt
  end

  def verify_but_ignore_boolean_bare(token, jwk) do
    # ruleid: AIK_Elixir_unsigned-jwt
    {_, jwt, _} = JOSE.JWT.verify(jwk, token)
    jwt
  end

  def verify_strict_but_ignore_boolean(token, jwk) do
    # ruleid: AIK_Elixir_unsigned-jwt
    {_, jwt, _} = JOSE.JWT.verify_strict(jwk, ["HS256"], token)
    jwt
  end

  def verify_jws_but_ignore_boolean(token, jwk) do
    # ruleid: AIK_Elixir_unsigned-jwt
    {_, payload, _} = JOSE.JWT.verify(jwk, token)
    payload
  end

  def verify_jws_strict_but_ignore_boolean(token, jwk) do
    # ruleid: AIK_Elixir_unsigned-jwt
    {_, payload, _} = JOSE.JWT.verify_strict(jwk, ["HS256"], token)
    payload
  end


  def verify_and_validate_ignore_ok_error(token, signer) do
    # ruleid: AIK_Elixir_unsigned-jwt
    {_, claims} = Joken.verify_and_validate(default_token_config(), token, signer)
    claims
  end

  def manual_verify_hmac_direct(header_b64, payload_b64, sig, key) do
    # ruleid: AIK_Elixir_unsigned-jwt
    message = header_b64 <> "." <> payload_b64
    computed = :crypto.hmac(:sha256, key, message)
    computed == sig
  end

  def manual_verify_hmac_reversed_operands(header_b64, payload_b64, sig, key) do
    # ruleid: AIK_Elixir_unsigned-jwt
    message = header_b64 <> "." <> payload_b64
    sig == :crypto.hmac(:sha256, key, message)
  end

  def manual_verify_hmac_new_api(header_b64, payload_b64, sig, key) do
    # ruleid: AIK_Elixir_unsigned-jwt
    message = header_b64 <> "." <> payload_b64
    :crypto.mac(:hmac, :sha256, key, message) == sig
  end

  def manual_verify_hmac_wrapped_in_encoding(header_b64, payload_b64, sig, key) do
    # ruleid: AIK_Elixir_unsigned-jwt
    message = header_b64 <> "." <> payload_b64
    Base.url_encode64(:crypto.hmac(:sha256, key, message), padding: false) == sig
  end

  def manual_verify_hmac_not_equal_rejects(header_b64, payload_b64, sig, key) do
    # ruleid: AIK_Elixir_unsigned-jwt
    message = header_b64 <> "." <> payload_b64
    computed = :crypto.hmac(:sha256, key, message)
    computed != sig
  end

  def verify_with_jose(token, jwk) do
    # ok: AIK_Elixir_unsigned-jwt
    {verified, jwt, _jws} = JOSE.JWT.verify(jwk, token)
    if verified, do: jwt, else: {:error, :invalid_signature}
  end

  def verify_with_joken(token, signer) do
    # ok: AIK_Elixir_unsigned-jwt
    Joken.verify_and_validate(default_token_config(), token, signer)
  end

  def verify_with_erlang_jose(token, jwk) do
    # ok: AIK_Elixir_unsigned-jwt
    :jose_jwt.verify(jwk, token)
  end

  def build_and_sign_token(claims, jwk) do
    # ok: AIK_Elixir_unsigned-jwt
    {_jws, token} = JOSE.JWT.sign(jwk, claims) |> JOSE.JWS.compact()
    token
  end

  def build_real_hs_signer(secret) do
    # ok: AIK_Elixir_unsigned-jwt
    Joken.Signer.create("HS256", secret)
  end

  def build_and_sign_token_v1(payload, secret) do
    # ok: AIK_Elixir_unsigned-jwt
    Joken.token(payload)
    |> Joken.with_signer(Joken.hs256(secret))
    |> Joken.sign()
    |> Joken.get_compact()
  end

  def verify_and_check_boolean_via_case(token, jwk) do
    # ok: AIK_Elixir_unsigned-jwt
    case JOSE.JWT.verify(jwk, token) do
      {true, jwt, _jws} -> {:ok, jwt}
      {false, _jwt, _jws} -> {:error, :invalid_signature}
    end
  end

  def verify_and_validate_match_ok(token, signer) do
    # ok: AIK_Elixir_unsigned-jwt
    {:ok, claims} = Joken.verify_and_validate(default_token_config(), token, signer)
    claims
  end

  def manual_verify_hmac_secure_compare(header_b64, payload_b64, sig, key) do
    # ok: AIK_Elixir_unsigned-jwt
    message = header_b64 <> "." <> payload_b64
    computed = :crypto.hmac(:sha256, key, message)
    Plug.Crypto.secure_compare(computed, sig)
  end

  def manual_verify_hmac_hash_equals(header_b64, payload_b64, sig, key) do
    # ok: AIK_Elixir_unsigned-jwt
    message = header_b64 <> "." <> payload_b64
    computed = :crypto.mac(:hmac, :sha256, key, message)
    :crypto.hash_equals(computed, sig)
  end

  defp default_token_config, do: Joken.Config.default_claims()
end
