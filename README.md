# Airbox Flask example

Send WhatsApp and Instagram messages with [Airbox](https://airboxhq.dev) from a Flask route: one REST API for both. The example sends on WhatsApp. To send on Instagram, set `channel` to `instagram` and `to` to the `from` of the customer's message.

## Run it

1. Get a test key: sign up at [app.airboxhq.dev/signup](https://app.airboxhq.dev/signup). A test key sends to a simulator, so nothing reaches a real phone.
2. Put it in the environment:

   ```bash
   export AIRBOX_API_KEY=your-test-key
   ```

3. Install and start the server:

   ```bash
   python3 -m venv .venv && . .venv/bin/activate
   pip install -r requirements.txt
   flask --app app run --port 8000
   ```

Then send a message:

```bash
curl -X POST http://127.0.0.1:8000/send-text
```

## Docs

The [docs](https://airboxhq.dev/docs) cover every call, and [llms-full.txt](https://airboxhq.dev/llms-full.txt) gives a coding agent the whole API in one file.

## License

MIT
