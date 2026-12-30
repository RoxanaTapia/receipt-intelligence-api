# Deploy

The demo Compose file builds `dockerfile: Dockerfile` from this repo root.
Keep the image file at `Dockerfile`.

The image uses Python 3.11, listens on port 8000, and starts
`uvicorn app.main:app`.
