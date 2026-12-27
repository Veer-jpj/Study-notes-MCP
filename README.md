# 📚 Study Notes MCP

> Your notes shouldn't just sit there. They should quiz you back.

An MCP server built with **FastMCP** that turns Claude Desktop into a personal study partner.

## ✨ What it does

- 📝 **Saves** your study notes
- ❓ **Quizzes** you on them
- 🎯 **Tracks** your weak topics, so you know what to revise

## 🔁 How it works

```mermaid
flowchart TD
    A[Save notes] --> B[Take a quiz]
    B --> C[Record mistakes]
    C --> D[Revise weak topics]
    D --> B
```


## 🚀 Setup

1. Clone this repo and open the folder.
2. Create a virtual environment and install FastMCP:

   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. In Claude Desktop, go to **Settings → Developer → Edit Config** and add:

   ```json
   {
     "mcpServers": {
       "study-notes": {
         "command": "C:\\path\\to\\.venv\\Scripts\\python.exe",
         "args": ["C:\\path\\to\\server.py"]
       }
     }
   }
   ```

4. Quit Claude Desktop fully and open it again.

## 💬 Try saying

- "Save this note: ..."
- "Quiz me on my notes."
- "What are my weak topics?"

## 🛠️ Built with

Python · FastMCP · Claude Desktop

## 🌱 Next up

- Spaced revision: remind me what to revise today
