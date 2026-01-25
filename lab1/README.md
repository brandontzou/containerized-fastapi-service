## What your application does
The application is a REST API built with FastAPI. The application provides a health check endpoint and a greeting endpoint that accepts a query parameter and returns a personalized message. The API also exposes interactive documentation and an OpenAPI specification.

## How to build your application
The application is built using Docker with a multi-stage build to reduce image size. The Docker image can be built using the docker build command from the lab1/ directory, which installs dependencies using Poetry in the build stage and copies only the necessary artifacts into the runtime image.

## How to run your application
The application is run inside a Docker container using uvicorn as the ASGI server. After building the image, the container can be started with Docker and exposes the API on port 8000. This allows requests to be made to the application via a browser or command-line tools.

## How to test your application
The application is tested using pytest along with FastAPI’s TestClient. Tests validate correct behavior for all required endpoints, including success cases and error handling. The test suite can be executed using Poetry to ensure the correct environment and dependencies are used.