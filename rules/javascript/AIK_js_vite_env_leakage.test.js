import { defineConfig, loadEnv } from "vite";

export default defineConfig(({ mode }) => {
  // Load env file based on `mode` in the current working directory.
  // Set the third parameter to '' to load all env regardless of the
  // `VITE_` prefix.
  // ruleid: AIK_js_vite_env_leakage
  const env = loadEnv(mode, process.cwd(), "");
  return {
    define: {
      // Provide an explicit app-level constant derived from an env var.
      __APP_ENV__: JSON.stringify(env.APP_ENV),
    },
    // Example: use an env var to set the dev server port conditionally.
    server: {
      port: env.APP_PORT ? Number(env.APP_PORT) : 5173,
    },
  };
});

const envFilter = ["DEV_", "TEST_"];

export const envResolve = (mode = process.env.NODE_ENV, filter = envFilter) => {
  // ok: AIK_js_vite_env_leakage
  return loadEnv(mode, process.cwd(), filter);
};
