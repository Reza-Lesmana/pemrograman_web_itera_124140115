
import datetime

from pyramid.view import view_config
from pyramid.httpexceptions import (
    HTTPNotFound,
    HTTPBadRequest,
)

from ..models import Mahasiswa


@view_config(route_name='mahasiswa_list', renderer='json')
def mahasiswa_list(request):
    dbsession = request.dbsession

    data = dbsession.query(Mahasiswa).order_by(Mahasiswa.id.asc()).all()

    return {
        'mahasiswa': [m.to_dict() for m in data]
    }


@view_config(route_name='mahasiswa_detail', renderer='json')
def mahasiswa_detail(request):
    dbsession = request.dbsession
    mahasiswa_id = request.matchdict['id']

    mahasiswa = dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()

    if mahasiswa is None:
        return HTTPNotFound(json_body={
            'error': f'Mahasiswa dengan ID {mahasiswa_id} tidak ditemukan'
        })

    return {'mahasiswa': mahasiswa.to_dict()}


@view_config(route_name='mahasiswa_add', request_method='POST', renderer='json')
def mahasiswa_add(request):
    try:
        data = request.json_body

        for field in ['nim', 'nama', 'jurusan']:
            if not data.get(field):
                return HTTPBadRequest(json_body={
                    'error': f'Field {field} wajib diisi!'
                })

        tanggal_lahir = None
        if data.get('tanggal_lahir'):
            try:
                tanggal_lahir = datetime.date.fromisoformat(data['tanggal_lahir'])
            except ValueError:
                return HTTPBadRequest(json_body={
                    'error': 'Format tanggal lahir tidak valid. Gunakan YYYY-MM-DD'
                })

        mahasiswa = Mahasiswa(
            nim=data['nim'],
            nama=data['nama'],
            jurusan=data['jurusan'],
            tanggal_lahir=tanggal_lahir,
            alamat=data.get('alamat')
        )

        dbsession = request.dbsession
        dbsession.add(mahasiswa)
        dbsession.flush()

        return {
            'success': True,
            'mahasiswa': mahasiswa.to_dict()
        }

    except Exception as e:
        return HTTPBadRequest(json_body={'error': str(e)})


@view_config(route_name='mahasiswa_update', request_method='PUT', renderer='json')
def mahasiswa_update(request):
    dbsession = request.dbsession
    mahasiswa_id = request.matchdict['id']

    mahasiswa = dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()

    if mahasiswa is None:
        return HTTPNotFound(json_body={
            'error': f'Mahasiswa dengan ID {mahasiswa_id} tidak ditemukan'
        })

    try:
        data = request.json_body

        if 'nim' in data:
            mahasiswa.nim = data['nim']
        if 'nama' in data:
            mahasiswa.nama = data['nama']
        if 'jurusan' in data:
            mahasiswa.jurusan = data['jurusan']
        if 'alamat' in data:
            mahasiswa.alamat = data['alamat']
        if 'tanggal_lahir' in data:
            if data['tanggal_lahir']:
                try:
                    mahasiswa.tanggal_lahir = datetime.date.fromisoformat(
                        data['tanggal_lahir']
                    )
                except ValueError:
                    return HTTPBadRequest(json_body={
                        'error': 'Format tanggal lahir tidak valid'
                    })
            else:
                mahasiswa.tanggal_lahir = None

        return {
            'success': True,
            'mahasiswa': mahasiswa.to_dict()
        }

    except Exception as e:
        return HTTPBadRequest(json_body={'error': str(e)})


@view_config(route_name='mahasiswa_delete', request_method='DELETE', renderer='json')
def mahasiswa_delete(request):
    dbsession = request.dbsession
    mahasiswa_id = request.matchdict['id']

    mahasiswa = dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()

    if mahasiswa is None:
        return HTTPNotFound(json_body={
            'error': f'Mahasiswa dengan ID {mahasiswa_id} tidak ditemukan'
        })

    dbsession.delete(mahasiswa)

    return {
        'success': True,
        'message': f'Mahasiswa dengan ID {mahasiswa_id} berhasil dihapus'
    }
