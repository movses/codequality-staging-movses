// Install:
// npm install jwt-decode

import { jwtDecode } from "jwt-decode";

function demo() {
  // A sample unsigned JWT for demonstration purposes
  const token =
    "eyJhbGciOiJub25lIn0.eyJ1c2VySWQiOiIxMjM0Iiwicm9sZSI6ImFkbWluIn0.";

  // ruleid: AIK_js_jwt_unsafe_decode
  const payload = jwtDecode<{ userId: string; role: string }>(token);
  // ruleid: AIK_js_jwt_unsafe_decode
  const header = jwtDecode<Record<string, any>>(token, { header: true });

  console.log("Decoded payload:", payload);
  console.log("Decoded header:", header);
}


