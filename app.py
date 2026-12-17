import socket
from datetime import datetime, timezone
from flask import Flask

app = Flask(__name__)


@app.get("/")
def home():
    hostname = socket.gethostname()
    utc_time = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>Cloud Deployment Demo</title>
      <style>
        * {{
          box-sizing: border-box;
          margin: 0;
          padding: 0;
        }}
        body {{
          font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
          background: radial-gradient(circle at top, #1b2a4a 0%, #0b1120 60%);
          color: #f1f5f9;
          min-height: 100vh;
          display: flex;
          flex-direction: column;
        }}
        header {{
          display: flex;
          justify-content: space-between;
          align-items: center;
          padding: 1.25rem 2rem;
          max-width: 1100px;
          width: 100%;
          margin: 0 auto;
        }}
        .brand {{
          font-weight: 700;
          font-size: 1.1rem;
          letter-spacing: 0.03em;
          color: #38bdf8;
        }}
        nav a {{
          color: #cbd5e1;
          text-decoration: none;
          margin-left: 1.5rem;
          font-size: 0.95rem;
          transition: color 0.2s;
        }}
        nav a:hover {{
          color: #38bdf8;
        }}
        main {{
          flex: 1;
          display: flex;
          flex-direction: column;
          justify-content: center;
          align-items: center;
          text-align: center;
          padding: 3rem 1.5rem;
          max-width: 960px;
          margin: 0 auto;
        }}
        .badge {{
          display: inline-flex;
          align-items: center;
          gap: 0.5rem;
          background: rgba(34, 197, 94, 0.12);
          border: 1px solid rgba(34, 197, 94, 0.4);
          color: #86efac;
          padding: 0.35rem 0.9rem;
          border-radius: 999px;
          font-size: 0.85rem;
          margin-bottom: 1.5rem;
        }}
        .dot {{
          width: 8px;
          height: 8px;
          border-radius: 50%;
          background: #22c55e;
        }}
        h1 {{
          font-size: clamp(2rem, 5vw, 3.4rem);
          line-height: 1.15;
          margin-bottom: 1rem;
          background: linear-gradient(90deg, #f8fafc, #7dd3fc);
          -webkit-background-clip: text;
          -webkit-text-fill-color: transparent;
        }}
        p.subtitle {{
          font-size: 1.1rem;
          color: #94a3b8;
          max-width: 600px;
          line-height: 1.6;
          margin-bottom: 2.25rem;
        }}
        .actions {{
          display: flex;
          gap: 1rem;
          flex-wrap: wrap;
          justify-content: center;
          margin-bottom: 3.5rem;
        }}
        .btn {{
          padding: 0.75rem 1.5rem;
          border-radius: 8px;
          font-weight: 600;
          font-size: 0.95rem;
          text-decoration: none;
          transition: transform 0.15s, opacity 0.15s;
        }}
        .btn:hover {{
          transform: translateY(-1px);
          opacity: 0.92;
        }}
        .btn-primary {{
          background: #38bdf8;
          color: #0b1120;
        }}
        .btn-secondary {{
          border: 1px solid #334155;
          color: #e2e8f0;
          background: rgba(15, 23, 42, 0.6);
        }}
        .grid {{
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
          gap: 1.25rem;
          width: 100%;
          text-align: left;
        }}
        .card {{
          background: rgba(15, 23, 42, 0.75);
          border: 1px solid #1e293b;
          border-radius: 12px;
          padding: 1.25rem;
        }}
        .card h3 {{
          font-size: 0.95rem;
          color: #e2e8f0;
          margin-bottom: 0.4rem;
        }}
        .card p {{
          font-size: 0.88rem;
          color: #94a3b8;
          line-height: 1.5;
          word-break: break-all;
        }}
        footer {{
          text-align: center;
          padding: 1.5rem;
          font-size: 0.85rem;
          color: #64748b;
          border-top: 1px solid #1e293b;
        }}
      </style>
    </head>
    <body>
      <header>
        <div class="brand">DemoApp</div>
        <nav>
          <a href="#features">Stack</a>
          <a href="/health">Health Check</a>
        </nav>
      </header>

      <main>
        <div class="badge">
          <span class="dot"></span>
          Live on EC2 via Docker
        </div>
        <h1>Automated CI/CD Deployment Works</h1>
        <p class="subtitle">
          This Flask application was built into a Docker image, shipped through GitHub Actions,
          and is serving traffic on AWS EC2.
        </p>
        <div class="actions">
          <a class="btn btn-primary" href="/health">Check /health Endpoint</a>
          <a class="btn btn-secondary" href="#features">View Runtime Info</a>
        </div>

        <section class="grid" id="features">
          <div class="card">
            <h3>Container Host</h3>
            <p>{hostname}</p>
          </div>
          <div class="card">
            <h3>CI/CD Pipeline</h3>
            <p>GitHub Actions &rarr; Docker Hub &rarr; EC2</p>
          </div>
          <div class="card">
            <h3>Server Time</h3>
            <p>{utc_time}</p>
          </div>
        </section>
      </main>

      <footer>
        Flask &bull; Docker &bull; GitHub Actions &bull; AWS EC2
      </footer>
    </body>
    </html>
    """


@app.get("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)