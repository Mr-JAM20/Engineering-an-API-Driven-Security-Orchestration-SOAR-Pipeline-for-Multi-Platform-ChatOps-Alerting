import json
import requests

# 🎯 THE PRODUCTION FIX: Paste your secret Slack Webhook URL token link here!
SLACK_WEBHOOK_URL = "<NOTE THAT I REMOVE ANG CUT OFF THE API TEXT FOR PRIVACY & SECURITY PURPOSES FORM HERE THE API SHOULD BE HERE!>"
json_log_source = "C:/Users/lenovo/Desktop/python.py/SECURITY_SCAN_LOG/security_events.json"

print("🛰️ [SOC AUTOMATION] Initializing enterprise Slack notification pipeline...\n")

with open(json_log_source, "r") as file:
    for line in file:
        event_matrix = json.loads(line)
        
        agent_node  = event_matrix.get("agent")
        attacker_ip = event_matrix.get("data", {}).get("srcip")
        alert_level = event_matrix.get("rule", {}).get("level")
        alert_desc  = event_matrix.get("rule", {}).get("description")
        
        # Trigger our automated notifier block ONLY for high-severity alerts
        if alert_level and alert_level >= 12:
            print(f"🔥 [CRITICAL SIEM MATCH] Packaging Slack Alert Block payload...")
            
            # Format the output using clean enterprise markdown styling string parameters
            alert_message = f"🚨 *[SOC EMERGENCY INTERCEPT]*\n" \
                            f"• *Severity Level:* `{alert_level}`\n" \
                            f"• *Description:* _{alert_desc}_\n" \
                            f"• *Targeted Asset:* `{agent_node}`\n" \
                            f"• *Attacker Origin IP:* *{attacker_ip}*"
            
            # Package the message text data inside the structure Slack's API demands
            payload_data = {"text": alert_message}
            headers_map  = {"Content-Type": "application/json"}
            
            # Execute the outgoing network handshake
            response = requests.post(SLACK_WEBHOOK_URL, json=payload_data, headers=headers_map)
            
            if response.status_code == 200:
                print("✅ SUCCESS: Alert successfully flashed in the corporate Slack workspace!")
            else:
                print(f"❌ ERROR: Slack API rejected traffic. Status Code: {response.status_code}")
