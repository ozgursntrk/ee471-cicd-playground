# Hermes Agent setup (Week 12)

Agent platform: [Hermes Agent](https://hermes-agent.nousresearch.com/docs) by Nous Research, running in Docker.

## Setup
- LLM provider: Nous Portal (login with device code), model `upstage/solar-mini-4-5:free`
- Messaging channel: Slack (Socket Mode, no public URL needed)
- Data (config, keys, sessions) is stored in the Docker volume `hermes-data`, mounted at `/opt/data`

```powershell
docker volume create hermes-data
docker run -it --rm -v hermes-data:/opt/data nousresearch/hermes-agent setup
docker run -it --rm -v hermes-data:/opt/data nousresearch/hermes-agent setup gateway
docker run -d --name hermes --restart unless-stopped -v hermes-data:/opt/data -e TZ=Europe/Istanbul nousresearch/hermes-agent gateway run
```

## Safety
- The agent runs inside a Docker container, not directly on the host.
- Only my Slack member ID is in `SLACK_ALLOWED_USERS`; everybody else is denied.
- Keys live only in `/opt/data/.env` inside the volume; `.env` is in `.gitignore`.
- No third-party skills were installed.

## Files
- `config.yaml` - agent configuration (no secrets)
- `.env.example` - names of the required environment variables, without values