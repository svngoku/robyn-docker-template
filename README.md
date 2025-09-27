# Robyn with Docker 🐳🦀
<a href="https://github.com/sponsors/mattmajestic"><img src="https://img.shields.io/badge/Sponsor-GitHub-black?style=for-the-badge&logo=github" alt="Sponsor me on GitHub"></a>

| Platform | Setup | Link |
| -------- | ----- | ---- |
| Render 🐳 | Docker | [Visit Site](https://robyn-docker.onrender.com/) |

Welcome to robyn-docker, a project showcasing the power of Robyn, a Rust-based asynchronous web framework, through Python. This project demonstrates how to containerize a Robyn application using Docker, making deployment smooth and scalable across any environment.

Robyn brings together Rust's performance and safety with Python's simplicity and flexibility, offering an excellent choice for building high-performance web applications.

## 🚀 Getting Started

To get started with robyn-docker, you'll need to have Python, [uv](https://docs.astral.sh/uv/), and Docker installed on your machine. The following instructions will guide you through setting up a basic Robyn project and containerizing it with Docker.

### Prerequisites

1. **Install uv** (recommended Python package manager):
   ```bash
   # macOS and Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   
   # or via Homebrew (macOS)
   brew install uv
   
   # or via pip
   pip install uv
   ```

2. **Install Docker**: [Get Docker](https://docs.docker.com/get-docker/)

### Local Development Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd robyn-docker
   ```

2. **Install dependencies with uv**:
   ```bash
   # Create virtual environment and install dependencies
   uv sync
   
   # Activate the virtual environment
   source .venv/bin/activate  # Linux/macOS
   # or
   .venv\Scripts\activate     # Windows
   ```

3. **Run the application locally**:
   ```bash
   # With uv (automatically uses virtual environment)
   uv run python app.py
   
   # Or if virtual environment is activated
   python app.py
   ```

4. **Visit your application**: Open [http://localhost:8080](http://localhost:8080) in your browser

### Docker Setup

1. **Build the Docker image**:
   ```bash
   docker build -t robyn-docker .
   ```

2. **Run the container**:
   ```bash
   docker run -p 8080:8080 robyn-docker
   ```

3. **Visit your containerized app**: Open [http://localhost:8080](http://localhost:8080) in your browser

### Creating a New Robyn Project with uv

To create a new Robyn project from scratch using uv:

```bash
# Create a new project
uv init my-robyn-app
cd my-robyn-app

# Add robyn as a dependency
uv add robyn

# Create your app.py file
echo 'from robyn import Robyn

app = Robyn(__file__)

@app.get("/")
def index():
    return "Hello from Robyn! 🦀"

if __name__ == "__main__":
    app.start(host="0.0.0.0", port=8080)' > app.py

# Run your application
uv run python app.py
```

Alternatively, you can still use the Robyn CLI (after installing robyn):
```bash
uv add robyn
uv run python -m robyn --create
? Directory Path: .
? Need Docker? (Y/N) Y
? Please select project type (Mongo/Postgres/Sqlalchemy/Prisma):
❯ No DB
  Sqlite
  Postgres
  MongoDB
  SqlAlchemy
  Prisma
```

## 📦 Why uv?

[uv](https://docs.astral.sh/uv/) is a fast Python package and project manager written in Rust that offers:

- ⚡ **10-100x faster** than pip
- 🔒 **Reliable dependency resolution** with lock files
- 🎯 **Project management** with virtual environments
- 🔄 **Cross-platform compatibility**
- 📁 **Modern Python packaging** standards

## 🛠️ Development Commands

```bash
# Install dependencies
uv sync

# Add a new dependency
uv add <package-name>

# Add a development dependency
uv add --dev <package-name>

# Run the application
uv run python app.py

# Run with specific Python version
uv run --python 3.13 python app.py

# Build for production
docker build -t robyn-docker .
```

## 📚 Additional Resources

- [Robyn Documentation](https://robyn.tech/documentation/example_app)
- [uv Documentation](https://docs.astral.sh/uv/)
- [Docker Documentation](https://docs.docker.com/)

---

*Built with ❤️ using Robyn (🦀 Rust + 🐍 Python) and uv*
