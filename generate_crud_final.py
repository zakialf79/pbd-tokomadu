import os

# Konfigurasi data setiap modul untuk di-generate secara otomatis
modules = [
    {"name": "kategori", "model": "KategoriModel", "pk": "id_kategori", "title": "Kategori", "fields": [("jenis_kategori", "Nama Kategori Baru", "text")]},
    {"name": "pengiriman", "model": "PengirimanModel", "pk": "id_pengiriman", "title": "Pengiriman", "fields": [("metode_pengiriman", "Metode Pengiriman", "text"), ("keterangan_pengiriman", "Keterangan", "textarea"), ("logo", "Nama File Logo", "text")]},
    {"name": "pembayaran", "model": "PembayaranModel", "pk": "id_pembayaran", "title": "Pembayaran", "fields": [("metode_pembayaran", "Metode Pembayaran", "text"), ("keterangan_pembayaran", "Keterangan (No Rek)", "textarea"), ("logo", "Nama File Logo", "text")]},
    {"name": "banner", "model": "BannerModel", "pk": "id_banner", "title": "Banner", "fields": [("gambar", "Nama File Gambar Banner", "text")]},
    {"name": "kontak", "model": "KontakModel", "pk": "id_kontak", "title": "Kontak", "fields": [("nama_kontak", "Jenis Kontak (WA/IG)", "text"), ("keterangan_kontak", "Nomor / ID", "text"), ("url_kontak", "URL Link", "text")]}
]

for mod in modules:
    n = mod['name']
    model_name = mod['model']
    pk = mod['pk']
    title = mod['title']
    
    # 1. GENERATE CONTROLLER DENGAN CRUD PENUH
    # Note: $this->request->getPost() otomatis mengambil semua input form!
    controller_code = f"""<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\{model_name}; 
class {n.capitalize()} extends BaseController {{
    public function index() {{ $m = new {model_name}(); echo view('admin/layout/header',['title'=>'Data {title}']); echo view('admin/{n}/index',['data'=>$m->findAll()]); echo view('admin/layout/footer'); }}
    public function create() {{ echo view('admin/layout/header',['title'=>'Tambah {title}']); echo view('admin/{n}/create'); echo view('admin/layout/footer'); }}
    public function store() {{ $m = new {model_name}(); $data = $this->request->getPost(); if('{n}'=='kontak') {{$data['id_profil']=1;}} $m->insert($data); return redirect()->to('/admin/{n}'); }}
    public function edit($id) {{ $m = new {model_name}(); echo view('admin/layout/header',['title'=>'Edit {title}']); echo view('admin/{n}/edit',['row'=>$m->find($id)]); echo view('admin/layout/footer'); }}
    public function update($id) {{ $m = new {model_name}(); $m->update($id, $this->request->getPost()); return redirect()->to('/admin/{n}'); }}
    public function delete($id) {{ $m = new {model_name}(); try {{ $m->delete($id); }} catch (\Exception $e) {{ session()->setFlashdata('error', 'Gagal menghapus: Data ini sedang digunakan di tabel lain.'); }} return redirect()->to('/admin/{n}'); }}
}}"""

    # 2. GENERATE VIEW INDEX (Tambah Tombol Edit & Hapus)
    index_code = f"""<div class="d-flex justify-content-between align-items-center mb-3"><h2>Data {title}</h2><a href="/admin/{n}/create" class="btn btn-primary"><i class="bi bi-plus-circle me-1"></i>Tambah</a></div>
    <?php if(session()->getFlashdata('error')): ?><div class="alert alert-danger"><?= session()->getFlashdata('error') ?></div><?php endif; ?>
    <div class="card shadow-sm border-0"><div class="card-body"><table class="table table-striped table-hover"><thead><tr class="table-dark">
    <th>ID</th><th>Data Inti</th><th width="150" class="text-center">Aksi</th></tr></thead><tbody>
    <?php foreach($data as $row): ?><tr><td><?= $row['{pk}'] ?></td><td class="fw-bold"><?= esc($row['{mod['fields'][0][0]}']) ?></td><td class="text-center">
    <a href="/admin/{n}/edit/<?= $row['{pk}'] ?>" class="btn btn-warning btn-sm" title="Edit"><i class="bi bi-pencil"></i></a> 
    <a href="/admin/{n}/delete/<?= $row['{pk}'] ?>" class="btn btn-danger btn-sm" onclick="return confirm('Yakin ingin menghapus data ini?')" title="Hapus"><i class="bi bi-trash"></i></a>
    </td></tr><?php endforeach; ?></tbody></table></div></div>"""

    # 3. GENERATE VIEW EDIT (Form Update)
    form_inputs = ""
    for field, label, ftype in mod['fields']:
        if ftype == "textarea":
            form_inputs += f"""<div class="mb-3"><label class="fw-bold">{label}</label><textarea name="{field}" class="form-control" required><?= esc($row['{field}']) ?></textarea></div>"""
        else:
            form_inputs += f"""<div class="mb-3"><label class="fw-bold">{label}</label><input type="text" name="{field}" class="form-control" value="<?= esc($row['{field}']) ?>" required></div>"""

    edit_code = f"""<h2>Edit {title}</h2><div class="card shadow-sm border-0 p-4 mt-3"><form action="/admin/{n}/update/<?= $row['{pk}'] ?>" method="post">
    {form_inputs}<button type="submit" class="btn btn-success"><i class="bi bi-save me-1"></i>Update Data</button> <a href="/admin/{n}" class="btn btn-secondary">Batal</a></form></div>"""

    # Simpan File
    os.makedirs(f"app/Controllers/Admin", exist_ok=True)
    os.makedirs(f"app/Views/admin/{n}", exist_ok=True)
    with open(f"app/Controllers/Admin/{n.capitalize()}.php", "w", encoding="utf-8") as f: f.write(controller_code)
    with open(f"app/Views/admin/{n}/index.php", "w", encoding="utf-8") as f: f.write(index_code)
    with open(f"app/Views/admin/{n}/edit.php", "w", encoding="utf-8") as f: f.write(edit_code)

print("CRUD Penuh (Update & Delete) Berhasil Di-inject ke Semua Modul Master!")