# PW-mini-project-3.

A containerized Python application (`app.py`) configured for reproducible deployment and automated environment setup using **Docker**, **Docker Compose**, and shell scripting.

---

## 📂 Repository Structure

| File | Description |
| :--- | :--- |
| **`app.py`** | Main Python application entry point and core logic. |
| **`Dockerfile`** | Instructions for building the Docker container image for the application. |
| **`docker-compose.yml`** | Multi-container orchestration configuration for building, networking, and running services. |
| **`requirements.txt`** | Python package dependencies required to run `app.py`. |
| **`setup.sh`** | Automated shell script for environment initialization and setup. |
| **`setup-sh-explained.txt`** | Detailed documentation and line-by-line explanation of `setup.sh`. |
| **`.gitignore`** | Specifies untracked files, virtual environments, and cache artifacts ignored by Git. |

---

## 🛠️ Technologies Used

* **Language:** Python 3.x
* **Containerization:** Docker & Docker Compose
* **Scripting:** Bash / Shell (`setup.sh`)

---

## 🚀 Getting Started

### Option 1: Run with Docker Compose (Recommended)

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd PW-mini-project-3
   ```

2. **Build and start the container:**
   ```bash
   docker-compose up --build
   ```

---

### Option 2: Run Locally (Without Docker)

1. **Clone the repository:**
   ```bash
   git clone [https://github.com](https://github.com/adhil-pc/PW-mini-project-3)
   cd PW-mini-project-3
   ```

2. **Set up a virtual environment & install dependencies:**
   ```bash
   python -m venv venv
   # Activate on Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   # Activate on Linux/macOS:
   # source venv/bin/activate

   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

---

## 📜 Setup Script Reference

For automated setup instructions on Unix-based environments, review **`setup-sh-explained.txt`** before executing **`setup.sh`**:
```bash
chmod +x setup.sh
./setup.sh
```
