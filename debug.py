from app import create_app, db
from models import Company, Dev, Freebie

app = create_app()

with app.app_context():
    import ipdb; ipdb.set_trace()

