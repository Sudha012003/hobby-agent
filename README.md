# 🎯 Hobby Extraction Agent

An AI-powered REST API that extracts hobbies and personal interests from any person — fictional or real celebrity — using a dual-source MCP (Model Context Protocol) architecture powered by **Groq's LLaMA 3.3 70B**.

---

## 🧠 How It Works

The agent follows a 3-step resolution pipeline for every request:

```
POST /extract-hobbies  { "name": "Elon Musk" }
         │
         ▼
  ┌─────────────────────┐
  │  Step 1: Local MCP  │  ── Is this a known fictional person?
  └─────────────────────┘
         │ No match
         ▼
  ┌──────────────────────┐
  │  Step 2: Browser MCP │  ── Search Wikipedia, filter hobby keywords
  └──────────────────────┘
         │ No match
         ▼
  ┌──────────────────────┐
  │  Step 3: Not Found   │  ── Return friendly message
  └──────────────────────┘
         │
         ▼
  LLaMA 3.3 70B (via Groq) ── Extract hobbies → JSON array
```

**Local MCP** (`mcps/local_mcp.py`) — Holds a local registry of fictional persons with profile data from LinkedIn, Instagram, resume, and portfolio sources.

**Browser MCP** (`mcps/browser_mcp.py`) — Searches Wikipedia, scrapes the page, and filters sentences using hobby-related keywords (travel, music, fitness, gaming, etc.).

**LLM Client** (`llm_client.py`) — Sends filtered context to `llama-3.3-70b-versatile` via Groq API with a strict prompt to return only a clean JSON array of hobbies.

---

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- A [Groq API key](https://console.groq.com/)

### 1. Clone the repo

```bash
git clone https://github.com/Sudha012003/hobby-agent.git
cd hobby-agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up environment

```bash
# Create a .env file in the project root
echo "GROQ_API_KEY=your_groq_api_key_here" > .env
```

### 4. Run the server

```bash
python app.py
```

The server starts at `http://0.0.0.0:8000`
Interactive API docs at `http://localhost:8000/docs`

---

## 📡 API Reference

### `POST /extract-hobbies`

Extracts hobbies and interests for a given person.

**Request Body**

```json
{
  "name": "string"
}
```

**Response — Success**

```json
{
  "name": "Elon Musk",
  "hobbies_interests": [
    "Rocket engineering",
    "Gaming",
    "Science fiction reading",
    "Fitness"
  ]
}
```

**Response — Not Found**

```json
{
  "message": "'Unknown Person' is not a fictional or celebrity person."
}
```

**Example cURL**

```bash
curl -X POST http://localhost:8000/extract-hobbies \
  -H "Content-Type: application/json" \
  -d '{"name": "Cristiano Ronaldo"}'
```

**Example with a fictional person (local)**

```bash
curl -X POST http://localhost:8000/extract-hobbies \
  -H "Content-Type: application/json" \
  -d '{"name": "Sudha"}'
```

---

## 🗂️ Project Structure

```
hobby-agent/
├── app.py                  # FastAPI app + /extract-hobbies endpoint
├── llm_client.py           # Groq LLaMA integration + hobby extraction prompt
├── mcps/
│   ├── local_mcp.py        # Local fictional person registry
│   └── browser_mcp.py      # Wikipedia scraper + keyword filter
├── requirements.txt        # Python dependencies
├── .env                    # API keys (not committed)
└── infra/                  # Terraform infrastructure (AWS EC2)
    ├── main.tf
    ├── variables.tf
    ├── outputs.tf
    ├── provider.tf
    ├── userdata.sh
    └── .gitignore
```

---

## ☁️ Infrastructure (AWS EC2 via Terraform)

The `infra/` folder contains Terraform configuration to deploy this agent on AWS.

**What it provisions:**
- EC2 instance (`t2.micro`, `us-east-1`, Ubuntu)
- Security group with ports `22` (SSH) and `8000` (FastAPI) open
- RSA 4096-bit SSH key pair (auto-generated)
- IAM role with SSM access for session management
- User data script that clones the repo, installs dependencies, and starts the server

### Deploy to AWS

```bash
cd infra

# Initialize Terraform
terraform init

# Preview the plan
terraform plan -var="groq_api_key=your_key_here"

# Apply
terraform apply -var="groq_api_key=your_key_here"
```

**Outputs after apply:**

| Output | Description |
|---|---|
| `public_ip` | EC2 instance public IP |
| `backend_url` | API base URL |
| `docs_url` | Swagger UI URL |
| `ssh_command` | Ready-to-use SSH command |

### Destroy infrastructure

```bash
terraform destroy -var="groq_api_key=your_key_here"
```

> ⚠️ The `.pem` key file, `.tfstate` files, and `.terraform/` directory are excluded from git via `infra/.gitignore`. Keep your `.pem` file safe — it's generated locally and cannot be recovered.

---

## 🧩 Tech Stack

| Layer | Technology |
|---|---|
| API Framework | FastAPI |
| LLM | LLaMA 3.3 70B (via Groq) |
| Web Scraping | BeautifulSoup4 + Requests |
| Server | Uvicorn |
| Infrastructure | Terraform + AWS EC2 |

---

## 📦 Dependencies

```
fastapi
uvicorn
groq
python-dotenv
requests
beautifulsoup4
```

---

## 🔒 Security Notes

- Never commit your `.env` file or `GROQ_API_KEY`
- The `.pem` SSH key is auto-excluded from git via `infra/.gitignore`
- Terraform state files (`*.tfstate`) are excluded — consider using an S3 remote backend for team use
- The security group currently allows `0.0.0.0/0` on port 8000 — restrict this to known IPs in production

---

## 🛠️ Extending the Agent

**Add more fictional persons** — Edit `mcps/local_mcp.py` and add entries to the `persons` dict.

**Add more hobby keywords** — Edit the `keywords` list in `mcps/browser_mcp.py` to improve Wikipedia filtering.

**Swap the LLM** — Replace the Groq client in `llm_client.py` with any OpenAI-compatible API.

---

## 👤 Author

**Sudha** — [GitHub](https://github.com/Sudha012003)
