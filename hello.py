from flask import Flask, render_template

# create a flask instance

app = Flask(__name__)

# create a route

@app.route('/')

#def index():
#    return "<h1>Hello World!</h1>"

# I can use | followed by these words to change things on the page

# capitalize - what is says
# upper - changes all to uppercase
# lower - changes all to lowercase
# title - capitalise first letter in every word
# trim - remove trailing spaces
# striptags - Removes all html tags completely
# safe - Stops jinja striping out html tags, while printing them to the screen.This  default is a security thing.

def index():
    first_name="Alan"
    return render_template("index.html", first_name=first_name)


@app.route('/user/<name>')


def user(name):
    return render_template("user.html", user_name=name)

# Custom error page

# Invalid url

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

# internal server error
@app.errorhandler(500)
def page_not_found(e):
    return render_template("500.html"), 500

