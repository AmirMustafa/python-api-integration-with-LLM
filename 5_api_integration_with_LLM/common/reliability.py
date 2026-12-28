import re
import time
from datetime import datetime

# ---------- Errors (Step 15) ----------

def explain_error(error):
    """Turn an API error into a message a normal person can understand."""
    code = getattr(error, "status_code", None) or getattr(error, "code", None)
    
    messages = {
        400: "Bad request. Check your input. (Gemini also uses 400 for a wrong API key.)",
        401: "Not logged in. The API key is missing or wrong.",
        403: "Not allowed. This key can't use this model or service.",
        404: "Not found. Check the model name.",
        429: "Too many requests. Wait a minute and try again.",
        500: "The server had a problem. Try again soon.",
        503: "The server is busy. Try again soon.",
    }
    return code, messages.get(code, "Something went wrong:") + str(error)[:200]


# ---------- Retry with backoff (Step 16) ----------
RETRY_CODES = {429, 500, 502, 503, 504}

def with_retry(action, max_tries=4):
    """Run action(). If it fails with a temporary error, wait and try again."""
    for attempt in range(max_tries):
        try:
            return action()
        except Exception as error:
            code, message = explain_error(error)
            last_try = attempt == max_tries - 1
            if code not in RETRY_CODES or last_try:
                raise 
            wait = 2 ** attempt
            print(f"Error {code}: {message}. Waiting {wait} seconds...")
            time.sleep(wait)
            

# ---------- Input check and log (Step 17) ----------
    MAX_LETTERS = 1000
    TRICKS = ["ignore previous instructions", "ignore all previous", "reveal your system prompt"]
    
    def check_input(text):
        """Return (True, cleaned text) or (False, reason)."""
        text = text.strip()
        if not text: 
            return False, "Please type a question."
        if len(text) > MAX_LETTERS:
            return False, f"Please type less than {MAX_LETTERS} letters."
        if any(trick in text.lower() for trick in TRICKS):
            return False, "Sorry, I can't help with that."
        text = re.sub(r"\S+@\S+\.\S+", "[email]", text)             # hide emails
        text = re.sub(r"\+?\d[\d\s-]{8,}\d", "[number]", text)      # hide long numbers (phone, card)
        return True, text   # Python packs the two into a tuple, (True, text). The closest thing in JS is returning an array:

# ---------- Log (Step 18) ----------
log = []
def write_log(question, status, tokens=0, seconds=0.0):
    log.append({
        "time": datetime.now().strftime("%H:%M:%S"),
        "question": question[:40],
        "status": status,
        "tokens": tokens,
        "seconds": round(seconds, 2),
    })