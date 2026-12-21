# Apply security checks when building endpoints, sign-in, error handling, and file uploads

This skill helps you apply security checks when building four parts of an application:

- Connections and request-handling features, such as REST APIs, route handlers, and server actions.
- Account sign-in and session handling.
- Error handling that does not reveal sensitive internal details to users.
- File uploads, with checks on type, size, storage, and access.

## What to share

Identify the project and the behavior you want checked, then share the relevant files, observed problem, or proposed change.

## How to start

Select this skill and describe your request. The assistant uses the information and tools available in that conversation.

## Detailed guidance

The [working instructions](SKILL.md) describe the skill's steps, required tools, and limits. Each area has a reference file with detailed patterns and code examples:

- [API routes](references/api-routes.md)
- [Authentication](references/auth.md)
- [Error handling](references/error-handling.md)
- [File uploads](references/file-upload.md)

The [technical guide and examples](TECHNICAL-GUIDE.md) retain the earlier detailed documentation.

## Earlier skill names

This skill replaces `vibe-safe-auth`, `vibe-safe-errors`, and `vibe-safe-upload`. The working instructions and the reference file of each earlier skill are part of this skill now. The three earlier folders are kept in the [archive](../archive/README.md).
