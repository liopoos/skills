---
name: bark-push
description: Send notifications to an iPhone or Apple Watch through Bark Server. Use when asked to send Bark messages, add Bark alerts to scripts or jobs, send batch pushes, or troubleshoot Bark delivery.
---

# Bark Push Notifications

## Choose a delivery method

Send a notification only when the user explicitly asks to send it. Use placeholders when explaining the API, diagnosing configuration, or writing integration examples.

1. If Bark MCP is available in the current session, use `notify` first. Pass `device_key` to the generic endpoint. For a device-specific endpoint, check that its bound device matches the intended recipient.
2. If MCP is unavailable, use the [push script](scripts/push.py) for a single device. For direct HTTP requests, additional fields, or a single request to multiple devices, use the examples in the [local API reference](references/api.md).

## Push script for one device

Copy the test link from the Bark app and use its server address and device key. Set `BARK_BASE_URL` to that server address, including any path prefix on a self-hosted instance. For the official service, use `https://api.day.app`. Load the key from an environment variable or your deployment's secret configuration. Keep it out of code, logs, and replies.

Export `BARK_BASE_URL` and `BARK_DEVICE_KEY`, then run this command from the skill directory. The script uses the Python 3 standard library. The title and subtitle are optional. The script exits with a nonzero status on failure.

```sh
./scripts/push.py --title 'Build complete' 'The latest version has been deployed.'
```

## API reference and troubleshooting

Use the [local API reference](references/api.md) for routine integration and troubleshooting. It covers MCP tool arguments, HTTP compatibility endpoints, batch responses, and diagnostic checks.
