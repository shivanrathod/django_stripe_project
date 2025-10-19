# Django Stripe Demo

## Overview
This is a simple Django application with PostgreSQL integration demonstrating Stripe (test mode) payment flow.  
The app shows 3 fixed products, allows users to select quantities, checkout via Stripe, and then view their paid orders on the same page.

---

## Features Implemented
- Django + Stripe (test mode) integration
- PostgreSQL as database
- User authentication (signup/login/logout)
- Single-page UX: select product quantities, checkout, and view "My Orders"
- Bootstrap-based styling for modern UI
- Stripe Checkout session used for handling payments
- Duplicate payment prevention: only creates Stripe session if at least one item is selected, order marked paid after success

---

## Flow Chosen
- **Stripe Checkout**: Chosen for simplicity and built-in hosted payment page.
- After selecting products and quantities, users are redirected to Stripe Checkout.
- On successful payment, user is redirected back to the same page, and the paid order is displayed under "My Orders".

---

## Avoiding Double Charges / Inconsistent State
- Orders are created with `paid=False` initially.
- Stripe Checkout session is only created if at least one product quantity is selected.
- After successful payment, `paid=True` is set for that order.
- Refreshing the page does not re-trigger payment.

---

## Setup / Run Instructions

1. **Clone the repo**:
```bash
   git clone <your-github-repo-link>,
   cd <repo-folder>,

2. Create Virtual Environment : 
   python -m venv venv

3. Activate Virtual Environment : 
   -Windows: 
        venv\Scripts\activate
   -MAC/Linux:
        source venv/bin/activate

4. Install Dependencies : 
    pip install -r requirements.txt

5. Setup PostgreSQL Database : 
   -Create a database: stripe_demo . 
   -Create a user: new_user with password newuser19
   -Grant privileges to the user for the database

6. Environment variables:
   -Copy .env.example to .env.
   -Fill in your Stripe test keys.
        STRIPE_PUBLISHABLE_KEY=your_test_publishable_key
        STRIPE_SECRET_KEY=your_test_secret_key

7. Run Migrations : 
    python manage.py makemigrations
    python manage.py migrate

8. Start The server : 
    python manage.py runserver

9. Open the Browser:
   - Go to http://127.0.0.1:8000/
   - Signup/login .
   - Select product quantities and checkout via Stripe .
   - Paid orders will be displayed on the same page .


---   


Assumptions - 
   - Only 3 fixed products are required for the demo.
   - Stripe is used only in test mode.
   - Each user sees only their own paid orders.
   - No shipping, tax, or other checkout details required.
   - UX: single page for products, checkout, and orders is acceptable.

.env.example - 
    STRIPE_PUBLISHABLE_KEY=your_test_publishable_key
    STRIPE_SECRET_KEY=your_test_secret_key
    

Notes on Code Quality & Logic - 
   - Clean separation of concerns: models, views, templates.
   - shop view handles both GET (display products & orders) and POST (checkout creation).
   - signup_view uses Django built-in UserCreationForm.
   - Stripe API key loaded from .env.
   - Frontend is styled with Bootstrap + custom futuristic theme.    

Time Spent : ~12-15 hours .