from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory "database"
contacts = []
contact_id_counter = 1

@app.route('/')
def home():
    return render_template("index.html", contacts=contacts)

# Add contact
@app.route('/add', methods=['GET', 'POST'])
def add_contact():
    global contact_id_counter
    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        email = request.form['email']

        contact = {
            "id": contact_id_counter,
            "name": name,
            "phone": phone,
            "email": email
        }
        contacts.append(contact)
        contact_id_counter += 1
        return redirect(url_for('home'))
    return render_template("add.html")

# Update contact
@app.route('/update/<int:contact_id>', methods=['GET', 'POST'])
def update_contact(contact_id):
    contact = next((c for c in contacts if c["id"] == contact_id), None)
    if not contact:
        return "Contact not found", 404
    
    if request.method == 'POST':
        contact["name"] = request.form['name']
        contact["phone"] = request.form['phone']
        contact["email"] = request.form['email']
        return redirect(url_for('home'))
    
    return render_template("update.html", contact=contact)

# Delete contact
@app.route('/delete/<int:contact_id>')
def delete_contact(contact_id):
    global contacts
    contacts = [c for c in contacts if c["id"] != contact_id]
    return redirect(url_for('home'))


if __name__ == "__main__":
    app.run(debug=True)
