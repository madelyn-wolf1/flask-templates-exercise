## Madelyn Wolf
## IFT 401
## Student ID: 1214869890
## February 8th, 2026

from flask import Flask, render_template, request

app = Flask(__name__)

#defined routes for home, about and contact

@app.route('/')
def home():
    return render_template('home.html', page_title='Home')

@app.route('/about')
def about():
    return render_template('about.html', page_title='About')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    submitted = False
    name = ''
    email = ''

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        submitted = True

    return render_template('contact.html', page_title='Contact', submitted=submitted, name=name, email=email)

if __name__ == '__main__':
    app.run(debug=True)