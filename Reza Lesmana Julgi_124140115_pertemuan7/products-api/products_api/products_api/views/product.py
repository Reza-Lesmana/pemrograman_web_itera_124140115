import json
from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import view_config

from ..schemas.product import (
    ProductCreateSchema,
    ProductResponseSchema,
    ProductUpdateSchema,
)
from ..services.product import ProductService

create_schema = ProductCreateSchema()
update_schema = ProductUpdateSchema()
response_schema = ProductResponseSchema()
many_response_schema = ProductResponseSchema(many=True)


def _parse_json_body(request):
    try:
        return json.loads(request.body.decode('utf-8') or '{}')
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise HTTPBadRequest(json_body={'error': 'Invalid JSON payload.'})


@view_config(route_name='products', request_method='GET', renderer='json')
def get_products(request):
    active_param = request.params.get('active_only', '').lower()
    active_only = active_param in ('1', 'true', 'yes')
    service = ProductService(request.dbsession)
    items = service.get_all(active_only=active_only)
    return {
        'status': 'success',
        'data': many_response_schema.dump(items),
    }


@view_config(route_name='product_item', request_method='GET', renderer='json')
def get_product(request):
    try:
        product_id = int(request.matchdict['id'])
    except (KeyError, ValueError):
        raise HTTPBadRequest(json_body={'error': 'Invalid product ID.'})

    service = ProductService(request.dbsession)
    product = service.get_by_id(product_id)
    if not product:
        raise HTTPNotFound(json_body={'error': 'Product not found.'})

    return {
        'status': 'success',
        'data': response_schema.dump(product),
    }


@view_config(route_name='products', request_method='POST', renderer='json')
def create_product(request):
    payload = _parse_json_body(request)
    try:
        data = create_schema.load(payload)
    except ValidationError as err:
        request.response.status_code = 400
        return {'error': 'Validation error', 'details': err.messages}

    service = ProductService(request.dbsession)
    try:
        product = service.create(data)
    except ValueError as err:
        request.response.status_code = 409
        return {'error': str(err)}

    request.response.status_code = 201
    return {
        'status': 'success',
        'data': response_schema.dump(product),
    }


@view_config(route_name='product_item', request_method='PUT', renderer='json')
def update_product(request):
    try:
        product_id = int(request.matchdict['id'])
    except (KeyError, ValueError):
        raise HTTPBadRequest(json_body={'error': 'Invalid product ID.'})

    service = ProductService(request.dbsession)
    product = service.get_by_id(product_id)
    if not product:
        raise HTTPNotFound(json_body={'error': 'Product not found.'})

    payload = _parse_json_body(request)
    try:
        data = update_schema.load(payload)
    except ValidationError as err:
        request.response.status_code = 400
        return {'error': 'Validation error', 'details': err.messages}

    try:
        updated = service.update(product, data)
    except ValueError as err:
        request.response.status_code = 409
        return {'error': str(err)}

    return {
        'status': 'success',
        'data': response_schema.dump(updated),
    }


@view_config(route_name='product_item', request_method='DELETE', renderer='json')
def delete_product(request):
    try:
        product_id = int(request.matchdict['id'])
    except (KeyError, ValueError):
        raise HTTPBadRequest(json_body={'error': 'Invalid product ID.'})

    service = ProductService(request.dbsession)
    product = service.get_by_id(product_id)
    if not product:
        raise HTTPNotFound(json_body={'error': 'Product not found.'})

    service.delete(product)
    return {
        'status': 'success',
        'message': 'Product deleted.',
    }
