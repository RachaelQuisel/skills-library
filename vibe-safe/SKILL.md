---
name: vibe-safe
version: 1.1.0
description: Enforces security-first coding when building APIs and endpoints, authentication, error handling, and file uploads. Applies RAILGUARD protocol for input validation, authentication checks, rate limiting, and structured error responses. Covers login, signup, sessions, password hashing, and CSRF protection; error handling that logs internally but never leaks sensitive information to clients; and file uploads with MIME validation, size limits, safe storage, and access control. Use when creating REST APIs, route handlers, server actions, or any backend endpoint; when building auth flows, password reset, session management, or OAuth integration; when adding try/catch blocks, error boundaries, creating error responses, or building error handling middleware; and when building image uploads, document uploads, media handling, or any user-submitted file processing. Replaces vibe-safe-auth, vibe-safe-errors, and vibe-safe-upload.
tags:
  - skill
---

# Vibe-Safe: secure APIs, authentication, error handling, and file uploads

## Purpose in plain English

This skill helps you apply security checks when building four parts of an application. The four parts are connections and request-handling features, account sign-in and session handling, error handling that does not reveal sensitive internal details to users, and file uploads with checks on type, size, storage, and access.

## How to explain the result

For a client-facing explanation, use ordinary words and the requested format. Explain unfamiliar abbreviations. Name what each number counts and explain its practical meaning. Keep internal identifiers out of the explanation. Keep necessary technical details in the working steps and technical references.

## Following the process

Use the process below. Preserve its conditions, commands, checks, and approval rules. Use information the user already supplied. Follow the existing questions or stopping rules when required information is missing.


Apply these principles when building APIs and endpoints, implementing authentication, handling errors, and handling file uploads.

## Pick the areas that apply

This skill covers four areas. One change can touch more than one area. A login endpoint is an API endpoint and authentication. An upload handler is an API endpoint and a file upload. Apply the section for each area the work touches. Read that area's reference file for detailed patterns and code examples.

| The work involves | Section to apply | Reference file |
|---|---|---|
| REST APIs, route handlers, server actions, or any backend endpoint | APIs and endpoints | `references/api-routes.md` |
| Auth flows, login, signup, password reset, session management, or OAuth integration | Authentication | `references/auth.md` |
| try/catch blocks, error boundaries, error responses, or error handling middleware | Error handling | `references/error-handling.md` |
| Image uploads, document uploads, media handling, or any user-submitted file processing | File uploads | `references/file-upload.md` |

Where two sections give different answers for the same code, follow the section for the more specific area. Example: a login handler returns the generic "Invalid credentials" error from the Authentication section.

## APIs and endpoints

Apply these principles when building APIs and endpoints.

### Risk-First Thinking

Before writing code:
1. **Think:** "How could this break? What would an attacker try?"
2. **Plan:** "What tests will catch that break?"
3. **Code:** Generate with security built in
4. **Verify:** Include at least one edge case test

### Non-Negotiable Constraints

- NEVER hardcode secrets — use environment variables
- NEVER use string concatenation in SQL — parameterized queries only
- NEVER expose stack traces or file paths in error responses
- ALWAYS validate ALL inputs server-side (Zod or similar)
- ALWAYS comment why when making security decisions

### Secure API Defaults

When building any endpoint, apply:
- Authentication check (unless explicitly public)
- Authorization check (user can access this resource)
- Rate limiting
- Input validation with Zod
- Structured error responses: `{ error: string, code?: string }`

### When to Read Reference

For detailed API route patterns and code examples, read `references/api-routes.md`.

## Authentication

Apply these principles when implementing authentication.

### Risk-First Thinking

Before writing auth code:
1. **Think:** "How could an attacker bypass this?"
2. **Plan:** "What tests catch auth failures?"
3. **Code:** Generate with security built in
4. **Verify:** Test both happy path and attack scenarios

### Non-Negotiable Constraints

- NEVER store passwords in plaintext or with reversible encryption
- NEVER send passwords in URL query parameters
- NEVER log passwords, tokens, or session IDs
- NEVER return different errors for "user not found" vs "wrong password"
- ALWAYS use bcrypt (cost >= 12) or Argon2id for password hashing
- ALWAYS use generic error: "Invalid credentials"

### Secure Auth Defaults

When building login/signup:
- Session-based auth with CSRF protection
- Rate limiting: 5 attempts per 15 min per IP+username
- Account lockout after failed attempts
- Secure cookies: `httpOnly`, `secure`, `sameSite: 'lax'`

### When to Read Reference

For detailed auth implementation patterns, read `references/auth.md`.

## Error handling

Apply these principles when handling errors.

### Risk-First Thinking

Before writing error handling:
1. **Think:** "What information could leak to attackers?"
2. **Plan:** "What gets logged vs returned?"
3. **Code:** Generate with security built in
4. **Verify:** Test that errors don't expose internals

### Non-Negotiable Constraints

- NEVER return stack traces to clients
- NEVER expose file paths, dependency versions, or database details
- NEVER silently swallow errors without logging
- NEVER use `catch (e: any)` — use `catch (error: unknown)`
- ALWAYS log full error internally with context
- ALWAYS return sanitized, generic errors to clients

### Secure Error Defaults

When handling errors:
- Wrap all async operations in try/catch
- Log internally: full error, path, method, user ID
- Return to client: generic message, error code, appropriate status
- Use structured responses: `{ error: string, code?: string }`

### When to Read Reference

For detailed error handling patterns, read `references/error-handling.md`.

## File uploads

Apply these principles when handling file uploads.

### Risk-First Thinking

Before writing upload code:
1. **Think:** "What malicious files could be uploaded?"
2. **Plan:** "How do I validate before storing?"
3. **Code:** Generate with security built in
4. **Verify:** Test with malicious file types

### Non-Negotiable Constraints

- NEVER store uploads in the webroot or publicly accessible directories
- NEVER trust client-provided Content-Type or filename
- NEVER use original filenames as storage keys
- ALWAYS validate MIME type from file magic bytes
- ALWAYS enforce size limits before buffering

### Secure Upload Defaults

When building file uploads:
- Validate MIME from magic bytes (use `file-type` library)
- Enforce size limits (e.g., 10MB images, 50MB docs)
- Store in cloud storage (S3, R2, GCS)
- Generate random filenames
- Use pre-signed URLs with short expiration

### When to Read Reference

For detailed file upload patterns, read `references/file-upload.md`.
