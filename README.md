
# Cybersecurity & Cryptography Toolkit 🛡️

A comprehensive Python project that combines a **Graphical User Interface (GUI) for Encryption** with a **Brute Force Password Cracking Simulator**. This toolkit is designed for educational purposes to demonstrate both defensive and offensive cryptographic concepts.

---

## 🛠️ Part 1: Encryption/Decryption GUI

This module provides a user-friendly interface built with **Tkinter** to secure text using three different algorithms.

### Supported Algorithms:

1. **Caesar Cipher**: A substitution cipher that shifts characters by a fixed numeric key.
2. **Rail Fence Cipher**: A transposition cipher that arranges text in a **zigzag pattern**.
3. **DES (Data Encryption Standard)**: A symmetric-key block cipher (ECB mode) using an 8-character key.

---

## 🔍 Part 2: Brute Force Simulator

A script that demonstrates how password strength is tested through exhaustive search.

### How it Works:

* **Target**: Matches a **SHA-256** hash of a target password.
* **Mechanism**: Generates combinations of letters, digits, and symbols using `itertools`.
* **Metrics**: Reports total attempts and time taken to find a match.

---

## 🚀 Getting Started

### Prerequisites:

* Python 3.x
* `pycryptodome` (Required for DES)

```bash
pip install pycryptodome

```

### Installation:

1. Clone the repository.
2. Run `python main_gui.py` for the encryption tool or `python brute_force.py` for the simulator.

---

## ⚠️ Disclaimer

**This project is for educational and ethical testing purposes only.** The DES algorithm and Brute Force techniques are included specifically to illustrate cryptographic vulnerabilities. They should **not** be used for malicious activities or for securing highly sensitive real-world data. The author is not responsible for any misuse of this software.

---

## 📝 License

Distributed under the **MIT License**. This means you are free to use, copy, modify, and distribute the software, provided that the original copyright notice and this permission notice are included in all copies or substantial portions of the software.

---

