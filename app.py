from flask import Flask

app = Flask(__name__)

# ---------------------------
# Routes
# ---------------------------

@app.route("/")
def home():
    """Homepage with instructions and example link."""
    return """
    <html>
    <head><title>Banner Generator</title></head>
    <body>
        <h2>Enter your banner text</h2>
        <p>Example: <a href='/banner/Hello'>Click here for Hello banner</a></p>
        <p>Or try with size: <a href='/banner/Welcome/h3'>Welcome (h3)</a></p>
    </body>
    </html>
    """

@app.route("/banner/<string:text>")
def banner(text):
    """Generate a banner with default size <h1>."""
    return f"""
    <html>
    <head><title>Banner</title></head>
    <body>
        <h1>{text}</h1>
        <p><a href='/'>Back to Home</a></p>
    </body>
    </html>
    """

@app.route("/banner/<string:text>/<string:size>")
def banner_with_size(text, size):
    """Generate banner with dynamic heading size (h1–h6)."""
    size = size.lower()
    if size not in ["h1", "h2", "h3", "h4", "h5", "h6"]:
        size = "h1"  # fallback to h1 if invalid
    return f"""
    <html>
    <head><title>Banner</title></head>
    <body>
        <{size}>{text}</{size}>
        <p><a href='/'>Back to Home</a></p>
    </body>
    </html>
    """

# ---------------------------
# Entrypoint
# ---------------------------
if __name__ == "__main__":
    app.run(debug=False)
