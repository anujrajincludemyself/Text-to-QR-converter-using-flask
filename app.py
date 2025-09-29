from flask import Flask, render_template, request, send_file
from qrcode import QRCode

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        text = request.form['text']
        qr = QRCode()
        qr.add_data(text)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        img.save('.png')
        return send_file('.png',mimetype = 'image/png')
    return render_template('home.html')


if __name__ == "__main__" :
 app.run(debug=True)


       
