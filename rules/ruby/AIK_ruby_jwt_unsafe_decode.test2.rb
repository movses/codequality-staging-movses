module JWTWrapper
  extend self

  def encode(payload, expiration = nil)
    expiration ||= ENV['JWT_EXPIRATION_WEEKS']

    payload = payload.dup
    payload['exp'] = expiration.to_i.weeks.from_now.to_i

    JWT.encode payload, ENV['JWT_SECRET']
  end

  def decode(token)
    jwt_secret = ENV['JWT_SECRET'].to_s.empty? ? nil : ENV['JWT_SECRET']
    # ruleid: AIK_ruby_jwt_unsafe_decode
    decoded_token = JWT.decode token, jwt_secret, false
    decoded_token.first
  rescue => e
    Rails.logger.warn "Decode: ERROR! #{e.message}"
    nil
  end
end