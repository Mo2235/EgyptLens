import hashlib, hmac, os, secrets, smtplib, time
from email.message import EmailMessage
from security import log

codes = {}  # email -> [hash, expires, attempts]
digest = lambda c: hashlib.sha256(c.encode()).hexdigest()

def configured():
    return bool(os.getenv("SMTP_USER") and os.getenv("SMTP_PASS"))

def send(email, code):
    msg = EmailMessage()
    msg["Subject"], msg["From"], msg["To"] = "EgyptLens password reset", os.environ["SMTP_USER"], email
    msg.set_content(f"Your code: {code}\nكود استرجاع كلمة السر: {code}\nValid for 10 minutes.")
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=30) as s:
            s.login(os.environ["SMTP_USER"], os.environ["SMTP_PASS"])
            s.send_message(msg)
    except Exception as e:
        log.warning("reset_email_failed %s", type(e).__name__)

def new_code(email):
    code = f"{secrets.randbelow(1_000_000):06d}"
    codes[email] = [digest(code), time.monotonic() + 600, 0]
    return code

def check(email, code):
    entry = codes.get(email)
    if not entry or time.monotonic() > entry[1] or entry[2] >= 5:
        return False
    entry[2] += 1
    if not hmac.compare_digest(entry[0], digest(code)):
        return False
    del codes[email]
    return True
