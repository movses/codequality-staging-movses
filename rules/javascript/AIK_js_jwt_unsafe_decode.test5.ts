import { decodeJwt, decodeProtectedHeader, JWTPayload, JWSHeaderParameters } from 'jose'

// Example token (signature intentionally invalid)
const token =
  'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.' +
  'eyJ1c2VySWQiOiIxMjMiLCJyb2xlIjoiYWRtaW4ifQ.' +
  'invalidsignature'

// ruleid: AIK_js_jwt_unsafe_decode
const header: JWSHeaderParameters = decodeProtectedHeader(token)
console.log('Decoded header:', header)

// ruleid: AIK_js_jwt_unsafe_decode
const payload: JWTPayload = decodeJwt(token)
console.log('Decoded payload:', payload)

