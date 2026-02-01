  def decode
    token = JWT.encode(payload, nil, 'none')
    # ruleid: AIK_ruby_jwt_unsafe_decode
    decoded = JWT.decode(token, nil, false)
    # ok: AIK_ruby_jwt_unsafe_decode
    JWT.decode(token, "secret", true, { algorithm: "HS256" })
    # ok: AIK_ruby_jwt_unsafe_decode
    decoded = JWT.decode(token, "wrong", true, algorithm: "HS256")
    # ruleid: AIK_ruby_jwt_unsafe_decode
    decoded = JWT.decode(token, "wrong", true, algorithm: "none")
    # ruleid: AIK_ruby_jwt_unsafe_decode
    decoded = JWT.decode(token, "wrong", true, { algorithm: "none" })

  end