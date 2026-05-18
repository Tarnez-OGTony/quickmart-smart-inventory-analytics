# QuickMart Smart Inventory Analytics

## Project Overview

QuickMart Smart Inventory Analytics is a Python-based retail analytics platform designed to simulate and analyze retail inventory and sales performance. The project demonstrates how AI-driven business intelligence tools can support inventory forecasting, supplier analysis, and demand planning for retail operations.

The platform uses realistic synthetic retail data to model inventory activity across multiple product categories and suppliers.

Lovable Link: https://quickmart-dash-insight.lovable.app

---

## Features

- Interactive Streamlit analytics dashboard
- Retail sales forecasting and demand trend analysis
- Product demand heatmaps
- Supplier analytics and inventory insights
- KPI tracking and executive reporting
- SQLite database integration
- Realistic synthetic retail inventory simulation

---

## Technologies Used

- Python
- Streamlit
- Pandas
- SQLAlchemy
- SQLite
- Faker
- Plotly
- Matplotlib
- Lovable (dashboard visualization and UI prototyping)

---

## Project Structure

```text
smart_inventory/
│
├── app.py
├── database.py
├── models.py
├── seed.py
├── simulate_sales.py
├── export.py
├── requirements.txt
├── smart_inventory.db
│
├── data/
├── images/
├── presentation/
│
└── README.md
```

---

## Installation Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd smart_inventory
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

#### Windows
```bash
venv\Scripts\activate
```

#### Linux / Mac
```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Run the Streamlit dashboard:

```bash
streamlit run app.py
```

---

## Business Objectives

The project was developed to demonstrate:

- Retail inventory forecasting
- Demand trend analysis
- Supplier performance analytics
- Inventory optimization strategies
- Executive-level business intelligence reporting

---

## Author

Tarnez Person  
TKH Fellow - AI Business Solutions  
Phase 1 End of Phase Project