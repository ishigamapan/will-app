from flask import Flask, render_template, request, send_file
from weasyprint import HTML
import io
from waitress import serve

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    testator = request.form['testator']  # 遺言者
    heirs = request.form.getlist('heir[]')  # 相続人
    items = request.form.getlist('item[]')  # 品目
    receivers = request.form.getlist('receiver[]')  # 受取人

    inheritance = list(zip(items, receivers))

    html = render_template(
        'will_template.html',
        testator=testator,
        heirs=heirs,
        inheritance=inheritance
    )

    pdf_io = io.BytesIO()
    HTML(string=html).write_pdf(pdf_io)
    pdf_io.seek(0)

    return send_file(
        pdf_io,
        mimetype='application/pdf',
        as_attachment=True,
        download_name='遺言書.pdf'
    )

if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=5000)
