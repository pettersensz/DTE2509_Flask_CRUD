from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

# Configure MySQL connection
db_config = {
    'user': 'crud_user',
    'password': 'Passw0rd', ## Obviously not for production use!
    'host': '127.0.0.1',
    'database': 'maskinutleie'
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/read')
def read():
    rental_db = mysql.connector.connect(**db_config) ## Two stars unpack keyword arguments from dictionary
    db_cursor = rental_db.cursor()
    db_cursor.execute("SELECT * FROM kunde")
    customer_entries = db_cursor.fetchall() ## Fetch all results
    column_names = [column[0] for column in db_cursor.description]
    db_cursor.close()
    rental_db.close()
    ##print(customer_entries) ## Print to console for debugging purposes

    return render_template('read.html', customer_entries=customer_entries, column_names=column_names)

if __name__ == '__main__':
    app.run(debug=True)