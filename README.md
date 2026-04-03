# Finance Dashboard Backend API

A complete, robust FastAPI backend for a finance dashboard system demonstrating architectural patterns, database schemas, and Role-Based Access Control (RBAC). 

## Setup & Installation Process

1. **Activate the Virtual Environment:**
   You must use the isolated Python environment provided in the directory.
   ```bash
   # On Windows
   .\myenv\Scripts\activate
   ```

2. **Install Dependencies:**
   Install required packages (FastAPI, SQLAlchemy, Pytest, etc.) via pip:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application locally:**
   Start the Uvicorn web server to run the backend:
   ```bash
   uvicorn main:app --reload
   ```

4. **Access the Application:**
   Navigate your browser to `http://127.0.0.1:8000/`. The root URL automatically redirects securely to the interactive Swagger UI at `/docs` where you can execute payloads directly against the backend!

---

## Testing with Swagger UI

FastAPI auto-generates a remarkably clean REST interface via Swagger UI. Because the system relies heavily on explicit Role-Based HTTP Headers to isolate logic, here is exactly how to test a route:

**Example: Creating a New Record**
1. Open the `http://127.0.0.1:8000/docs` UI in your browser.
2. Scroll down to the green **POST** request box labelled `/records/` and click it, then click **"Try it out"**.
3. Under the Parameters section, fill in the **x-role** header with `admin`. *(Note: Attempting to use `viewer` or `analyst` here will safely result in an HTTP 403 Forbidden Error!)*
4. Under the **Request body**, provide a standard JSON payload representing the record:
   ```json
   {
     "amount": 150000,
     "type": "income",
     "category": "Sales",
     "description": "Hardware infrastructure allocation",
     "date": "2026-04-03"
   }
   ```
5. Click the giant blue **Execute** button! Scroll down slightly to view the Server Response, which should successfully return an HTTP `200 OK` confirming the row was created!

---

## Testing Suite 
This assignment includes a fully fleshed out **Pytest test suite** handling rigorous edge-case testing, role restrictions, and structural payload checks. To execute the tests, ensure your virtual environment is activated and run:
   ```bash
   pytest test_api.py -v
   ```

---

## API Overview

The backend uses clean, modular routers isolated inside the `api/` directory spanning across three distinct domains:

* **`/users/`**: Standard CRUD for handling Users. Roles and statuses can be securely updated through their respective PUT paths.
* **`/records/`**: Standard CRUD for handling Financial Records. Heavily filters (type, category) to quickly return precisely scoped subsets of transactions.
* **`/dashboard/summary`**: Aggregated Dashboard Endpoint. Returns overarching mathematical structures (Total Income, Total Expense, Net Balance) alongside Python-analyzed grouped elements (`categoryTotals`, `monthlyTrends`, and dynamic `recentActivity`).

---

## Access Control Logic (The `x-role` Header)
To accurately demonstrate how Role-Based Access Control logic functions across endpoints, this system securely defends operations globally.

Because formal Identity Providers (Auth0) and JWT creation sit outside the scope of this assignment, authentication is safely simulated via the `x-role` HTTP Authorization Header. **All API endpoints require this header.**

* **Admin (`x-role: admin`)**: Has complete global CRUD authority over all users, records, and summaries.
* **Analyst (`x-role: analyst`)**: Can globally `GET` dashboard data and records data, but receives HTTP `403 Forbidden` if attempting to modify, update, or delete users or records.
* **Viewer (`x-role: viewer`)**: Completely boxed into read-only access strictly for the overarching dashboard summaries `/dashboard/summary`. Fails gracefully with a `403 Forbidden` if attempting to access `/records` directly.

---

## Assumptions Made

1. **Authentication Simulation**: I assumed that actively wiring up password-hashing and JSON Web Token (JWT) OAuth2 issuance was ultimately secondary to demonstrating backend structural organization, endpoint handling, and logic separation. Thus, the system relies on the secure, injected `get_current_user` dependency pulling the mock `x-role` header instead.
2. **Standalone Records**: The `records` database table deliberately avoids hardlinking a `user_id` ForeignKey constraint. I assumed the dashboard's analytics target *organization-wide* records rather than forcing strict user-owned compartmentalisation protocols. 

---

## Tradeoffs & Technical Decisions

* **SQLite Over PostgreSQL**: We intentionally bypassed using standard containerized databases like PostgreSQL or MySQL. Leveraging standard SQLite natively handles concurrent API connections perfectly through file caching, drastically simplifying the assignment setup procedure while maintaining SQLAlchemy's complete underlying ORM footprint.
* **Partial DB Updates**: During partial `.put()` updates for financial records, handling variable column updates via SQLite dynamically is traditionally a chaotic endeavor that results in resetting omitted columns to `null` values. I specifically leaned into Pydantic v2's heavily guarded `.model_dump(exclude_unset=True)` parser to strictly update *only* the specific JSON nodes requested by the user, preserving structural DB integrity natively without custom SQL.
* **Python Analytical Aggregation vs SQL Subqueries**: Inside the `/dashboard/summary` logic, we could have built massive, multi-faceted SQLAlchemy functions. Instead, a tradeoff was made pushing the basic initial parameters strictly into the SQL `where()` engine, transferring all subset mathematical mappings (Categories, Months, Sorts) directly out via Python iterators. Python solves this math almost instantly in-memory, leaving the SQLAlchemy layer incredibly clean, easy to read, and remarkably scalable.
