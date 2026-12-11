from sqlalchemy.exc import IntegrityError
from ..models.product import Product


class ProductService:
    def __init__(self, dbsession):
        self.dbsession = dbsession

    def get_all(self, active_only=False):
        query = self.dbsession.query(Product)
        if active_only:
            query = query.filter(Product.is_active.is_(True))
        return query.order_by(Product.id.asc()).all()

    def get_by_id(self, product_id):
        return self.dbsession.query(Product).filter(Product.id == product_id).first()

    def get_by_sku(self, sku):
        return self.dbsession.query(Product).filter(Product.sku == sku).first()

    def create(self, data):
        product = Product(
            name=data['name'].strip(),
            description=data.get('description'),
            price=data['price'],
            sku=data['sku'].strip(),
            is_active=data.get('is_active', True),
        )
        self.dbsession.add(product)
        try:
            self.dbsession.flush()
        except IntegrityError:
            self.dbsession.rollback()
            raise ValueError('SKU already exists.')
        return product

    def update(self, product, data):
        if 'name' in data and data['name'] is not None:
            product.name = data['name'].strip()
        if 'description' in data:
            product.description = data['description']
        if 'price' in data and data['price'] is not None:
            product.price = data['price']
        if 'sku' in data and data['sku'] is not None:
            product.sku = data['sku'].strip()
        if 'is_active' in data and data['is_active'] is not None:
            product.is_active = data['is_active']

        try:
            self.dbsession.flush()
        except IntegrityError:
            self.dbsession.rollback()
            raise ValueError('SKU already exists.')
        return product

    def delete(self, product):
        self.dbsession.delete(product)
        self.dbsession.flush()