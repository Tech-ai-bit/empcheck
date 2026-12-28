from flask import Flask

app = Flask(__name__)

@app.get("/")
def getname():
    return "Thomas", 200

if __name__ =="__main__":
    app.run(debug=True)
