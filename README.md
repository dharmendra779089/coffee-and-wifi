# ☕ Coffee & Wifi 💻

Welcome to **Coffee & Wifi**, a premium and visually stunning web application designed for remote workers, digital nomads, students, and freelancers to discover and share the best study-friendly cafes. Ratings specify coffee quality, wifi strength, and power socket availability before making the trip.

This project features a fully responsive, modern design leveraging **Glassmorphic UI** styles, warm coffee color palettes, and interactive micro-animations.

---

## 🌟 Key Features

* **Elegant UI/UX**: Custom glassmorphism components with ambient lighting effects, glowing highlights, and micro-animations.
* **Curated Workspace Listings**: Beautiful table directory with color-coded rating pills showing cafe details.
* **Safe CSV Databasing**: Robust backend routing using Python's standard `csv` library for parsed reading, formatting, and secure database writes.
* **Interactive Addition Form**: Form fields built with `WTForms` and `Flask-WTF`, including validation rules (like valid Google Maps URL format checks) and dark-themed glassmorphism inputs.
* **Responsive Navigation**: A modern, sticky navbar supporting toggles for smooth mobile and desktop views.
* **SEO Best Practices**: Viewport scalability, structural document hierarchies, unique element IDs, and dynamic meta-description configuration tags.

---

## 🛠️ Tech Stack

* **Backend**: Python 3, Flask
* **Form & Validation**: Flask-WTF, WTForms
* **Frontend**: Jinja2 Templates, HTML5, CSS3 (Custom Variables, Flexbox, Animations)
* **CSS Framework**: Bootstrap 5 (integrated via `Bootstrap-Flask`)
* **Assets**: Font Awesome Icons, Google Fonts (Outfit & Inter)
* **Database**: Local CSV file storage (`cafe-data.csv`)

---

## 📂 Project Structure

```text
├── static/
│   └── css/
│       └── styles.css       # Custom glassmorphic styling sheet and animations
├── templates/
│   ├── base.html            # Master layout page (navigation, links, meta-headers)
│   ├── index.html           # Elegant landing page with CTA hero section
│   ├── cafes.html           # Cafe listings table with dynamic badges
│   └── add.html             # Add Cafe creation WTForm template
├── main.py                  # Core Flask backend routes, form structures, and CSV handlers
├── cafe-data.csv            # Local CSV data storage file
└── requirements.txt         # Required python packages file
```

---

## 🚀 Installation & Local Setup

Follow these steps to run the application locally on your machine:

### Prerequisite
Ensure you have **Python 3.8+** installed. You can check your version by running:
```bash
python --version
```

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/coffee-and-wifi.git
cd coffee-and-wifi
```

### 2. Create and Activate a Virtual Environment (Recommended)
**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
Install all the required python packages from `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Start the Application
Run the Python script to start the local Flask development server:
```bash
python main.py
```

### 5. Access the Web App
Open your browser and navigate to:
```text
http://127.0.0.1:5002
```

---

## 📝 Usage Guide

1. **Find a Workspace**: Go to the **All Cafes** page to view the list of curated cafes. Click the **Maps Link** buttons to open their location directly in Google Maps.
2. **Add a New Cafe**: Click **Add Cafe** in the navigation bar. Complete the form details (Cafe Name, location URL, operating hours, and rating configurations) and click **Submit**. The app will safely append your entry to the database and redirect you to the directory listings.

---

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).
