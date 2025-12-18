# 🖧 Basic Network Sniffer (Python)

## 📌 Project Overview

This project is a **Basic Network Sniffer** developed using **Python** and the **Scapy** library. The program captures live network traffic packets and displays important information such as **source IP address, destination IP address, protocol type, port numbers, and payload data**.

This project is created **for educational purposes** and is suitable for **internship submission** to demonstrate basic networking and packet analysis concepts.

---

## 🎯 Objectives

* Capture live network packets from the system
* Analyze packet structure and contents
* Understand how data flows through a network
* Learn basic network protocols such as TCP and UDP
* Display useful packet information in real time

---

## 🛠️ Technologies Used

* **Python 3**
* **Scapy** (Packet capturing and analysis library)
* **Npcap** (Required for packet sniffing on Windows)

---

## ⚙️ System Requirements

* Windows 10 / 11
* Python installed and added to PATH
* Administrator privileges (required for packet sniffing)

---

## 📦 Installation Steps

### 1️⃣ Install Python

Download and install Python from:

* [https://www.python.org/downloads/](https://www.python.org/downloads/)

Make sure to check **"Add Python to PATH"** during installation.

---

### 2️⃣ Install Scapy

Open **Command Prompt as Administrator** and run:

```bash
python -m pip install scapy
```

---

### 3️⃣ Install Npcap (Windows Requirement)

Download and install Npcap from:

* [https://npcap.com/](https://npcap.com/)

During installation, make sure to:

* ✔ Enable **WinPcap API-compatible Mode**

Restart the system after installation.

---

## ▶️ How to Run the Program

1. Open **Command Prompt as Administrator**
2. Navigate to the project folder:

```bash
cd C:\Users\D.KAVIN\networksniffer
```

3. Run the Python file:

```bash
python network_sniffer.py
```

4. Open a browser or use:

```bash
ping google.com
```

The program will start capturing live network packets.

---

## 📤 Sample Output

```
---------- PACKET CAPTURED ----------
Source IP      : 146.75.118.172
Destination IP : 10.230.66.2
Protocol       : 6
Protocol Name  : TCP
Source Port    : 80
Destination Port: 60345
Payload Data   : b'\x16\x03\x01...'
------------------------------------
```

---

## 🧠 Output Explanation

* **Source IP**: IP address of the sender
* **Destination IP**: IP address of the receiver
* **Protocol**: Transport protocol used (TCP/UDP)
* **Ports**: Communication endpoints for applications
* **Payload**: Actual data carried by the packet (raw bytes)

---

## 🛑 How to Stop the Program

Press:

```
CTRL + C
```

---

## ⚠️ Disclaimer

This project is intended **only for educational and learning purposes**. Packet sniffing should be performed **only on authorized networks**.

---

## ✅ Conclusion

The Basic Network Sniffer successfully captures and analyzes real-time network traffic, helping understand packet structure, protocols, and data flow across a network. This project demonstrates foundational networking and Python skills suitable for internship evaluation.

---

## 👨‍💻 Author

**Kavin D**
