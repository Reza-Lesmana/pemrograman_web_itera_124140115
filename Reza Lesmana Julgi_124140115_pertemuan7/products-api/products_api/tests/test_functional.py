def test_products_crud_flow(testapp, dbsession):
    create_resp = testapp.post_json(
        '/api/products',
        {
            'name': 'Mechanical Keyboard',
            'description': 'Tactile switch',
            'price': 85.0,
            'sku': 'MK9001',
            'is_active': True,
        },
        status=201,
    )
    created_id = create_resp.json_body['data']['id']
    assert create_resp.json_body['data']['sku'] == 'MK9001'

    list_resp = testapp.get('/api/products', status=200)
    assert any(item['id'] == created_id for item in list_resp.json_body['data'])

    detail_resp = testapp.get(f'/api/products/{created_id}', status=200)
    assert detail_resp.json_body['data']['name'] == 'Mechanical Keyboard'

    update_resp = testapp.put_json(
        f'/api/products/{created_id}',
        {'price': 99.0},
        status=200,
    )
    assert update_resp.json_body['data']['price'] == 99.0

    delete_resp = testapp.delete(f'/api/products/{created_id}', status=200)
    assert delete_resp.json_body['status'] == 'success'


def test_notfound(testapp):
    res = testapp.get('/api/products/999999', status=404)
    assert res.status_code == 404
