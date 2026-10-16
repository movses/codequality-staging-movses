const jwt = require('jsonwebtoken')
const { verify } = require('jsonwebtoken')
import jwtDefault from 'jsonwebtoken'
import * as jwtNs from 'jsonwebtoken'
import jwtWithSign, { sign } from 'jsonwebtoken'

// ruleid: AIK_js_jwt_none_algorithm
jwt.verify(token, secret, { algorithms: ['HS256', 'none'] })

// ruleid: AIK_js_jwt_none_algorithm
jwt.verify(token, secret, { algorithms: ['none'] }, function (err, decoded) {
  return decoded
})

// ok: AIK_js_jwt_none_algorithm
jwt.verify(token, secret, { algorithms: ['HS256'] })

// ok: AIK_js_jwt_none_algorithm
jwt.verify(token, secret)

// ok: AIK_js_jwt_none_algorithm
jwt.sign(payload, secret, { algorithm: 'none' })

// ruleid: AIK_js_jwt_none_algorithm
verify(token, secret, { algorithms: ['none', 'RS256'] })

// ok: AIK_js_jwt_none_algorithm
verify(token, secret, { algorithms: ['RS256'] })

// ruleid: AIK_js_jwt_none_algorithm
other.verify(token, secret, { algorithms: ['none'] })

// ruleid: AIK_js_jwt_none_algorithm
jwtDefault.verify(token, secret, { algorithms: ['none'], complete: true })

// ruleid: AIK_js_jwt_none_algorithm
jwtNs.verify(token, secret, { algorithms: ['HS256', 'none'] })

// ruleid: AIK_js_jwt_none_algorithm
jwtWithSign.verify(token, secret, { algorithms: ["none"] })

// ok: AIK_js_jwt_none_algorithm
jwt.verify(token, secret, { algorithms: ['HS256', 'RS256'] })

// ok: AIK_js_jwt_none_algorithm
sign(payload, secret, { algorithm: 'none' })

async function check(token, secret) {
  const jwtDyn = await import('jsonwebtoken')
  // ruleid: AIK_js_jwt_none_algorithm
  return jwtDyn.verify(token, secret, { algorithms: ['none'] })
}

// ok: AIK_js_jwt_none_algorithm
const unsigned = jwt.sign({ foo: 'bar' }, 'secret', { algorithm: 'none' })
// ruleid: AIK_js_jwt_none_algorithm
const decoded = jwt.verify(unsigned, undefined, { algorithms: ['none'] })

function fastJwt() {
  const { createSigner, createVerifier } = require('fast-jwt')

  const unsignedToken = createSigner({ algorithm: 'none', noTimestamp: true })({ sub: 'anonymous' })

  // ruleid: AIK_js_jwt_none_algorithm
  const verifier = createVerifier({ algorithms: ['none'], noTimestamp: true })
  verifier(unsignedToken)

  // ruleid: AIK_js_jwt_none_algorithm
  createVerifier({ key: 'a-real-secret', algorithms: ['none'] })

  // ruleid: AIK_js_jwt_none_algorithm
  createVerifier({ key: emptyKey, algorithms: ['none', 'HS256'] })

  // ok: AIK_js_jwt_none_algorithm
  createVerifier({ key: 'secret', algorithms: ['HS256'] })
}

function expressJwt() {
  var { expressjwt: jwt } = require('express-jwt')

  app.get(
    '/protected',
    // ok: AIK_js_jwt_none_algorithm
    jwt({ secret: 'shhhhhhared-secret', algorithms: ['HS256'] }),
    function (req, res) {
      if (!req.auth.admin) return res.sendStatus(401)
      res.sendStatus(200)
    }
  )

  app.get(
    '/protected',
    // ruleid: AIK_js_jwt_none_algorithm
    jwt({ secret: 'shhhhhhared-secret', algorithms: ['HS256', 'none'] }),
    function (req, res) {
      if (!req.auth.admin) return res.sendStatus(401)
      res.sendStatus(200)
    }
  )

  // ruleid: AIK_js_jwt_none_algorithm
  expressjwt({ secret: 'shhhhhhared-secret', algorithms: ['none'] })

  // ruleid: AIK_js_jwt_none_algorithm
  app.use(jwt({
    secret: jwksRsa.expressJwtSecret({
      cache: true,
      rateLimit: true,
      jwksRequestsPerMinute: 5,
      jwksUri: `https://my-authz-server/.well-known/jwks.json`
    }),
    audience: 'urn:my-resource-server',
    issuer: 'https://my-authz-server/',
    algorithms: ['RS256', 'none']
  }))
}

function passportJwt() {
  var JwtStrategy = require('passport-jwt').Strategy,
      ExtractJwt = require('passport-jwt').ExtractJwt

  var opts = {}
  opts.jwtFromRequest = ExtractJwt.fromAuthHeaderAsBearerToken()
  opts.secretOrKey = 'secret'
  opts.issuer = 'accounts.examplesoft.com'
  opts.audience = 'yoursite.net'
  opts.algorithms = ['HS256', 'none']
  passport.use(
    // ruleid: AIK_js_jwt_none_algorithm
    new JwtStrategy(opts, function (jwt_payload, done) {
      return done(null, jwt_payload)
    })
  )

  var jwksOpts = {}
  jwksOpts.jwtFromRequest = ExtractJwt.fromAuthHeaderAsBearerToken()
  jwksOpts.secretOrKeyProvider = jwksRsa.passportJwtSecret({
    cache: true,
    rateLimit: true,
    jwksRequestsPerMinute: 5,
    jwksUri: 'https://YOUR_DOMAIN/.well-known/jwks.json'
  })
  jwksOpts.algorithms = ['RS256', 'none']
  passport.use(
    // ruleid: AIK_js_jwt_none_algorithm
    new JwtStrategy(jwksOpts, function (jwt_payload, done) {
      return done(null, jwt_payload)
    })
  )

  var safeOpts = {}
  safeOpts.jwtFromRequest = ExtractJwt.fromAuthHeaderAsBearerToken()
  safeOpts.secretOrKey = 'secret'
  safeOpts.algorithms = ['HS256']
  passport.use(
    // ok: AIK_js_jwt_none_algorithm
    new JwtStrategy(safeOpts, function (jwt_payload, done) {
      return done(null, jwt_payload)
    })
  )
}

function nestjsJwt() {
  JwtModule.registerAsync({
    useFactory: () => ({
      secret: 'hard!to-guess_secret',
      signOptions: { algorithm: 'HS256' },
      // ruleid: AIK_js_jwt_none_algorithm
      verifyOptions: { algorithms: ['HS256', 'none'] },
    }),
  })

  JwtModule.registerAsync({
    useFactory: () => ({
      secret: 'hard!to-guess_secret',
      signOptions: { algorithm: 'HS256' },
      // ok: AIK_js_jwt_none_algorithm
      verifyOptions: { algorithms: ['HS256'] },
    }),
  })

  // ruleid: AIK_js_jwt_none_algorithm
  this.jwtService.verify(token, { algorithms: ['none'] })

  // ruleid: AIK_js_jwt_none_algorithm
  this.jwtService.verifyAsync(token, { algorithms: ['none'] })
}

function optionsByReference() {
  // ok: AIK_js_jwt_none_algorithm
  const verifyOpts = { algorithms: ['none'] }
  // ruleid: AIK_js_jwt_none_algorithm
  jwt.verify(token, secret, verifyOpts)

  // ok: AIK_js_jwt_none_algorithm
  const safeOpts = { algorithms: ['RS256'] }
  // ok: AIK_js_jwt_none_algorithm
  jwt.verify(token, secret, safeOpts)

  // ok: AIK_js_jwt_none_algorithm
  const signOpts = { algorithm: 'none' }
  // ok: AIK_js_jwt_none_algorithm
  jwt.sign(payload, secret, signOpts)
}

function koaJwt() {
  const koaJwt = require('koa-jwt')

  // ruleid: AIK_js_jwt_none_algorithm
  app.use(koaJwt({ secret: 'shared-secret', algorithms: ['HS256', 'none'] }))

  // ok: AIK_js_jwt_none_algorithm
  app.use(koaJwt({ secret: 'shared-secret', algorithms: ['HS256'] }))
}

function fastifyJwt() {
  // ruleid: AIK_js_jwt_none_algorithm
  fastify.register(require('@fastify/jwt'), { secret: 'supersecret', verify: { algorithms: ['none'] } })

  // ok: AIK_js_jwt_none_algorithm
  fastify.register(require('@fastify/jwt'), { secret: 'supersecret', verify: { algorithms: ['HS256'] } })
}

function hapiAuthJwt2() {
  // ruleid: AIK_js_jwt_none_algorithm
  server.auth.strategy('jwt', 'jwt', { key: 'secret', verifyOptions: { algorithms: ['HS256', 'none'] } })

  // ok: AIK_js_jwt_none_algorithm
  server.auth.strategy('jwt', 'jwt', { key: 'secret', verifyOptions: { algorithms: ['HS256'] } })
}
