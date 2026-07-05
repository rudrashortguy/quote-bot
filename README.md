# Quote Bot

Random quote generator with Slack integration. Returns a quote from the local DB or generates one via Ollama.

## Slack Webhook Setup

1. Go to https://api.slack.com/apps → Create New App → From scratch
2. Under **Incoming Webhooks**, toggle Activate Incoming Webhooks → On
3. Click **Add New Webhook to Workspace**, select a channel → copy the webhook URL
4. Pass this URL to `POST /api/send`

## API

| Method | Path | Body | Description |
|--------|------|------|-------------|
| POST | `/api/quote` | — | Returns a random quote |
| POST | `/api/send` | `{"webhook_url": "..."}` | Sends a random quote to Slack |

## Run

```bash
pip install fastapi uvicorn requests
uvicorn backend.main:app --reload
```

Set `OLLAMA_URL` to use a custom Ollama endpoint (default `http://localhost:11434/api/generate`).
