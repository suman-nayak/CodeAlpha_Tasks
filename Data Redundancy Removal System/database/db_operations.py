from sqlalchemy.exc import IntegrityError
from .models import db, ProductReview

def save_review_to_db(review_data, generated_hash):
    """
    Attempts to save a new review to the database.
    Returns a tuple: (success_boolean, message_string)
    """
    # Create a new instance of our model
    new_review = ProductReview(
        user_email=review_data.get('user_email'),
        product_id=review_data.get('product_id'),
        rating=review_data.get('rating'),
        review_text=review_data.get('review_text'),
        data_hash=generated_hash
    )

    try:
        # Attempt to add and commit to the database
        db.session.add(new_review)
        db.session.commit()
        return True, "Success: Unique data appended to the database."
    
    except IntegrityError:
        # This catches the exact moment the UNIQUE constraint on data_hash is violated
        db.session.rollback() # Rollback the transaction to keep the database stable
        return False, "Redundant: Data hash already exists in the database."
        
    except Exception as e:
        # Catch any other unexpected errors (like missing required fields)
        db.session.rollback()
        return False, f"Error: {str(e)}"