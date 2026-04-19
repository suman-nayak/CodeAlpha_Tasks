from app import create_app
from database.models import ProductReview
import pandas as pd

# 1. Spin up the Flask app so we grab the exact right database connection
app = create_app()

with app.app_context():
    # 2. Query all records using our SQLAlchemy model
    reviews = ProductReview.query.all()
    
    # 3. Convert the results into a list of dictionaries
    data = [review.to_dict() for review in reviews]
    
    # 4. Display it nicely using pandas
    df = pd.DataFrame(data)
    
    print("\n--- Current Database Records ---")
    if df.empty:
        print("Database is currently empty. Run test_api.py first!")
    else:
        # Show only the specific columns we want to verify
        print(df[['id', 'user_email', 'product_id', 'data_hash']].to_string(index=False))