import * as JWT from 'react-native-pure-jwt'

const token =
  'eyJhbGciOiJIUzI1NiJ9.' +
  'eyJ1c2VyIjoiam9obiIsImlhdCI6MTY5MzAwMDAwMH0.' +
  'invalidsignature'

// ruleid: AIK_js_jwt_unsafe_decode
JWT.decode(token)
  .then(decoded => {
    console.log('Header:', decoded.header)
    console.log('Payload:', decoded.payload)
    console.log('Signature:', decoded.signature)
  })
  .catch(err => console.error(err))
