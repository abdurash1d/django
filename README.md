# Django Stripe Integration

This project demonstrates a simple Django application integrated with Stripe for processing payments. It allows users to view items and make payments using Stripe's Checkout.

## Features

- View item details
- Secure payment processing via Stripe Checkout
- Responsive design with Tailwind CSS
- Admin interface for managing items

## Prerequisites

- Python 3.8+
- pip (Python package manager)
- Stripe account (for API keys)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd django-stripe-integration
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your Stripe API keys:
   ```
   STRIPE_PUBLIC_KEY=your_stripe_public_key
   STRIPE_SECRET_KEY=your_stripe_secret_key
   SECRET_KEY=your_django_secret_key
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   ```

5. Apply database migrations:
   ```bash
   python manage.py migrate
   ```

6. Create a superuser for the admin interface:
   ```bash
   python manage.py createsuperuser
   ```

7. Run the development server:
   ```bash
   python manage.py runserver
   ```

## Usage

1. Access the admin interface at `http://localhost:8000/admin/` and log in with your superuser credentials.
2. Add some items through the admin interface.
3. View an item at `http://localhost:8000/item/1/` (replace 1 with the item ID).
4. Click the "Buy Now" button to test the Stripe Checkout flow.

## Testing with Stripe

1. Use the following test card numbers in Stripe's test mode:
   - Card: 4242 4242 4242 4242
   - Any future expiry date
   - Any 3-digit CVC
   - Any billing postal code

2. For different test scenarios, see [Stripe's test cards](https://stripe.com/docs/testing#cards).

## Environment Variables

- `STRIPE_PUBLIC_KEY`: Your Stripe publishable key
- `STRIPE_SECRET_KEY`: Your Stripe secret key
- `SECRET_KEY`: Django secret key
- `DEBUG`: Set to `True` for development, `False` in production
- `ALLOWED_HOSTS`: Comma-separated list of allowed hosts

## Project Structure

```
stripe_project/
├── items/                      # Main app
│   ├── migrations/             # Database migrations
│   ├── templates/              # HTML templates
│   │   └── items/
│   │       ├── base.html       # Base template
│   │       ├── item_detail.html # Item detail page
│   │       ├── success.html    # Payment success page
│   │       └── cancel.html     # Payment cancelled page
│   ├── __init__.py
│   ├── admin.py               # Admin configuration
│   ├── apps.py
│   ├── models.py              # Database models
│   ├── urls.py                # App URLs
│   └── views.py               # View functions
├── stripe_project/             # Project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py            # Django settings
│   ├── urls.py                # Main URLs
│   └── wsgi.py
├── .env                       # Environment variables
└── manage.py                  # Django management script
```

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgements

- [Django](https://www.djangoproject.com/)
- [Stripe](https://stripe.com/)
- [Tailwind CSS](https://tailwindcss.com/)
