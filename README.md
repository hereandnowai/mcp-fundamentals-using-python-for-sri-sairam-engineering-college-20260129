<div align="center">
  <img src="https://raw.githubusercontent.com/hereandnowai/images/refs/heads/main/logos/logo-of-here-and-now-ai.png" alt="Here and Now AI Logo" width="200">
  <h1 align="center">${\color{#FFDF00}MCP}$ ${\color{#004040}Fundamentals}$</h1>
  <h3 align="center"><i>"AI is Good"</i></h3>

  <p align="center">
    <img src="https://img.shields.io/badge/Python-3.10+-FFDF00?style=for-the-badge&logo=python&logoColor=004040" alt="Python">
    <img src="https://img.shields.io/badge/MCP-Protocol-FFDF00?style=for-the-badge&logo=protocol&logoColor=004040" alt="MCP">
    <img src="https://img.shields.io/badge/LangChain-Integration-004040?style=for-the-badge&logo=chainlink&logoColor=FFDF00" alt="LangChain">
    <img src="https://img.shields.io/badge/License-MIT-FFDF00?style=for-the-badge&logo=opensourceinitiative&logoColor=004040" alt="MIT License">
  </p>
</div>

---

## 🚀 Overview
Welcome to the **MCP Fundamentals** repository, specifically designed for **Sri Sairam Engineering College**. This project demonstrates the implementation of the **Model Context Protocol (MCP)** using Python, bridging the gap between Large Language Models and local data sources (like PDFs).

It features a distributed architecture where an MCP server handles document intelligence, and a client orchestrates high-speed inference via **Cerebras**.

## ✨ Key Features
- **Distributed Intelligence**: Separation of concerns between data retrieval (Server) and reasoning (Client).
- **Document RAG**: Integrated PDF processing using `pypdf` to provide context-aware answers.
- **Ultra-fast Inference**: Leverages `langchain-cerebras` for near-instant LLM responses.
- **Modular Design**: Easy-to-extend tools and session management.

## 🛠 Tech Stack
| Component | Technology |
| :--- | :--- |
| **Language** | Python 3.10+ |
| **Protocol** | Model Context Protocol (MCP) |
| **LLM Orchestration** | LangChain / Cerebras |
| **PDF Extraction** | PyPDF |
| **Environment** | Dotenv |

## 📦 Getting Started

### Prerequisites
- Python installed
- Cerebras API Key (saved in `.env`)

### Installation
```bash
# Clone the repository
git clone https://github.com/hereandnowai/mcp-fundamentals-using-python-for-sri-sairam-engineering-college-20260129.git

# Install dependencies
pip install -r requirements.txt
```

### Running the Project

<details>
<summary><b>1. Start the MCP Server</b></summary>
The server exposes the `ask_pdf` tool.
```bash
python mcp-server/main.py
```
</details>

<details>
<summary><b>2. Run the MCP Client</b></summary>
Connects to the server and handles user queries.
```bash
python mcp-client/main.py
```
</details>

<details>
<summary><b>3. Standalone Chatbot</b></summary>
A simple direct LLM interface.
```bash
python chatbot.py
```
</details>

---

<div align="center">
  <p>
    <a href="https://linkedin.com/company/hereandnowai"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
    <a href="https://instagram.com/hereandnowai"><img src="https://img.shields.io/badge/Instagram-E4405F?style=flat&logo=instagram&logoColor=white" alt="Instagram"></a>
    <a href="https://github.com/hereandnowai"><img src="https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white" alt="GitHub"></a>
    <a href="https://x.com/hereandnowai"><img src="https://img.shields.io/badge/X-000000?style=flat&logo=x&logoColor=white" alt="X"></a>
    <a href="https://youtube.com/@hereandnowai"><img src="https://img.shields.io/badge/YouTube-FF0000?style=flat&logo=youtube&logoColor=white" alt="YouTube"></a>
  </p>

  <p><b>Website:</b> <a href="https://hereandnowai.com">https://hereandnowai.com</a> | <b>Email:</b> info@hereandnowai.com | <b>Contact:</b> +91 996 296 1000</p>
  <p>© 2026 <b>Here and Now AI</b>. Developed with Vibe Coding principles.</p>
</div>
