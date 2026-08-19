import jwt from 'jsonwebtoken';

export const handler = async (
    event: APIGatewayProxyEvent,
): Promise<APIGatewayProxyResult> => {
  const requestOrigin =
      event.headers['Origin'] ?? event.headers['origin'];

  const authHeader =
      event.headers['Authorization'] ?? event.headers['authorization'];

  const token = authHeader.replace(/^Bearer\s+/i, '');

// ruleid: AIK_js_jwt_unsafe_decode
  const claims = jwt.decode(token);

  if (!claims || typeof claims === 'string') {
    return buildResponse(
        HTTP_BAD_REQUEST,
        { error: 'invalid authorization token' },
        requestOrigin,
    );
  }

  return buildResponse(
      HTTP_OK,
      { url: redirectUrl },
      requestOrigin,
  );
};