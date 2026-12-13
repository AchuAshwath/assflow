A code repository is available in the `/app` directory. Your task is to implement the changes necessary to satisfy the following Pull Request (PR) description:

<pr_description>
# Title: The API has no health check endpoint

## Description
Load balancers and uptime monitors need a cheap way to ask whether the mini-api service is up. Today there is no such endpoint, so a request to `/health` returns 404 and monitors report the service as down.

## Requirements
- A public endpoint must handle `GET /health`.
- It must respond with status 200 and the JSON body `{"status": "ok"}`.
- Existing endpoints (`GET /items`, `GET /items/{item_id}`) must keep their current behaviour.

## Interface
No new interfaces are introduced.
</pr_description>
