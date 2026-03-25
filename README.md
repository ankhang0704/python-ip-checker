# 🚀 Python IP Ping Tool

A simple yet powerful Command Line Interface (CLI) tool designed to batch check the network connectivity (Ping) of multiple IP addresses directly from an Excel file.

What makes this tool stand out is its **Intelligent Data Filtering**, which automatically strips away "noise" such as Port numbers (`:80`) or extra notes (`(44)`) from your IP list.

---

## ✨ Key Features

- **Excel Integration**: Supports the popular `.xlsx` format powered by the Pandas library.
- **Smart Regex Filter**: 
    - **Auto-clean IP**: `192.168.1.1:80` ➔ `192.168.1.1`
    - **Ignore annotations**: `172.16.0.1 (server)` ➔ `172.16.0.1`
- **Stable Pinging**: Sends 4 packets per request to ensure accurate results and minimize network jitter errors.
- **Real-time Interaction**: 
    - Press **[R]** to re-read the Excel file and re-scan immediately (perfect for quick updates).
    - Press any other key to exit.
- **Detailed Reporting**: Displays visual result tables and lists all FAILED IPs at the end of the process for quick troubleshooting.

---

## 🛠 System Requirements

- **Python**: Version 3.10 or higher.
- **Libraries**: `pandas`, `openpyxl`.

---

## 📦 Installation

1. **Clone the repository:**
```bash
   git clone [https://github.com/ankhang0704/python-ip-checker.git](https://github.com/ankhang0704/python-ip-checker.git)
   cd python-ip-checker
```

2. **Clone the repository:**
```bash
    pip install pandas openpyxl
```
3. **Input Excel Format**
 - The application requires an Excel file named danh_sach_ip.xlsx located in the same directory as the script. Data should follow this      structure:

## 🚀 Usage Guide

1. **Ensure danh_sach_ip.xlsx is in the application folder.**

2. **Run the application using the command:**

```bash
    python pingip.py
```
3. **View live results on the Console screen.**

4. **If you update the Excel file, simply press R to refresh and scan again.**

## 🏗 Build to Executable (.exe)
*If you want to create a standalone .exe file for computers without Python installed:*
1. **Install PyInstaller:**
```bash
    pip install pyinstaller
```
2. **Run the build command:**
``` bash
    python -m PyInstaller --onefile pingip.py
```
3. **After completion, find your executable in the folder: dist/pingip.exe.**
## 🤝 Contributing
*Any contributions or bug reports are welcome! Please open an Issue or create a Pull Request. Feedback from the community is highly appreciated!*

**⭐ If this project helped you, please give it a Star on GitHub!**