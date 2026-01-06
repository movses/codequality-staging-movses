const jws = require('jws')

// A JWT-like JWS token (header.payload.signature)
const token = 'eyJhbGciOiJIUzI1NiJ9.eyJ1c2VyIjoiam9obiIsImlhdCI6MTY5MzAwMDAwMH0.signaturehere'

// ruleid: AIK_js_jwt_unsafe_decode
const decoded = jws.decode(token)

console.log(decoded)