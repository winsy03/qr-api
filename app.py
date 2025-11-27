from flask import Flask, request, send_file
import qrcode, io

app = Flask(__name__)

@app.route("/qr", methods=["GET"])
def make_qr():
    txt = request.args.get("text", "hello")
    img = qrcode.make(txt)
    buf = io.BytesIO()
    img.save(buf, "PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
