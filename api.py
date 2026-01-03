from flask import Flask, request, jsonify, redirect
import sqlite3
import json

con=sqlite3.connect("student_form.db", check_same_thread=False)
cur=con.cursor()
cur.execute("""
            create table if not exists students(
                name Text,
                gender Text,
                dob Date,
                college Text,
                languageKnown Text,
                laptop Text
            )
            """)

app= Flask(__name__)

@app.route("/", methods=["get"])
def home():
    return redirect("http://localhost:8501/")

@app.route("/getData", methods=["post"])
def getData():
    data = request.get_json()
    name=data.get("name")
    gender= data.get("gender")
    dob=data.get("dob")
    college=data.get("college")
    langknown=data["langknown"]
    lang=json.dumps(langknown)
    havelap =data.get("havelap")
    
    cur.execute("""
                insert into students(name,gender,dob,college,languageKnown,laptop) values(?,?,?,?,?,?)""",
                (name,gender,dob,college,lang,havelap))
    con.commit()
    print("inserted successfully")
    
    return jsonify({
        "status":f"success", 
        "msg":f"Submitted Successfully"
    })

cur.execute("SELECT * FROM students")
rows = cur.fetchall()

for row in rows:
    print(row)
      
if __name__=="__main__":
    app.run(debug=True)