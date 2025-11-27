from flask import Flask, render_template, request, send_file
import pdfkit
import os

app = Flask(__name__)

# Make sure output folder exists
if not os.path.exists("output"):
    os.makedirs("output")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    name = request.form['name']
    college = request.form['college']
    year = request.form['year']
    skills = request.form['skills']

    html = render_template(
        "resume_template.html",
        name=name,
        college=college,
        year=year,
        skills=skills
    )

    output_path = f"output/{name.replace(' ', '_')}_resume.pdf"

    pdfkit.from_string(html, output_path)

    return send_file(output_path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
