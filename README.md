# SafeRoute Navigator

**Live Demo:** **[https://saferoute-navigator.netlify.app/](https://saferoute-navigator.netlify.app/)**

SafeRoute Navigator is a smart navigation assistant that provides a live, dynamic risk score for your journey. Unlike standard navigation apps that only show you the *fastest* route, SafeRoute shows you the *safest* one by analyzing real-time data about your surroundings.

<!-- 
**IMPORTANT:** Replace the link below with a screenshot or, even better, a GIF of your app in action!
https://placehold.co/800x450/333/FFF?text=SafeRoute+App+Demo
-->
![SafeRoute Navigator Demo](https://github.com/user-attachments/assets/55dd79fb-c3f1-45c2-8927-58b91a6a68be)
![SafeRoute Navigator Demo](https://github.com/user-attachments/assets/13be39ff-b856-4daf-9c8a-36b35d166541)

## 🚀 The Problem

Standard navigation apps are great at getting you from A to B, but they leave you blind to the hidden dangers along your route. Drivers are often unaware of accident hotspots, sudden weather changes, or poor road conditions until it's too late.

## ✅ Our Solution

SafeRoute Navigator acts as your proactive co-pilot. It uses your phone's live GPS to analyze your location and speed against a backend risk-modeling engine. It then translates complex data into a simple, understandable risk score, empowering you to drive with more awareness.

## ✨ Key Features

* **Live Risk Analysis:** Provides a real-time risk score (0-100) calculated every 5 seconds based on your live GPS data.
* **Dynamic Risk Factors:** The score is powered by a backend that analyzes:
    * **Accident Hotspots:** Historical accident data for your current location.
    * **Live Weather:** Current weather conditions impacting your route.
    * **Road Conditions:** Known issues or poor road quality.
    * **Current Speed:** Your speed relative to safe limits for the area.
* **Intelligent Alerts (Pop-up & Voice):**
    * **Moderate Risk (40+):** A pop-up and voice alert ("Moderate risk area detected") provide a gentle warning.
    * **High Risk (70+):** A distinct, high-priority pop-up and voice alert advise immediate caution.
* **Interactive Map & Routing:**
    * Built on **Leaflet.js** and **Leaflet Routing Machine**.
    * Search for any start (or use current location) and destination.
    * Plots the route clearly on the map.
* **Responsive & Adaptable UI:**
    * A clean, modern interface built with **Tailwind CSS**.
    * **Collapsible Sidebar:** The main panel can be hidden for a full-screen map view, perfect for mobile.
    * **Smart Mini-Dashboard:** When the sidebar is hidden, a compact floating dashboard appears on the top-right, keeping your live risk score visible at all times.
* **Destination Weather Forecast:** Automatically fetches and displays the weather forecast for your chosen destination.

## 🛠 How It Works

1.  The app loads and requests **geolocation permission** to find the user's current location.
2.  The user sets a starting point and a destination. The app uses **Nominatim (OpenStreetMap)** for geocoding.
3.  The route is plotted using **Leaflet Routing Machine**, and a request is sent to the backend (`/api/weather-forecast`) to get the destination's weather.
4.  The user presses **"Start Navigation"**.
5.  The app activates `navigator.geolocation.watchPosition` to get live, high-accuracy updates on the user's latitude, longitude, and speed (m/s).
6.  Every 5 seconds, this live data is sent to the backend risk engine (`/api/risk`).
7.  The backend analyzes the data and returns a JSON object with the `overall_risk_score` and a breakdown of `factors`.
8.  The UI dynamically updates the risk dials, factor messages, and mini-dashboard **without reloading**.
9.  If the score crosses the 40 or 70-point threshold, the corresponding pop-up and voice alerts are triggered.

## 💻 Tech Stack

* **Frontend:** HTML5, Tailwind CSS, Vanilla JavaScript (ES6+)
* **Mapping:** Leaflet.js
* **Routing:** Leaflet Routing Machine
* **Geocoding:** Nominatim (OpenStreetMap)
* **Backend:** Python (Flask)
* **Hosting:** Netlify (Frontend), Render (Backend)

## 🗺 Future Roadmap

This is just the beginning. Our vision for SafeRoute includes:

* **Real-Time Traffic Integration:** Connect to live traffic feeds and CCTV camera networks for instant hazard detection.
* **Machine Learning Predictions:** Implement ML algorithms to *predict* route safety based on time of day, historical patterns, and seasonal trends.
* **Native Mobile Applications:** Build dedicated iOS and Android apps for a seamless on-the-go experience.
* **Smart Vehicle IoT Integration:** Partner with auto manufacturers to embed SafeRoute directly into connected vehicle dashboards.
