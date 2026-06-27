from flask import Flask, render_template, request, redirect, url_for 
from pymongo import MongoClient 

app = Flask(__name__) 

# MongoDB Atlas Connection 

client = MongoClient("mongodb+srv://admin:admin123@cluster0.tybonjq.mongodb.net/?appName=Cluster0") 

db = client["studentDB"] 
collection = db["students"] 

# Home Route 

@app.route('/') 
def home(): 
    return render_template('form.html') 

# Form Submission Route 

@app.route('/submit', methods=['POST']) 
def submit(): 
    try: 
        name = request.form['name'] 
        email = request.form['email'] 
        data = { 
            "name": name, 
            "email": email 
        } 
        
        # Insert into MongoDB Atlas 
        collection.insert_one(data) 
        
        # Redirect after successful submission 
        return redirect(url_for('success')) 
    
    except Exception as e: 
        
        # Show error on same page 
        return render_template('form.html', error=str(e)) 
    
# Success Page 
@app.route('/success') 
def success(): 
    return render_template('success.html') 

if __name__ == '__main__': 
    app.run(debug=True)