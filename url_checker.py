def check_url(url):
    if "https" not in url:
        return "⚠️ Not Secure (No HTTPS)"
    if "@" in url or "-" in url:
        return "⚠️ Suspicious URL"
    return "✅ Looks Safe"