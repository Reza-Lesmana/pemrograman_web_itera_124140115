
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest

from ..models import Matakuliah


@view_config(route_name='matakuliah_list', renderer='json')
def matakuliah_list(request):
    data = request.dbsession.query(Matakuliah).order_by(Matakuliah.id).all()
    return {'matakuliah': [m.to_dict() for m in data]}


@view_config(route_name='matakuliah_detail', renderer='json')
def matakuliah_detail(request):
    mk = request.dbsession.query(Matakuliah).filter_by(
        id=request.matchdict['id']
    ).first()

    if mk is None:
        return HTTPNotFound(json_body={'error': 'Matakuliah tidak ditemukan'})

    return {'matakuliah': mk.to_dict()}


@view_config(route_name='matakuliah_add', request_method='POST', renderer='json')
def matakuliah_add(request):
    try:
        data = request.json_body

        for field in ['kode_mk', 'nama_mk', 'sks', 'semester']:
            if field not in data or data[field] in ('', None):
                return HTTPBadRequest(json_body={
                    'error': f'Field {field} wajib diisi!'
                })

        mk = Matakuliah(
            kode_mk=data['kode_mk'],
            nama_mk=data['nama_mk'],
            sks=int(data['sks']),
            semester=int(data['semester'])
        )

        request.dbsession.add(mk)
        request.dbsession.flush()

        return {'success': True, 'matakuliah': mk.to_dict()}

    except (ValueError, TypeError):
        return HTTPBadRequest(json_body={
            'error': 'SKS dan semester harus berupa angka'
        })


@view_config(route_name='matakuliah_update', request_method='PUT', renderer='json')
def matakuliah_update(request):
    mk = request.dbsession.query(Matakuliah).filter_by(
        id=request.matchdict['id']
    ).first()

    if mk is None:
        return HTTPNotFound(json_body={'error': 'Matakuliah tidak ditemukan'})

    try:
        data = request.json_body

        if 'kode_mk' in data:
            mk.kode_mk = data['kode_mk']
        if 'nama_mk' in data:
            mk.nama_mk = data['nama_mk']
        if 'sks' in data:
            mk.sks = int(data['sks'])
        if 'semester' in data:
            mk.semester = int(data['semester'])

        return {'success': True, 'matakuliah': mk.to_dict()}

    except (ValueError, TypeError):
        return HTTPBadRequest(json_body={
            'error': 'SKS dan semester harus berupa angka'
        })


@view_config(route_name='matakuliah_delete', request_method='DELETE', renderer='json')
def matakuliah_delete(request):
    mk = request.dbsession.query(Matakuliah).filter_by(
        id=request.matchdict['id']
    ).first()

    if mk is None:
        return HTTPNotFound(json_body={'error': 'Matakuliah tidak ditemukan'})

    request.dbsession.delete(mk)

    return {
        'success': True,
        'message': 'Matakuliah berhasil dihapus'
    }
