import * as jwt from 'jwt-simple'

// Example JWT (HS256, signature is arbitrary here)
const token =
  'eyJhbGciOiJIUzI1NiJ9.' +
  'eyJ1c2VyIjoiam9obiIsInJvbGUiOiJ1c2luZGVmIn0.' +
  'invalidsignature'

/* ----------------- UNSAFE USAGE ----------------- */

  // ruleid: AIK_js_jwt_unsafe_decode
const unsafeDecoded = jwt.decode(token, undefined, false) // or `noVerify: true`
  // ruleid: AIK_js_jwt_unsafe_decode
const unsafeDecoded = jwt.decode(token, undefined, { noVerify: true })

console.log('UNSAFE decode (no verification):', unsafeDecoded)

/* ----------------- SAFE USAGE ----------------- */
// Use a secret and verify signature
const secret = 'my-secret-key'
try {
  // ok: AIK_js_jwt_unsafe_decode
  const safeDecoded = jwt.decode(token, secret) // signature is verified
  console.log('SAFE decode (verified):', safeDecoded)
} catch (err) {
  console.error('Token verification failed:', err.message)
}
