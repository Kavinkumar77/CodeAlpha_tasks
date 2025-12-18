import re

# Suspicious words commonly used in phishing
SUSPICIOUS_KEYWORDS = [
    "login", "verify", "update", "secure",
    "account", "bank", "password", "confirm"
]

def analyze_url(url):
    print("\n--- URL ANALYSIS ---")
    risk_score = 0

    # Check HTTPS
    if not url.startswith("https://"):
        print("⚠️ URL does not use HTTPS")
        risk_score += 1

    # Check suspicious keywords
    for word in SUSPICIOUS_KEYWORDS:
        if word in url.lower():
            print(f"⚠️ Suspicious keyword found: {word}")
            risk_score += 1

    # Check @ symbol (URL redirection trick)
    if "@" in url:
        print("⚠️ '@' symbol found in URL")
        risk_score += 1

    return risk_score


def analyze_email(email_text):
    print("\n--- EMAIL ANALYSIS ---")
    risk_score = 0

    # Urgency indicators
    urgency_words = ["urgent", "immediately", "action required", "suspended"]

    for word in urgency_words:
        if word in email_text.lower():
            print(f"⚠️ Urgency word found: {word}")
            risk_score += 1

    # Request for sensitive info
    if re.search(r"password|otp|bank|card", email_text.lower()):
        print("⚠️ Request for sensitive information detected")
        risk_score += 1

    return risk_score


def risk_evaluation(score):
    print("\n--- RISK EVALUATION ---")
    if score >= 4:
        print("❌ HIGH RISK: Likely phishing attack")
    elif score >= 2:
        print("⚠️ MEDIUM RISK: Suspicious content")
    else:
        print("✅ LOW RISK: Appears safe")


def security_recommendations():
    print("\n--- SECURITY RECOMMENDATIONS ---")
    print("✔ Do not click unknown links")
    print("✔ Verify sender email address")
    print("✔ Always check HTTPS")
    print("✔ Never share passwords or OTPs")
    print("✔ Use multi-factor authentication (MFA)")


def main():
    print("=== PHISHING AWARENESS & DETECTION TOOL ===")

    url = input("\nEnter a URL to analyze: ")
    email_text = input("\nPaste email content to analyze: ")

    total_score = 0
    total_score += analyze_url(url)
    total_score += analyze_email(email_text)

    risk_evaluation(total_score)
    security_recommendations()


if __name__ == "__main__":
    main()
