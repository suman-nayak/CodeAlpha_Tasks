from flask_sqlalchemy import SQLAlchemy

# Initialize SQLAlchemy with no settings (we'll bind it to the app later)
db = SQLAlchemy()

class ProductReview(db.Model):
    __tablename__ = 'product_reviews'

    id = db.Column(db.Integer, primary_key=True)
    user_email = db.Column(db.String(120), nullable=False)
    product_id = db.Column(db.String(50), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    review_text = db.Column(db.Text, nullable=True)
    
    # The crucial part: The hash column that prevents redundancy
    data_hash = db.Column(db.String(64), unique=True, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "user_email": self.user_email,
            "product_id": self.product_id,
            "rating": self.rating,
            "review_text": self.review_text,
            "data_hash": self.data_hash
        }