# Online Business Portal — Plus (Images + Registration + Razorpay)

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Media (product images)
- In admin, upload images on **MobileInfo**. In dev they will serve from `/media/`.

## Razorpay (test mode)
- Create a test key at dashboard. Set env variables before running:
  - Windows PowerShell: `$env:RAZORPAY_KEY_ID="rzp_test_..."; $env:RAZORPAY_KEY_SECRET="..."`
  - macOS/Linux: `export RAZORPAY_KEY_ID=rzp_test_...` and `export RAZORPAY_KEY_SECRET=...`
- Place an order → checkout opens → on success, order is marked **paid**.

## Cash on Delivery
- If keys not set, you can confirm via **COD** button on the checkout page.

## Pages
- `/` list/search mobiles
- `/register` user sign-up
- `/login` login
- `/mobiles/<id>` detail
- `/buy/<id>` create order (select delivery)
- `/checkout/<order_id>` Razorpay checkout
- `/payment/verify` signature verification handler
- `/cod/<order_id>` cash on delivery
- `/orders` order list
