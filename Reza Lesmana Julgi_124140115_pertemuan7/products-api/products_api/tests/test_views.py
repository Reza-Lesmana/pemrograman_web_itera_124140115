# tests/test_views.py
import pytest
from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound

from products_api.views.default import my_view
from products_api.views.product import (
    create_product,
    delete_product,
    get_product,
    get_products,
    update_product,
)


def test_default_view(dummy_request):
    res = my_view(dummy_request)
    assert res['status'] == 'ok'


def test_products_unit_crud(dummy_request, dbsession):
    dummy_request.json_body = {
        'name': 'Monitor 27',
        'description': 'IPS 144Hz',
        'price': 299.0,
        'sku': 'MN2701',
        'is_active': True,
    }
    created = create_product(dummy_request)
    assert created['status'] == 'success'
    prod_id = created['data']['id']

    listed = get_products(dummy_request)
    assert any(p['id'] == prod_id for p in listed['data'])

    dummy_request.matchdict = {'id': str(prod_id)}
    fetched = get_product(dummy_request)
    assert fetched['data']['sku'] == 'MN2701'

    dummy_request.json_body = {'price': 259.0}
    updated = update_product(dummy_request)
    assert updated['data']['price'] == 259.0

    deleted = delete_product(dummy_request)
    assert deleted['status'] == 'success'


def test_product_validation_and_not_found(dummy_request, dbsession):
    dummy_request.json_body = {'name': '', 'price': -5}
    with pytest.raises(HTTPBadRequest):
        create_product(dummy_request)

    dummy_request.matchdict = {'id': '999999'}
    with pytest.raises(HTTPNotFound):
        get_product(dummy_request)