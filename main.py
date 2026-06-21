# Import the core Flask class and functions for rendering templates, redirecting, and building URLs.
from flask import Flask, render_template, redirect, url_for
# Import Bootstrap5 helper to easily integrate Bootstrap 5 stylesheets and components into Jinja templates.
from flask_bootstrap import Bootstrap5
# Import FlaskForm from Flask-WTF to create forms with built-in CSRF (Cross-Site Request Forgery) protection.
from flask_wtf import FlaskForm
# Import the specific input field classes from wtforms: StringField for text inputs, SelectField for dropdowns.
from wtforms import StringField, SubmitField, SelectField
# Import standard validators from wtforms to ensure fields are filled out and contain valid web URLs.
from wtforms.validators import DataRequired, URL
# Import Python's built-in csv module to parse, clean, and write comma-separated value database files safely.
import csv

# Instantiate the main Flask application object, passing the name of the current application module.
app = Flask(__name__)
# Configure a secure secret key used to sign session cookies and validate WTForms CSRF security tokens.
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
# Initialize the Bootstrap5 extension to make its template macros and styles available within the Flask app.
Bootstrap5(app)


# Define a form class structure mapping to our HTML form input fields using Flask-WTF and WTForms fields.
class CafeForm(FlaskForm):
    # Text input field for the name of the cafe, validated to ensure it is not left empty by the user.
    cafe = StringField('Cafe name', validators=[DataRequired()])
    # Text input field for the Google Maps URL location, validated to be non-empty and a properly formatted URL.
    location = StringField("Cafe Location on Google Maps (URL)", validators=[DataRequired(), URL()])
    # Text input field for opening hours (e.g., 8AM), validated to ensure the field has input data.
    open = StringField("Opening Time e.g. 8AM", validators=[DataRequired()])
    # Text input field for closing hours (e.g., 5:30PM), validated to ensure the field has input data.
    close = StringField("Closing Time e.g. 5:30PM", validators=[DataRequired()])
    # Dropdown selector for rating the coffee quality, offering 1 to 5 emoji choices, validated as required.
    coffee_rating = SelectField("Coffee Rating", choices=["☕️", "☕☕", "☕☕☕", "☕☕☕☕", "☕☕☕☕☕"], validators=[DataRequired()])
    # Dropdown selector for wifi quality rating, offering no wifi ('✘') up to 5 flexed arm emojis.
    wifi_rating = SelectField("Wifi Strength Rating", choices=["✘", "💪", "💪💪", "💪💪💪", "💪💪💪💪", "💪💪💪💪💪"], validators=[DataRequired()])
    # Dropdown selector for power plug availability, offering no plugs ('✘') up to 5 electrical plug emojis.
    power_rating = SelectField("Power Socket Availability", choices=["✘", "🔌", "🔌🔌", "🔌🔌🔌", "🔌🔌🔌🔌", "🔌🔌🔌🔌🔌"], validators=[DataRequired()])
    # Action submit button that submits the form inputs to the backend for server-side processing and validation.
    submit = SubmitField('Submit')


# Register a route handler for the root home page path (e.g., '/'), routing requests to the home function.
@app.route("/")
def home():
    # Render and return the HTML layout structure defined inside the index.html template file.
    return render_template("index.html")


# Register a route handler for adding a cafe (supports both GET requests to view, and POST to submit).
@app.route('/add', methods=["GET", "POST"])
def add_cafe():
    # Instantiate the form class structure to generate the fields and capture submission parameters.
    form = CafeForm()
    # Check if the HTTP request is a POST submission and all input fields pass their designated validation rules.
    if form.validate_on_submit():
        # Check if the CSV database file exists and check if it ends with a newline character.
        # This prevents the newly appended row from merging onto the end of the last line if it lacks a trailing newline.
        needs_newline = False
        # Try to open the database file in read mode to check its trailing characters.
        try:
            with open("cafe-data.csv", mode="r", encoding='utf-8') as read_file:
                content = read_file.read()
                # If the file has contents and does not end with a newline, set needs_newline to True.
                needs_newline = len(content) > 0 and not content.endswith('\n')
        # Catch FileNotFoundError in case the file does not exist yet.
        except FileNotFoundError:
            pass

        # Open the CSV database file in append mode ('a') with UTF-8 encoding and standard universal newlines.
        with open("cafe-data.csv", mode="a", encoding='utf-8', newline='') as csv_file:
            # If the database lacks a trailing newline, append one manually before writing the new record.
            if needs_newline:
                csv_file.write('\n')
            # Create a CSV writer object configured to write records with comma separation.
            csv_writer = csv.writer(csv_file, delimiter=',')
            # Write a clean, comma-delimited row containing our sanitised form inputs to prevent corruption.
            csv_writer.writerow([
                form.cafe.data,
                form.location.data,
                form.open.data,
                form.close.data,
                form.coffee_rating.data,
                form.wifi_rating.data,
                form.power_rating.data
            ])
        # After successfully appending the new cafe data, redirect the client browser to the '/cafes' page.
        return redirect(url_for('cafes'))
    # If the form did not validate (or for standard GET requests), render the add.html template with the form.
    return render_template('add.html', form=form)


# Register a route handler for displaying the cafe listings table at the '/cafes' URL endpoint.
@app.route('/cafes')
def cafes():
    # Open the cafe database CSV file in read mode ('r') using UTF-8 text encoding.
    with open('cafe-data.csv', newline='', encoding='utf-8') as csv_file:
        # Create a CSV reader object to read from the file stream separating entries by commas.
        csv_data = csv.reader(csv_file, delimiter=',')
        # Initialise an empty list array to accumulate sanitized table rows from the database.
        list_of_rows = []
        # Iterate through each row list parsed out of the database by the csv reader.
        for row in csv_data:
            # Clean and strip any excess whitespace from each column value before inserting the row.
            list_of_rows.append([item.strip() for item in row])
    # Extract the header labels from the first row of data, if the list is not empty.
    headers = list_of_rows[0] if list_of_rows else []
    # Extract all cafe listing records (everything following the header row) if available.
    cafes_list = list_of_rows[1:] if len(list_of_rows) > 1 else []
    # Render the cafes.html listing page, passing the extracted headers and cafe rows to the context.
    return render_template('cafes.html', headers=headers, cafes=cafes_list)


# Check if the execution context is the main entry point execution script instead of an imported module.
if __name__ == '__main__':
    # Start the local development web server, enabling debugging reloaders and running on port 5002.
    app.run(debug=True, port=5002)
