from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
@app.route('/summary')
def summary():
    return render_template('summary.html')

@app.route('/education')
def education():
    return render_template('education.html')

@app.route('/internship')
def internship():
    return render_template('internship.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')

@app.route('/skills')
def skills():
    return render_template('skills.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == "__main__":
    app.run(debug=True)
