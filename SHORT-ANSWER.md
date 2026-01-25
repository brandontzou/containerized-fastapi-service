# Short Answer Questions

## What status code should be raised when a query parameter does not match our expectations?

[HTTP Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status) might be a good reference

The HTTP status code that should be raised is 422 Unprocessable Entity when a query parameter is missing or doesn't meet the expected type or format. This status code indicates that the server understood the request but can't process it due to semantic validation errors. FastAPI automatically returns this status code for invalid or missing query parameters.

## What does `Poetry` handle for us?

Poetry handles project dependencies which includes installing packages, resolving compatible versions, and generating a lock file to ensure reproducible builds. Poetry also creates and manages isolated virtual environments for the project. This simplifies dependency management and ensures consistency across development and deployment environments.

## What advantages do multi-stage docker builds give us?

One advantage that multi-stage Docker builds give us is that it allows us to separate the build environment from the runtime environment. This enables us to exclude unnecessary build tools and dependencies from the final image which results in smaller and more secure containers. Another advantage is that it improves build efficiency and reduces the overall attack surface.