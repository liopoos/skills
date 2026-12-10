#!/usr/bin/env python3

import argparse
import json
import os
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


def main():
    args = parse_args()
    send_notification(args)
    print("Bark notification sent.")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Send a Bark notification to a single device.",
        epilog="Set BARK_BASE_URL and BARK_DEVICE_KEY in the environment.",
    )
    parser.add_argument("--title", help="Notification title")
    parser.add_argument("--subtitle", help="Notification subtitle")
    parser.add_argument("body", help="Notification body")
    args = parser.parse_args()

    args.base_url = os.environ.get("BARK_BASE_URL", "").strip()
    args.device_key = os.environ.get("BARK_DEVICE_KEY", "").strip()
    if not args.base_url or not args.device_key:
        parser.error("Set BARK_BASE_URL and BARK_DEVICE_KEY.")

    try:
        base = urlsplit(args.base_url)
    except ValueError as error:
        parser.error(f"Invalid BARK_BASE_URL. {error}")
    if base.scheme not in ("http", "https") or not base.hostname or base.query or base.fragment:
        parser.error("BARK_BASE_URL must be an HTTP(S) server address with an optional path prefix.")

    return args


def send_notification(args):
    payload = {"device_key": args.device_key, "body": args.body}
    if args.title is not None:
        payload["title"] = args.title
    if args.subtitle is not None:
        payload["subtitle"] = args.subtitle

    request = Request(
        args.base_url.rstrip("/") + "/push",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=20) as response:
            status = response.status
            result = json.load(response)
    except HTTPError as error:
        with error:
            detail = error.read().decode("utf-8", errors="replace").strip()
        raise SystemExit(f"Bark notification failed (HTTP {error.code}). {detail}") from None
    except OSError as error:
        raise SystemExit(f"Bark request failed. {error}") from None
    except ValueError as error:
        raise SystemExit(f"Could not parse the Bark response. {error}") from None

    if not isinstance(result, dict):
        raise SystemExit("The Bark response must be a JSON object.")
    if status != 200 or result.get("code") != 200:
        raise SystemExit(f"Bark notification failed (HTTP {status}). {result.get('message', '')}")


if __name__ == "__main__":
    main()
