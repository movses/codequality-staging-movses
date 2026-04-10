import { useEffect, useRef, useState } from 'react'

function TurnstileWidget({ sitekey, onVerify, onExpire, onError, theme = 'auto' }) {
  const containerRef = useRef(null)
  const widgetIdRef = useRef(null)

  useEffect(() => {
    const renderWidget = () => {
      if (!containerRef.current) return
// ok: AIK_js_tainted_express_render
      widgetIdRef.current = window.turnstile.render(containerRef.current, {
        sitekey,
        theme,
        callback: onVerify,
        'expired-callback': () => {
          onExpire?.()
          if (containerRef.current) {
            window.turnstile.reset(containerRef.current)
          }
        },
        'error-callback': (errorCode) => {
          onError?.(errorCode)
        },
      })
    }

    if (window.turnstile) {
      renderWidget()
    } else {
      window.onloadTurnstileCallback = renderWidget

      const script = document.createElement('script')
      script.src =
        'https://challenges.cloudflare.com/turnstile/v0/api.js?onload=onloadTurnstileCallback&render=explicit'
      script.async = true
      script.defer = true
      document.head.appendChild(script)
    }

    return () => {
      if (widgetIdRef.current) {
        window.turnstile.remove(widgetIdRef.current)
        widgetIdRef.current = null
      }
    }
  }, [sitekey, theme, onVerify, onExpire, onError])

  return <div ref={containerRef} />
}

export function LoginForm() {
  const [token, setToken] = useState(null)
  const [error, setError] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()

    if (!token) {
      setError('Please wait for the CAPTCHA to complete.')
      return
    }

    const form = e.currentTarget
    const payload = {
      email: form.elements.namedItem('email').value,
      password: form.elements.namedItem('password').value,
      turnstileToken: token,
    }

    const res = await fetch('/api/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    })

    if (!res.ok) {
      setError('Login failed. Please try again.')
      setToken(null)
    }
  }

  return (
    <form onSubmit={handleSubmit}>
      <input name="email" type="email" placeholder="Email" required />
      <input name="password" type="password" placeholder="Password" required />

      <TurnstileWidget
        sitekey="0x4AAAAAAA_your_sitekey_here"
        theme="light"
        onVerify={(t) => {
          setToken(t)
          setError(null)
        }}
        onExpire={() => setToken(null)}
        onError={(code) => setError(`CAPTCHA error: ${code}`)}
      />

      {error && <p style={{ color: 'red' }}>{error}</p>}

      <button type="submit" disabled={!token}>
        Login
      </button>
    </form>
  )
}

function badFunction(
  { params, query, body }: Request,
  $INPUT: string
): string {
  // example logic
  const id = params?.id ?? "unknown";
  const search = query?.q ?? "none";

// ruleid: AIK_js_tainted_express_render
      res.render('dataErasureResult', { ...params })

  return `id=${id}, search=${search}, input=${$INPUT}, body=${JSON.stringify(body)}`;
}

export default router


export class InternalDocumentPdfController {
  @Post('/render_pdf')
  @Middleware(checkInternalToken)
  async renderPdf({ req, res }: RequestArgs) {

    const data = req.body;


    res.locals.filename = 'generated_document';

    // ruleid:  AIK_js_tainted_express_render
    return res.render('document_template', data);
  }