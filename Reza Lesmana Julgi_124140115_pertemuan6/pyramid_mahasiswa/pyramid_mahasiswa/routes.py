def includeme(config):
    """Mendaftarkan seluruh rute aplikasi Pyramid"""

    config.add_static_view('static', 'static', cache_max_age=3600)

    config.add_route('home', '/')

    # GET: menampilkan seluruh mahasiswa
    config.add_route(
        'mahasiswa_list',
        '/api/mahasiswa',
        request_method='GET'
    )

    # GET: menampilkan detail mahasiswa
    config.add_route(
        'mahasiswa_detail',
        '/api/mahasiswa/{id}',
        request_method='GET'
    )

    # POST: menambahkan mahasiswa
    config.add_route(
        'mahasiswa_add',
        '/api/mahasiswa',
        request_method='POST'
    )

    # PUT: mengubah mahasiswa
    config.add_route(
        'mahasiswa_update',
        '/api/mahasiswa/{id}',
        request_method='PUT'
    )

    # DELETE: menghapus mahasiswa
    config.add_route(
        'mahasiswa_delete',
        '/api/mahasiswa/{id}',
        request_method='DELETE'
    )

    # REST API Matakuliah
    config.add_route('matakuliah_list', '/api/matakuliah',
                     request_method='GET')

    config.add_route('matakuliah_detail', '/api/matakuliah/{id}',
                     request_method='GET')

    config.add_route('matakuliah_add', '/api/matakuliah',
                     request_method='POST')

    config.add_route('matakuliah_update', '/api/matakuliah/{id}',
                     request_method='PUT')

    config.add_route('matakuliah_delete', '/api/matakuliah/{id}',
                     request_method='DELETE')
