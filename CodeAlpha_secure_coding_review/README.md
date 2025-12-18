# 🛡️ Phishing Awareness Training (Python)

## 📌 Project Overview

This project is a **Python-based Phishing Awareness Training tool** developed as part of an **internship task**. The objective of this project is to educate users about phishing attacks by demonstrating how phishing emails and fake websites can be identified using **static analysis techniques**.

The tool analyzes **URLs** and **email content** to detect common phishing indicators and provides a **risk assessment** along with **security recommendations**.

---

## 🎯 Objectives

* Create awareness about phishing attacks
* Identify phishing emails using text analysis
* Detect fake or suspicious websites using URL inspection
* Apply static analysis without executing any links or content
* Provide security recommendations and remediation steps

---

## 🧠 What is Phishing?

Phishing is a cyber attack technique where attackers impersonate trusted entities to trick users into revealing sensitive information such as passwords, OTPs, or banking details. These attacks are commonly carried out through emails and fake websites.

---

## 🔍 How the Tool Works

The Python program performs the following checks:

### URL Analysis

* Verifies whether HTTPS is used
* Detects suspicious keywords in the URL
* Identifies unsafe characters like `@` used in redirection attacks

### Email Content Analysis

* Detects urgency-related words (e.g., "urgent", "suspended")
* Identifies requests for sensitive information

### Risk Evaluation

Based on the detected indicators, the tool classifies the input as:

* **Low Risk**
* **Medium Risk**
* **High Risk (Likely Phishing)**

---

## 🛠️ Technology Used

* **Programming Language:** Python 3
* **Analysis Type:** Static Analysis
* **Libraries Used:** Python Standard Library only (`re` module)

No external libraries or installations are required.

---

## 📂 Project Structure

```
PhishingAwareness/
│
├── phishing_detector.py
├── README.md
```

---

## ▶️ How to Run the Project

1. Ensure Python 3 is installed on your system
2. Open Command Prompt in the project directory
3. Run the following command:

```bash
python phishing_detector.py
```

4. Enter a URL and email content when prompted

---

## 🧪 Sample Input

**URL:**

```
http://secure-login-paypal.com@phishingsite.com
```

**Email Content:**

```
Your account is suspended. Action required immediately. Please verify your password.
```

---

## 📊 Sample Output

* Warnings for insecure URL and suspicious patterns
* Detection of urgency and sensitive data requests
* Final risk classification as **High Risk**
* Security recommendations for prevention

---

## 🔐 Security Recommendations Provided

* Do not click unknown or suspicious links
* Always verify HTTPS before entering credentials
* Never share passwords or OTPs via email
* Verify sender identity
* Enable Multi-Factor Authentication (MFA)

---

## 🧾 Findings & Remediation

### Findings

* Phishing attacks rely on urgency and trust
* Fake websites often mimic real domains
* Lack of HTTPS is a strong phishing indicator

### Remediation Steps

* Improve user awareness through training
* Use secure coding practices
* Implement input validation and authentication
* Conduct regular security audits

---

## 📌 Conclusion

This project demonstrates how phishing awareness can be achieved using simple Python-based static analysis. By educating users and identifying phishing indicators, the tool helps reduce the risk of phishing attacks and promotes safer online behavior.

---

## 👨‍💻 Author

**Kavin D**

---

## 📎 Note

This project is intended strictly for **educational and awareness purposes** and does not perform any malicious activity.
