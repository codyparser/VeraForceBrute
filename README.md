# VeraForceBrute 🔐

A Python-based smart brute-force utility to recover a **forgotten VeraCrypt password** when you partially remember the password structure.

This tool is designed for scenarios where:
- You remember the **base portion** of the password.
- You know **possible character sets, patterns, or combinations** used in the remaining portion.
- You want to systematically generate and test all feasible combinations to recover the correct password.

> ⚠️ Disclaimer: This tool is strictly intended for recovering access to **your own encrypted volumes**.

---

## Features
- Intelligent brute-force strategy
- Config-driven password generation
- Targeted brute forcing
- Easy CLI execution

---

## Installation
```bash
git clone <your-repo-url>
cd VeraForceBrute
pip install -r requirements.txt
```

---

## Configuration

You must update the relevant config file inside the `config/` folder before running.

```
config/
├── linux.config.json
├── mac.config.json
├── windows.config.json
```

---

## Usage
```bash
python VeraForceBrute.py <absolute_path_to_encrypted_volume>
```

---

## Example Usages

### Windows
```bash
python VeraForceBrute.py "D:\Encrypted\vault.hc"
```

### Linux
```bash
python VeraForceBrute.py "/home/surya/secure/vault.hc"
```

### External Drive
```bash
python VeraForceBrute.py "/media/usb_drive/veracrypt_container.hc"
```

---

## Password Pattern Logic

### Known Base + Fixed Variations
```
Base:     MySecure@2024!
Unknown:  [1, 2, @]

Generated:
MySecure@2024!
MySecure@2024!1
MySecure@2024!12
MySecure@2024!12@
MySecure@2024!2
MySecure@2024!2@
MySecure@2024!@
MySecure@2024!1@
```

---

## Safety Notice
This project is intended **only for legitimate password recovery**. Do not use on volumes you do not own.

---

## Author

**Name:** Cody Parser  
**Email:** liftedbytes@outlook.com
