from flask import Flask, render_template, request, url_for    #Flask: Used to create the web app.
                                                              #render_template: Loads HTML pages.
                                                              #request: Takes data from form (POST method).
                                                              #url_for: Helps link routes (not directly used here).
import joblib    #joblib: Used to load the trained ML model from a .pkl file.                                           

model = joblib.load('model_of_laptop.pkl')  #Loads your machine learning model that predicts laptop prices based on input features.
app = Flask(__name__)   #This creates the Flask app object so your website can run.

# Encodings based on your dataset (update if needed)
#These convert form text values (like "Intel", "4GB", "Yes") into numbers — because ML models only understand numbers.
#Every input from the form will be converted using these.
processor_gnrtn_dict={
    'windows':0, 'mac':1, 'dos':2}

processor_brand_dict = {
    'Intel': 0,
    'AMD': 1
}

processor_name_dict = {
    'Intel Core i3': 0,
    'Intel Core i5': 1,
    'Intel Core i7': 2,
    'Intel Core i9': 3,
    'AMD Ryzen 3': 4,
    'AMD Ryzen 5': 5,
    'AMD Ryzen 7': 6,
    'AMD Ryzen 9': 7
}

ram_type_dict={
    '4':0, '8':1
}

ram_gb_dict={
    '10th':0, '11th':1, 'Not Available':2
}

hdd_dict={
    '0 GB':0, '256 GB':1, '512':2, 
}

ssd_dict = {
    'No SSD': 0,
    '128GB': 1,
    '256GB': 2,
    '512GB': 3,
    '1TB': 4,
    '2TB': 5
}

os_bit_dict={
    '32-bit':0, '64-bit':1
}

os_dict = {
    'Windows': 0,
    'DOS': 1,
    'macOS': 2,
    'Linux': 3
}

weight_dict={
    '0 GB':0, '2 GB':1, '4 GB':2, '6 GB':3, '8 GB':4
}

graphic_card_dict = {
    'No': 0,
    '2GB': 1,
    '4GB': 2,
    '6GB': 3,
    '8GB': 4
}


touchscreen_dict = {
    'No': 0,
    'Yes': 1
}

msoffice_dict={
    'Yes':0, 'No':1
}

Number_of_Ratings_dict={
    '2 stars':0, '3 stars':1, '4 stars':2
}

Number_of_Reviewbrand_dict={
    '3':0, '65':1, '31':2
}

rating_dict={
    '34649':0, '38999':1
}

#When you visit the site root (/), it will show index.html
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/project', methods=['POST', 'GET'])  #This is the URL path. When someone visits http://localhost:5000/project (or submits a form to this URL), this route will handle the request.
                                                 #This tells Flask that this route accepts both:GET requests (when someone visits the URL in a browser),

                                                                                                 #POST requests (usually when a form is submitted).
def predict():
    if request.method == 'POST':  #Runs only if user submits the form.
        #Now we extract the input values and convert them using the encoding dictionaries:
        #request.form['key'] gets the value from the form input.
        #dict[value] converts it into number format.
        processor_gnrtn = processor_gnrtn_dict[request.form['processor_gnrtn']]
        processor_brand = processor_brand_dict[request.form['processor_brand']]
        processor_name = processor_name_dict[request.form['processor_name']]
        ram_type = ram_type_dict[request.form['ram_type']]
        ram_gb = int(request.form['ram_gb'])
        hdd = hdd_dict[request.form['hdd']]
        ssd = ssd_dict[request.form['ssd']]
        os_bit = os_bit_dict[request.form['os_bit']]
        os = os_dict[request.form['os']]
        weight = weight_dict[request.form['weight']]
        graphic_card_gb = graphic_card_dict[request.form['graphic_card_gb']]
        Touchscreen = touchscreen_dict[request.form['Touchscreen']]
        msoffice = msoffice_dict[request.form['msoffice']]
        Number_of_Ratings = Number_of_Ratings_dict[request.form['Number of Ratings']]
        Number_of_Reviewbrand = Number_of_Reviewbrand_dict[request.form['Number_of_Reviewbrand']]
        rating = rating_dict[request.form['rating']]






        # Final input list
        # All inputs are added to a list in the correct order expected by the model.
        lst = [[processor_brand, processor_name, processor_gnrtn, ram_type, ram_gb, hdd, ssd, os_bit, os, weight, graphic_card_gb, msoffice, Touchscreen, Number_of_Ratings, Number_of_Reviewbrand, rating]]
        pred = model.predict(lst)       # model.predict(lst): Model predicts the price.
        pred = round(float(pred[0]), 2) # pred[0]: The prediction result is inside a list (take first element).
                                        # float(...): Make sure it's a Python float.
                                        # round(..., 2): Round to 2 decimal places.

        return render_template('project.html', prediction=str(pred))  # Sends the prediction result to project.html so it can be shown on screen.

    return render_template('project.html')  # Handle GET Request (when form not submitted)

# Starts the Flask server.
# debug=True helps show error messages while developing.
if __name__ == "__main__":      
    app.run(debug=True)