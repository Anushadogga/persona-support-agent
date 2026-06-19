# API Authentication

All API requests require:

Authorization: Bearer <TOKEN>

Common errors:

401 Unauthorized
- Missing token
- Expired token
- Invalid token

403 Forbidden
- Insufficient permissions

To resolve:
1. Verify token validity.
2. Refresh access token.
3. Retry request.