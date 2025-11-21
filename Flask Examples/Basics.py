# from flask import Flask
# flas=Flask(__name__)
# @flas.route("/")
# def home():
#     return "Hello"
# @flas.route("/about")
# def about():
#     return "about"
# @flas.route("/con")
# def contact():
#     name="vasudha"
#     return f" contact me i am {name} at 7888989"
# if __name__=="__main__":
#     flas.run(debug=True)
# from flask import Flask, render_template
# app = Flask(__name__)
# app.route("/")
# def home():
#     return render_template("index.html")
# @app.route("/about")
# def About():
#     return  render_template("About.html")
#
# if __name__ == "__main__":
#     app.run(debug=True)
# from flask import Flask,render_template
# app = Flask(__name__)
# @app.route("/")
# def home():
#     name="vasudha"
#     return render_template(template_name_or_list="index.html",n=name)
# @app.route("/student")
# def student():
#     name=["vasudha","albin","midhun","vinu"]
#     address=["thrissur","kochi","wayanad","kochi"]
#     total=[89,98,78,67]
#     details=zip([name,address,total])
#     return render_template(template_name_or_list="stud.html",n=name,d=details)
# if __name__=='__main__':
#     app.run(debug=True)
