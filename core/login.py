import requests
import time
import urllib3
from requests.utils import quote

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def perform_login(username: str, password: str, result_callback):
    """
    Authenticates against the campus portal.
    result_callback(status, message) is called from a background thread.
    """
    import threading

    def _do_login():
        try:
            url = "https://10.100.1.1:8090/login.xml"
            timestamp_ms = int(time.time() * 1000)

            # Manual URL encoding as per original APK
            encoded_user = quote(username, safe='')
            encoded_pass = quote(password, safe='')

            payload = (
                f"mode=191&username={encoded_user}&password={encoded_pass}"
                f"&a={timestamp_ms}&producttype=your_producttype"
            )

            headers = {
                "Content-Type": "application/x-www-form-urlencoded",
                "User-Agent": "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36"
            }

            response = requests.post(
                url,
                data=payload,
                headers=headers,
                verify=False,
                timeout=15
            )

            if "You are signed in as" in response.text:
                result_callback("connected", "Connected successfully")
            elif "Invalid" in response.text or "denied" in response.text:
                result_callback("failed", "Invalid credentials")
            else:
                result_callback("failed", "Portal error")

        except requests.exceptions.Timeout:
            result_callback("failed", "Connection timeout")
        except Exception as e:
            result_callback("failed", f"Error: {str(e)[:50]}")

    thread = threading.Thread(target=_do_login, daemon=True)
    thread.start()
