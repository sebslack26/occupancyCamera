import json
import time
import random
from datetime import datetime

# Debounce tracking
last_alert_time = {}
debounce_seconds = 30

def build_occupancy_alert(zone, count, limit):
    """Builds Block Kit message for Slack alert."""
    now = datetime.now().strftime("%H:%M:%S")
    blocks = [
        {
            "type": "header",
            "text": {
                "type": "plain_text",
                "text": f"Occupancy limit exceeded: {zone}",
                "emoji": True
            }
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"*{count} people* against a limit of *{limit}* in {zone}\nDetected at {now}"
            }
        },
        {
            "type": "actions",
            "elements": [
                {
                    "type": "button",
                    "text": {
                        "type": "plain_text",
                        "text": "Acknowledge"
                    },
                    "style": "primary",
                    "value": f"ack_{zone}"
                },
                {
                    "type": "button",
                    "text": {
                        "type": "plain_text",
                        "text": "View camera"
                    },
                    "url": "https://example.com/camera"
                }
            ]
        }
    ]
    return {"blocks": blocks}

def post_alert_to_slack(zone, count, limit, slack_client=None):
    """Posts alert with debounce."""
    key = f"{zone}_{limit}"
    current_time = time.time()
    if key in last_alert_time and (current_time - last_alert_time[key]) < debounce_seconds:
        return "Debounced - no duplicate post"
    last_alert_time[key] = current_time
    
    message = build_occupancy_alert(zone, count, limit)
    if slack_client:
        # slack_client.chat_postMessage(channel=..., blocks=message["blocks"])
        pass
    print(json.dumps(message, indent=2))  # For demo
    return message

def post_back_to_normal(zone, thread_ts, slack_client=None):
    """Posts threaded back to normal reply."""
    reply = {
        "thread_ts": thread_ts,
        "text": "Back to normal ✅"
    }
    if slack_client:
        # slack_client.chat_postMessage(...)
        pass
    print(json.dumps(reply, indent=2))
    return reply

# Simulation with counts
zones = {'Warehouse': 27, 'Office': 10, 'Lobby': 35}
for zone, count in zones.items():
    limit = 20 if zone == 'Warehouse' else 15
    if count > limit:
        post_alert_to_slack(zone, count, limit)
        # Simulate threaded reply
        post_back_to_normal(zone, "1796375478.209909")