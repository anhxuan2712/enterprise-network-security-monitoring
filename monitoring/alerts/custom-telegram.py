#!/usr/bin/env python3
import json
import sys
import urllib.parse
import urllib.request

LOG_FILE = "/var/ossec/logs/integrations.log"


def log(msg: str) -> None:
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(msg + "\n")


def main() -> None:
    if len(sys.argv) < 4:
        log("ERROR: Missing integration arguments")
        sys.exit(1)

    alert_file, bot_token, chat_id = sys.argv[1], sys.argv[2], sys.argv[3]

    try:
        with open(alert_file, "r", encoding="utf-8") as f:
            alert = json.load(f)

        rule, agent = alert.get("rule", {}), alert.get("agent", {})
        text = (
            "🚨 WAZUH SECURITY ALERT\n\n"
            f"Severity: {rule.get('level', 'N/A')}\n"
            f"Rule ID: {rule.get('id', 'N/A')}\n"
            f"Description: {rule.get('description', 'N/A')}\n"
            f"Agent: {agent.get('name', 'N/A')} (ID: {agent.get('id', 'N/A')}, IP: {agent.get('ip', 'N/A')})\n"
            f"Timestamp: {alert.get('timestamp', 'N/A')}"
        )

        data = urllib.parse.urlencode({"chat_id": chat_id, "text": text}).encode()
        req = urllib.request.Request(
            f"https://api.telegram.org/bot{bot_token}/sendMessage",
            data=data,
        )
        with urllib.request.urlopen(req, timeout=15) as res:
            if not json.loads(res.read().decode()).get("ok"):
                raise RuntimeError("Telegram API failed")

        log(f"SUCCESS: rule={rule.get('id')} agent={agent.get('name')}")
    except Exception as e:
        log(f"ERROR: {type(e).__name__}")
        sys.exit(1)


if __name__ == "__main__":
    main()
