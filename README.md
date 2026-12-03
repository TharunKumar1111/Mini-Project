# Smart City Resource & Logistics Optimization Platform

A full-stack, AI-driven municipal resource and logistics management platform designed to predict city hub resource demands in real-time, monitor fleet telemetry, and visualize spatial zone capacities across Bengaluru.

---

## 🚀 Key Features

* **AI Demand Forecasting Engine:** Utilizes a scikit-learn `RandomForestRegressor` model to predict real-time resource demand based on operating hours, day of the week, and live traffic congestion indices.
* **Interactive GIS Map:** Built with Leaflet.js, featuring color-coded status markers and custom municipal boundary overlays.
* **Real-Time Fleet Telemetry:** Dynamic Chart.js integration tracking hub utilization versus fleet capacity with automated overload warnings.
* **Role-Based Authentication Gateway:** Simulated modal supporting Google/Microsoft SSO flow and SMS OTP mobile verification.
* **High-Performance FastAPI Backend:** Asynchronous REST endpoints with CORS middleware and robust error handling.

---

## 🛠️ Tech Stack

* **Backend:** Python, FastAPI, Pydantic, Uvicorn
* **Machine Learning:** Scikit-Learn, NumPy, Pandas
* **Frontend:** HTML5, CSS3 (Custom Glassmorphism Design System), JavaScript (ES6+)
* **GIS & Visualization:** Leaflet.js, Chart.js, FontAwesome, Google Fonts

---

## 📂 Project Structure

```text
├── app.py              # FastAPI application server & API routes
├── model.py            # Scikit-Learn Random Forest demand prediction model
├── index (3).html      # Interactive frontend dashboard UI
└── README.md           # Project documentation
