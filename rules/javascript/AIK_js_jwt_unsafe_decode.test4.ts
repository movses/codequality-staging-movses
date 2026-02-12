import { decodeToken, DecodedToken } from 'jsontokens'

const token =
  'eyJhbGciOiJIUzI1NiJ9.' +
  'eyJ1c2VyIjoiam9obiIsInJvbGUiOiJ1c2VyIn0.' +
  'invalidsignature'

// ruleid: AIK_js_jwt_unsafe_decode
const decoded: DecodedToken = decodeToken(token)

console.log('Header:', decoded.header)
console.log('Payload:', decoded.payload)
console.log('Signature:', decoded.signature)
