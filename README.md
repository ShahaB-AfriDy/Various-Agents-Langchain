## 🧠 ShahaB-AfriDy – Multi-Agent AI Toolkit

This repository contains a collection of intelligent agents built to perform real-world tasks using **Python**, **APIs**, and **automation frameworks**.
Each agent focuses on a specific domain such as finance, weather, data analysis, and unit conversion — allowing easy experimentation, integration, and scalability.

---

### 🚀 Project Overview

The **ShahaB-AfriDy Multi-Agent System** is designed to demonstrate how specialized AI or automation agents can be developed to handle domain-specific tasks efficiently.
It serves as a practical example for building modular, reusable, and API-driven components.

---

### 🧩 Included Agents

| Agent Name                      | Description                                                                      |
| ------------------------------- | -------------------------------------------------------------------------------- |
| 💱 **Currency Converter Agent** | Converts between international currencies using live exchange rates.             |
| 🧮 **Unit Converter Agent**     | Converts measurement units (length, weight, temperature, etc.).                  |
| 🌦️ **Weather Reporter Agent**  | Fetches real-time weather data using open weather APIs.                          |
| 📈 **Stock Market Agent**       | Retrieves and analyzes stock market trends, prices, and forecasts.               |
| 🧠 **DataBase Analysis Agent**  | Performs basic data analysis, querying, and reporting from structured databases. |
| 🔍 **Web Search Agent**         | Automates Google or web queries and summarizes results.                          |
| 🧪 **Testing API Stocks**       | A sandbox script for validating stock-related API responses and endpoints.       |

---

### ⚙️ Installation & Setup

#### 1️⃣ Clone the repository:

```bash
git clone https://github.com/ShahaB-AfriDy/ShahaB-AfriDy.git
cd ShahaB-AfriDy
```

#### 2️⃣ Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # for macOS/Linux
venv\Scripts\activate      # for Windows
```

#### 3️⃣ Install dependencies:

```bash
pip install -r requirements.txt
```

#### 4️⃣ Add your environment variables:

Create a `.env` file in the root directory:

```bash
API_KEY=your_api_key_here
HF_TOKEN=your_huggingface_token_here
```

---

### 🧰 Usage

Run any agent directly:

```bash
python Currency_Converter_Agent.py
```

or import agents as modules in your own applications.

---

### 🧑‍💻 Project Structure

```
📦 ShahaB-AfriDy
 ┣ 💱 Currency Converter Agent/
 ┣ 🧮 Unit Converter Agent/
 ┣ 🌦️ Weather Reporter Agent/
 ┣ 📈 Stock Market Agent/
 ┣ 🧠 DataBase Analysis Agent/
 ┣ 🔍 Web Search Agent/
 ┣ 🧪 Testing API Stocks/
 ┣ 📄 .gitignore
 ┗ 📘 README.md
```

---

### 🌟 Key Features

* Modular design – Each agent can run independently.
* API integration – Fetches live, real-world data.
* Easy to extend – Add new agents with minimal setup.
* Environment variable protection – Secrets handled via `.env`.

---

### 🧑‍🎓 Author

**👤 Shahab Afridy**
💻 AI & Automation Developer
📧 [shahabafridiy@gmail.com](mailto:shahabafridiy@gmail.com)
🌐 GitHub: [ShahaB-AfriDy](https://github.com/ShahaB-AfriDy)

---
