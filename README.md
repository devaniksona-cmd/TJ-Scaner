# TJ-Scaner

TJ-Scaner is a **cross-platform passive subdomain enumeration tool** written in **Python**.  
It is inspired by tools like *subfinder* but fully implemented in Python with a **modern hacker-style CLI**.

✔ Works on **Kali Linux**  
✔ Works on **Windows**  
✔ Works on **macOS**

---

## ✨ Features

- Passive subdomain enumeration
- Multiple data sources:
  - Censys
  - crt.sh
  - DNS (HackerTarget)
- DNS verification of subdomains
- Export results in **TXT / JSON / CSV**
- Colorful hacker-style CLI interface
- 100% Python (no Go, no binaries)
- Suitable for **learning, research, and MSc projects**

---

## 📦 Requirements

- Python **3.8+**
- Internet connection
- Censys API credentials

---

## 🐧 Installation on Linux (Kali / Ubuntu / Debian)

```bash
sudo apt update
sudo apt install python3 python3-pip -y

git clone https://github.com/YOURNAME/TJ-Scaner.git
cd TJ-Scaner

pip3 install -r requirements.txt
```

Run:
```bash
python3 main.py -d example.com
```

---

## 🪟 Installation on Windows

### 1️⃣ Install Python
Download Python from:  
https://www.python.org/downloads/

⚠️ **Important:** During installation, check  
**“Add Python to PATH”**

### 2️⃣ Install TJ-Scaner

```powershell
git clone https://github.com/YOURNAME/TJ-Scaner.git
cd TJ-Scaner

pip install -r requirements.txt
```

Run:
```powershell
python main.py -d example.com
```

---

## 🍎 Installation on macOS

```bash
brew install python

git clone https://github.com/YOURNAME/TJ-Scaner.git
cd TJ-Scaner

pip3 install -r requirements.txt
```

Run:
```bash
python3 main.py -d example.com
```

---

## ⚙️ Configuration

Edit the `config.yaml` file and add your **Censys API credentials**:

```yaml
censys:
  api_id: "YOUR_CENSYS_API_ID"
  api_secret: "YOUR_CENSYS_API_SECRET"
```

---

## 🚀 Usage Examples

```bash
# Basic scan
python main.py -d example.com

# Verify subdomains via DNS
python main.py -d example.com --verify

# Save output as JSON
python main.py -d example.com -o json

# Save output as CSV
python main.py -d example.com -o csv
```

---

## 📁 Output

Depending on the selected format, results will be saved as:

- `results.txt`
- `results.json`
- `results.csv`

---

## ⚠️ Disclaimer

This tool is intended **for educational and authorized security testing only**.  
Do **NOT** scan domains without proper permission.

The author is **not responsible for misuse** of this tool.

---

## 👨‍💻 Author

**TJ-Scaner**  
Developed by **TJ**

---

## ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub!
