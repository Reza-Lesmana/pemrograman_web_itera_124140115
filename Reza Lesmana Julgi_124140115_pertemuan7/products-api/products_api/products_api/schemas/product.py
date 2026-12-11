from marshmallow import EXCLUDE, Schema, ValidationError, fields, validates


class ProductCreateSchema(Schema):
    class Meta:
        unknown = EXCLUDE

    name = fields.Str(required=True)
    description = fields.Str(allow_none=True, load_default=None)
    price = fields.Float(required=True)
    sku = fields.Str(required=True)
    is_active = fields.Bool(load_default=True)

    @validates('name')
    def validate_name(self, value, **kwargs):
        if not value or not value.strip():
            raise ValidationError('Name cannot be empty.')

    @validates('price')
    def validate_price(self, value, **kwargs):
        if value <= 0:
            raise ValidationError('Price must be greater than 0.')

    @validates('sku')
    def validate_sku(self, value, **kwargs):
        if not value or not value.strip():
            raise ValidationError('SKU cannot be empty.')


class ProductUpdateSchema(Schema):
    class Meta:
        unknown = EXCLUDE

    name = fields.Str(required=False)
    description = fields.Str(allow_none=True, required=False)
    price = fields.Float(required=False)
    sku = fields.Str(required=False)
    is_active = fields.Bool(required=False)

    @validates('name')
    def validate_name(self, value, **kwargs):
        if not value or not value.strip():
            raise ValidationError('Name cannot be empty.')

    @validates('price')
    def validate_price(self, value, **kwargs):
        if value <= 0:
            raise ValidationError('Price must be greater than 0.')

    @validates('sku')
    def validate_sku(self, value, **kwargs):
        if not value or not value.strip():
            raise ValidationError('SKU cannot be empty.')


class ProductResponseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str()
    description = fields.Str(allow_none=True)
    price = fields.Float()
    sku = fields.Str()
    is_active = fields.Bool()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)