import os
import django

def init_db():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stripe_project.settings')
    django.setup()
    
    from items.models import Item
    
    # Create sample items if they don't exist
    items_data = [
        {
            'name': 'Premium Plan',
            'description': 'Access to all premium features for one month',
            'price': 9.99
        },
        {
            'name': 'Annual Subscription',
            'description': 'Full year of premium access at a discounted rate',
            'price': 99.99
        },
        {
            'name': 'Lifetime Access',
            'description': 'One-time payment for lifetime access to all features',
            'price': 299.99
        }
    ]
    
    for item_data in items_data:
        Item.objects.get_or_create(
            name=item_data['name'],
            defaults={
                'description': item_data['description'],
                'price': item_data['price']
            }
        )
    
    print("Database initialized with sample data!")

if __name__ == "__main__":
    init_db()
