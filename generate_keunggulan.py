import os

keunggulan_files = {
    # 1. Controller Keunggulan
    "app/Controllers/Admin/Keunggulan.php": r"""<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\KeunggulanModel; 
class Keunggulan extends BaseController {
    public function index() { $m = new KeunggulanModel(); echo view('admin/layout/header',['title'=>'Data Keunggulan']); echo view('admin/keunggulan/index',['data'=>$m->findAll()]); echo view('admin/layout/footer'); }
    public function create() { echo view('admin/layout/header',['title'=>'Tambah Keunggulan']); echo view('admin/keunggulan/create'); echo view('admin/layout/footer'); }
    public function store() { $m = new KeunggulanModel(); $m->insert($this->request->getPost()); return redirect()->to('/admin/keunggulan'); }
    public function edit($id) { $m = new KeunggulanModel(); echo view('admin/layout/header',['title'=>'Edit Keunggulan']); echo view('admin/keunggulan/edit',['row'=>$m->find($id)]); echo view('admin/layout/footer'); }
    public function update($id) { $m = new KeunggulanModel(); $m->update($id, $this->request->getPost()); return redirect()->to('/admin/keunggulan'); }
    public function delete($id) { $m = new KeunggulanModel(); $m->delete($id); return redirect()->to('/admin/keunggulan'); }
}""",

    # 2. View Index (Tabel List)
    "app/Views/admin/keunggulan/index.php": r"""<div class="d-flex justify-content-between align-items-center mb-3"><h2>Data Keunggulan Toko</h2><a href="/admin/keunggulan/create" class="btn btn-primary"><i class="bi bi-plus-circle me-1"></i>Tambah Data</a></div>
<div class="card shadow-sm border-0"><div class="card-body"><table class="table table-striped table-hover"><thead><tr class="table-dark">
<th>ID</th><th>Icon</th><th>Judul</th><th>Deskripsi</th><th width="150" class="text-center">Aksi</th></tr></thead><tbody>
<?php foreach($data as $row): ?><tr><td><?= $row['id_keunggulan'] ?></td><td><i class="bi <?= esc($row['icon']) ?> fs-4"></i></td><td class="fw-bold"><?= esc($row['judul']) ?></td><td><?= esc($row['deskripsi']) ?></td><td class="text-center">
<a href="/admin/keunggulan/edit/<?= $row['id_keunggulan'] ?>" class="btn btn-warning btn-sm" title="Edit"><i class="bi bi-pencil"></i></a> 
<a href="/admin/keunggulan/delete/<?= $row['id_keunggulan'] ?>" class="btn btn-danger btn-sm" onclick="return confirm('Yakin ingin menghapus?')" title="Hapus"><i class="bi bi-trash"></i></a>
</td></tr><?php endforeach; ?></tbody></table></div></div>""",

    # 3. View Create (Form Tambah)
    "app/Views/admin/keunggulan/create.php": r"""<h2>Tambah Keunggulan</h2><div class="card shadow-sm border-0 p-4 mt-3"><form action="/admin/keunggulan/store" method="post">
<div class="mb-3"><label class="fw-bold">Judul Keunggulan (Misal: Gratis Ongkir)</label><input type="text" name="judul" class="form-control" required></div>
<div class="mb-3"><label class="fw-bold">Deskripsi Singkat</label><textarea name="deskripsi" class="form-control" rows="2" required></textarea></div>
<div class="mb-3"><label class="fw-bold">Class Icon Bootstrap (Misal: bi-truck, bi-whatsapp, bi-shield-check)</label><input type="text" name="icon" class="form-control" placeholder="Contoh: bi-star-fill" required></div>
<button type="submit" class="btn btn-success"><i class="bi bi-save me-1"></i>Simpan Data</button> <a href="/admin/keunggulan" class="btn btn-secondary">Batal</a></form></div>""",

    # 4. View Edit (Form Update)
    "app/Views/admin/keunggulan/edit.php": r"""<h2>Edit Keunggulan</h2><div class="card shadow-sm border-0 p-4 mt-3"><form action="/admin/keunggulan/update/<?= $row['id_keunggulan'] ?>" method="post">
<div class="mb-3"><label class="fw-bold">Judul Keunggulan</label><input type="text" name="judul" class="form-control" value="<?= esc($row['judul']) ?>" required></div>
<div class="mb-3"><label class="fw-bold">Deskripsi Singkat</label><textarea name="deskripsi" class="form-control" rows="2" required><?= esc($row['deskripsi']) ?></textarea></div>
<div class="mb-3"><label class="fw-bold">Class Icon Bootstrap</label><input type="text" name="icon" class="form-control" value="<?= esc($row['icon']) ?>" required></div>
<button type="submit" class="btn btn-success"><i class="bi bi-save me-1"></i>Update Data</button> <a href="/admin/keunggulan" class="btn btn-secondary">Batal</a></form></div>"""
}

for path, content in keunggulan_files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
print("Controller dan View Keunggulan berhasil dibuat!")