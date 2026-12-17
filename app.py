from flask import Flask

app = Flask(__name__)


def build_heart(message="WELCOME!"):
    heart = []
    for y in range(15, -15, -1):
        row = ""
        for x in range(-30, 30):
            formula = ((x * 0.04) ** 2 + (y * 0.1) ** 2 - 1) ** 3 - (x * 0.04) ** 2 * (y * 0.1) ** 3
            row += "*" if formula <= 0 else " "
        heart.append(row)

    mid_row = len(heart) // 2 - 2
    start_col = (len(heart[mid_row]) - len(message)) // 2
    heart[mid_row] = (
        heart[mid_row][:start_col]
        + message
        + heart[mid_row][start_col + len(message):]
    )
    return "\n".join(heart)


@app.get("/")
def home():
    art = build_heart("WELCOME!")
    return f"""
    <html>
      <body style="background:#111; display:flex; justify-content:center; align-items:center; height:100vh; margin:0;">
        <pre style="color:#ff4d4d; font-size:16px; line-height:1.1;">{art}</pre>
      </body>
    </html>
    """


@app.get("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)