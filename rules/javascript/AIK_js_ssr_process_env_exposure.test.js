import adapter from '@sveltejs/adapter-auto';

/** @type {import('@sveltejs/kit').Config} */
const vulnerableConfig = {
  kit: {
    adapter: adapter(),
    vite: {
      define: {
        // ruleid: AIK_js_ssr_process_env_exposure
        'process.env': process.env,
      },
    },
  },
};

/** @type {import('@sveltejs/kit').Config} */
const vulnerableConfigViaNestedExpr = {
  kit: {
    adapter: adapter(),
    vite: {
      define: {
        // ruleid: AIK_js_ssr_process_env_exposure
        ENV_COPY: { ...process.env },
      },
    },
  },
};

/** @type {import('@sveltejs/kit').Config} */
const safeConfig = {
  kit: {
    adapter: adapter(),
    vite: {
      define: {
        // ok: AIK_js_ssr_process_env_exposure
        __APP_VERSION__: JSON.stringify('1.2.3'),
      },
    },
  },
};

/** @type {import('@sveltejs/kit').Config} */
const safePublicSubset = {
  kit: {
    adapter: adapter(),
    vite: {
      define: {
        // ok: AIK_js_ssr_process_env_exposure
        __PUBLIC_URL__: JSON.stringify(process.env.PUBLIC_URL),
      },
    },
  },
};

/** @type {import('@sveltejs/kit').Config} */
const safePublicSubset2 = {
  kit: {
    adapter: adapter(),
    vite: {
      define: {
        // ok: AIK_js_ssr_process_env_exposure
        __PUBLIC_URL__: process.env.PUBLIC_URL,
      },
    },
  },
};

export default [vulnerableConfig, vulnerableConfigViaNestedExpr, safeConfig, safePublicSubset];
