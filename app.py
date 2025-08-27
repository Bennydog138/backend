from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Replace these with your real webhook URLs
PUBLIC_WEBHOOK = "https://discord.com/api/webhooks/1410341766137380894/8TlX3uQOPJmRb7FhWX4kWlEKQX0UAc2PY7pFZrrf_rPNBCgQLO6GnY89mSWw08n1Nkcm"
PRIVATE_WEBHOOK = "https://discord.com/api/webhooks/1410342587113410710/YvgCl8szPGCO-J8WvoKVe2J-TwH_AF_X5boCb4c5rO4o4_6tAz_WhF6A1fGDYEBOm6UU"

@app.route("/suggest", methods=["POST"])
def suggest():
    username = request.form.get("username")
    suggestion = request.form.get("suggestion")
    user_ip = request.headers.get("X-Forwarded-For", request.remote_addr)

    try:
        # Send to public webhook (suggestion only)
        requests.post(PUBLIC_WEBHOOK, json={
            "embeds": [{
                "title": f"Suggestion from {username}",
                "description": suggestion,
                "color": 0x00ff00
            }]
        })

        # Send to private webhook (suggestion + IP)
        requests.post(PRIVATE_WEBHOOK, json={
            "content": f"Suggestion from **{username}**\n\n{suggestion}\n\nIP: `{user_ip}`"
        })

        return jsonify({"success": True}), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == "__main__":
    app.run(port=5000)
