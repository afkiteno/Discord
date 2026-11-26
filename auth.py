import json

import requests
from flask import Flask, request

app = Flask(__name__)

with open("config.json", "r") as f:
    config = json.load(f)

CLIENT_ID = config["CLIENT_ID"]
CLIENT_SECRET = config["CLIENT_SECRET"]
REDIRECT_URI = config["REDIRECT_URI"]


@app.route("/callback")
def callback():
    code = request.args.get("code")

    if not code:
        return "Error: No code found.", 400

    data = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI,
    }

    try:
        response = requests.post(
            "https://discord.com/api/v10/oauth2/token", data=data, timeout=15
        )

        res_data = response.json()

        if response.status_code != 200:
            return f"OAuth Error: {res_data}", 400

        access_token = res_data["access_token"]
        refresh_token = res_data.get("refresh_token")

        user_response = requests.get(
            "https://discord.com/api/v10/users/@me",
            headers={"Authorization": f"Bearer {access_token}"},
            timeout=15,
        )

        if user_response.status_code != 200:
            return (f"User lookup failed: {user_response.status_code}", 400)

        user_info = user_response.json()

        config["USER_ID"] = user_info["id"]
        config["ACCESS_TOKEN"] = access_token
        config["REFRESH_TOKEN"] = refresh_token

        with open("config.json", "w") as f:
            json.dump(config, f, indent=4)

        return """
        <h1>Success!</h1>
        <p>config.json has been updated successfully.</p>
        <p>User ID, Access Token, and Refresh Token saved.</p>
        <p>You can now close this tab.</p>
        """

    except requests.RequestException as e:
        return f"Request Error: {e!s}", 500

    except (ValueError, KeyError) as e:
        return f"Response Error: {e!s}", 500

    except OSError as e:
        return f"File Error: {e!s}", 500


if __name__ == "__main__":
    app.run(port=5000)
