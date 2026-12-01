# 🌍 Travel Terra

### End-to-End Hotel Booking Data Platform

**Travel Terra** is a full-stack data engineering portfolio project built around a fictional hotel-booking business in Greece.

The project combines a working customer-facing booking application with an operational PostgreSQL database and a Databricks Lakehouse pipeline. It was designed to simulate how data flows from a real transactional application into an analytics-ready platform.

> **Application → Supabase PostgreSQL → Databricks Bronze → Silver → Gold → BI / Analytics**

---

## 📌 Project Overview

Travel Terra started as a hotel-booking application and was then extended into an end-to-end data platform.

Users can interact with a Streamlit application to create an account, search hotels, make and cancel bookings, view their reservations, and leave reviews. These transactions are stored in Supabase PostgreSQL, which acts as the operational source system.

The operational data is then exposed to Databricks through PostgreSQL Lakehouse Federation and processed using a **Medallion Architecture** with Bronze, Silver and Gold Delta tables.

The final Gold layer provides business-ready datasets that can be used for reporting and analytical use cases.

---

## 🏗️ Architecture

```text
                    TRAVEL TERRA
                  Streamlit Web App
                         │
              ┌──────────┴──────────┐
              │                     │
        Supabase Auth        Booking Application
              │                     │
              └──────────┬──────────┘
                         │
                         ▼
               Supabase PostgreSQL
                         │
          customers • hotels • bookings • reviews
                         │
                         ▼
               Lakehouse Federation
                         │
                         ▼
                    DATABRICKS
                         │
              ┌──────────┼──────────┐
              ▼          ▼          ▼
            BRONZE     SILVER      GOLD
           Raw Data   Clean Data  Analytics
                         │
                         ▼
                  BI / Reporting
```

---

# 🖥️ Travel Terra Application

The Streamlit application represents the customer-facing operational system.

### Main functionality

Users can:

- Create an account and sign in
- Search available hotels
- View hotel information and prices
- Select check-in and check-out dates
- Choose the number of guests
- Create a booking
- View existing reservations
- Cancel bookings
- Leave reviews for eligible stays

The application uses **Supabase Authentication** for user accounts and communicates with Supabase PostgreSQL for transactional data.

The interface was designed as a travel-style web experience under the branding:

> **Travel Terra**  
> *Find a simple stay in Greece.*

---

# 🗄️ Operational Database

**Supabase PostgreSQL** acts as the source database for the project.

The core relational model contains four business entities:

```text
customers
    │
    └── bookings ─── hotels
           │
           └── reviews
```

### Core tables

| Table | Purpose |
|---|---|
| `customers` | Customer profiles and application users |
| `hotels` | Hotel master data |
| `bookings` | Hotel reservation transactions |
| `reviews` | Customer reviews for completed stays |

The application therefore behaves like a small operational booking system rather than a static demonstration dataset.

---

# 🧪 Synthetic Business History

To make the data-engineering pipeline more realistic, the project also includes generated historical business data.

The synthetic dataset contains approximately:

- **1,000 customers**
- **10,000 bookings**
- **~4,950 reviews**
- **20 hotels**
- Booking history from **2024 onward**

The generator introduces realistic characteristics such as:

- Seasonal booking demand
- Repeat customers
- Different customer acquisition sources
- Web, mobile and partner booking channels
- Variable booking lead times
- Different lengths of stay
- Seasonal pricing
- Confirmed and cancelled bookings
- Reviews associated with completed stays

This creates enough transactional history to make the downstream analytical pipeline meaningful while keeping the project reproducible.

> The historical records are synthetic and were created specifically for this portfolio project.

---

# 🔗 PostgreSQL to Databricks

The Supabase PostgreSQL database is connected to **Databricks** through **Unity Catalog Lakehouse Federation**.

The federated source provides access to operational tables without making the application database itself the analytical layer.

Conceptually:

```text
Supabase PostgreSQL
        │
        ▼
Databricks Connection
        │
        ▼
Foreign Catalog
        │
        ▼
Bronze Ingestion
```

This separates the **operational source system** from the **analytical lakehouse**.

---

# 🥉 Bronze Layer

The Bronze layer is the raw ingestion layer.

Source tables from PostgreSQL are copied into Databricks as **Delta tables** with minimal transformation.

Typical Bronze tables include:

```text
stayflow.bronze.customers
stayflow.bronze.hotels
stayflow.bronze.bookings
stayflow.bronze.reviews
```

### Purpose

- Preserve source-system data
- Create an independent analytical copy
- Provide traceability back to the operational source
- Establish the starting point for downstream transformations

---

# 🥈 Silver Layer

The Silver layer converts raw operational data into clean, validated and consistent datasets.

Typical transformations include:

- Data-type validation
- Duplicate handling
- Null-value checks
- Standardization of categorical fields
- Date validation
- Booking-status validation
- Referential-integrity checks
- Derived booking attributes
- Standardized customer and hotel information

The objective is to create a reliable analytical foundation without embedding presentation-specific business metrics too early in the pipeline.

---

# 🥇 Gold Layer

The Gold layer contains business-ready analytical datasets built from the cleaned Silver layer.

These tables are designed for reporting and decision support rather than transactional operations.

Example analytical areas include:

- Revenue performance
- Booking trends
- Hotel performance
- Customer behaviour
- Cancellation patterns
- Booking-channel performance
- Customer-source analysis
- Review and rating analysis
- Seasonal demand

Conceptually:

```text
Operational Data
      ↓
    Bronze
      ↓
    Silver
      ↓
     Gold
      ↓
KPIs / BI / Analytics
```

---

# 🔄 Pipeline Orchestration

The Bronze, Silver and Gold processing steps are orchestrated using a **Databricks Job**.

This moves the project beyond manually running individual notebooks and creates a repeatable ETL workflow.

```text
INGEST SOURCE DATA
        ↓
BUILD BRONZE
        ↓
TRANSFORM SILVER
        ↓
BUILD GOLD
        ↓
ANALYTICS-READY DATA
```

The workflow demonstrates how individual transformation stages can be coordinated as part of a structured data pipeline.

---

## 📊 Business Questions

The analytical layer can support questions such as:

- How is booking demand changing over time?
- Which hotels generate the most revenue?
- Which periods have the highest demand?
- What percentage of bookings are cancelled?
- How does cancellation behaviour vary between hotels?
- Which booking channels generate the most business?
- Where are customers coming from?
- What is the average booking value?
- What is the average length of stay?
- Which hotels receive the highest review scores?
- How frequently do customers return?
- How do seasonal patterns affect bookings and revenue?

---

# 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Front End | Streamlit |
| Authentication | Supabase Auth |
| Operational Database | Supabase PostgreSQL |
| Application Language | Python |
| Data Platform | Databricks |
| Source Connectivity | Unity Catalog Lakehouse Federation |
| Lakehouse Storage | Delta Lake |
| Transformations | SQL / Databricks |
| Architecture | Medallion Architecture |
| Orchestration | Databricks Jobs |
| Analytics Layer | Gold Delta Tables / BI-ready datasets |
| Version Control | Git / GitHub |

---

# 📁 Suggested Repository Structure

```text
travel-terra/
│
├── streamlit_app.py
├── requirements.txt
│
├── images/
│   └── pic0.jpg
│
├── data_generation/
│   └── generate_history.py
│
├── database/
│   └── schema.sql
│
├── databricks/
│   ├── bronze/
│   ├── silver/
│   └── gold/
│
├── screenshots/
│   ├── application/
│   └── pipeline/
│
└── README.md
```

Adjust the structure above to match the final repository layout.

---

# 🚀 Running the Application

## 1. Clone the repository

```bash
git clone <your-repository-url>
cd travel-terra
```

## 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

## 3. Configure Supabase

The Streamlit application expects Supabase connection values to be provided through Streamlit secrets rather than hard-coded into the Python source.

For example:

```toml
SUPABASE_URL = "your-project-url"
SUPABASE_KEY = "your-key"
```

Do **not** commit real credentials, database passwords or private API keys to GitHub.

## 4. Run the application

```bash
streamlit run streamlit_app.py
```

---

# 🔐 Security & Repository Notes

For a public GitHub repository:

- Never commit Supabase database passwords
- Never commit service-role or private API keys
- Keep Streamlit secrets outside source control
- Use environment variables or secret-management mechanisms for credentials
- Remove local machine paths before publishing notebooks or scripts
- Clearly label generated historical records as synthetic data

A `.gitignore` file should exclude local secrets and temporary development files.

Example:

```text
.streamlit/secrets.toml
.env
__pycache__/
*.pyc
```

---

# 🎯 What This Project Demonstrates

Travel Terra was built primarily as a hands-on **Data Engineering and Analytics Engineering project**.

It demonstrates the ability to connect multiple layers of a modern data solution:

**1. Application Engineering**  
A functioning Streamlit booking interface rather than a static dataset.

**2. Transactional Data Management**  
A relational PostgreSQL operational database supporting customers, hotels, bookings and reviews.

**3. Data Integration**  
Connectivity between the external PostgreSQL source system and Databricks.

**4. Lakehouse Engineering**  
Bronze, Silver and Gold layers implemented using a Medallion Architecture and Delta tables.

**5. Data Transformation**  
SQL-based cleaning, validation and business transformations.

**6. Pipeline Orchestration**  
A Databricks Job coordinates the ETL workflow.

**7. Analytics Engineering**  
Gold-layer datasets translate transactional data into business-ready analytical information.

---

# 🚀 Potential Future Improvements

Possible extensions include:

- Incremental ingestion instead of full refreshes
- Change Data Capture (CDC)
- Data-quality tests and pipeline monitoring
- Databricks expectations / validation rules
- Automated deployment workflows
- Power BI semantic model and dashboard
- Additional business KPIs
- Customer segmentation
- Demand forecasting
- CI/CD with GitHub Actions

---

# 👤 Author

**Yasin Navid**

*Data Engineering Portfolio Project | Python • PostgreSQL • Databricks • Delta Lake • Streamlit*
