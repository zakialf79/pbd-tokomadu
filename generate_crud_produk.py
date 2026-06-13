import os

produk_files = {
    # 1. Controller Produk (Lengkap dengan Edit & Delete)
    "app/Controllers/Admin/Produk.php": r"""<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\ProdukModel; use App\Models\KategoriModel;
class Produk extends BaseController {
    public function index() {
        $produkModel = new ProdukModel();
        echo view('admin/layout/header', ['title'=>'Kelola Produk']); echo view('admin/produk/index', ['produks' => $produkModel->findAll()]); echo view('admin/layout/footer');
    }
    public function create() {
        $kategoriModel = new KategoriModel();
        echo view('admin/layout/header', ['title'=>'Tambah Produk']); echo view('admin/produk/create', ['kategoris' => $kategoriModel->findAll()]); echo view('admin/layout/footer');
    }
    public function store() {
        $produkModel = new ProdukModel();
        $produkModel->insert([
            'id_kategori' => $this->request->getPost('id_kategori'), 'nama_produk' => $this->request->getPost('nama_produk'),
            'gambar' => $this->request->getPost('gambar'),
            'harga' => $this->request->getPost('harga'), 'berat' => $this->request->getPost('berat'), 'deskripsi' => $this->request->getPost('deskripsi')
        ]);
        return redirect()->to('/admin/produk');
    }
    public function edit($id) {
        $produkModel = new ProdukModel(); $kategoriModel = new KategoriModel();
        echo view('admin/layout/header', ['title'=>'Edit Produk']); 
        echo view('admin/produk/edit', ['produk' => $produkModel->find($id), 'kategoris' => $kategoriModel->findAll()]); 
        echo view('admin/layout/footer');
    }
    public function update($id) {
        $produkModel = new ProdukModel();
        $produkModel->update($id, [
            'id_kategori' => $this->request->getPost('id_kategori'), 'nama_produk' => $this->request->getPost('nama_produk'),
            'gambar' => $this->request->getPost('gambar'),
            'harga' => $this->request->getPost('harga'), 'berat' => $this->request->getPost('berat'), 'deskripsi' => $this->request->getPost('deskripsi')
        ]);
        return redirect()->to('/admin/produk');
    }
    public function delete($id) {
        $produkModel = new ProdukModel();
        try { $produkModel->delete($id); } catch (\Exception $e) { session()->setFlashdata('error', 'Gagal menghapus: Produk ini sudah pernah dibeli (ada di tabel Detail Pesanan).'); }
        return redirect()->to('/admin/produk');
    }
}""",

    # 2. View Index (Tambah Tombol Aksi & Format Rupiah)
    "app/Views/admin/produk/index.php": r"""<div class="d-flex justify-content-between align-items-center mb-3"><h2>Data Produk</h2><a href="/admin/produk/create" class="btn btn-primary"><i class="bi bi-plus-circle me-1"></i>Tambah Produk</a></div>
<?php if(session()->getFlashdata('error')): ?><div class="alert alert-danger"><?= session()->getFlashdata('error') ?></div><?php endif; ?>
<div class="card shadow-sm border-0"><div class="card-body"><table class="table table-striped table-hover"><thead><tr class="table-dark"><th>ID</th><th>Nama Produk</th><th>Harga</th><th>Berat</th><th width="150" class="text-center">Aksi</th></tr></thead><tbody>
<?php foreach($produks as $p): ?><tr><td><?= $p['id_produk'] ?></td><td class="fw-bold"><?= esc($p['nama_produk']) ?></td><td>Rp <?= number_format($p['harga'], 0, ',', '.') ?></td><td><?= esc($p['berat']) ?> gr</td><td class="text-center">
<a href="/admin/produk/edit/<?= $p['id_produk'] ?>" class="btn btn-warning btn-sm" title="Edit"><i class="bi bi-pencil"></i></a> 
<a href="/admin/produk/delete/<?= $p['id_produk'] ?>" class="btn btn-danger btn-sm" onclick="return confirm('Yakin ingin menghapus produk ini?')" title="Hapus"><i class="bi bi-trash"></i></a>
</td></tr><?php endforeach; ?></tbody></table></div></div>""",

    # 3. View Edit (Menampilkan Dropdown Kategori secara dinamis)
    "app/Views/admin/produk/edit.php": r"""<h2>Edit Produk</h2><div class="card shadow-sm border-0 p-4 mt-3"><form action="/admin/produk/update/<?= $produk['id_produk'] ?>" method="post">
<div class="row"><div class="col-md-6">
<div class="mb-3"><label class="fw-bold">Kategori</label><select name="id_kategori" class="form-select">
<?php foreach($kategoris as $k): ?>
    <option value="<?= $k['id_kategori'] ?>" <?= ($produk['id_kategori'] == $k['id_kategori']) ? 'selected' : '' ?>><?= esc($k['jenis_kategori']) ?></option>
<?php endforeach; ?>
</select></div>
<div class="mb-3"><label class="fw-bold">Nama Produk</label><input type="text" name="nama_produk" class="form-control" value="<?= esc($produk['nama_produk']) ?>" required></div>
<div class="mb-3"><label class="fw-bold">Nama File Gambar</label><input type="text" name="gambar" class="form-control" value="<?= esc($produk['gambar']) ?>" required></div>
</div><div class="col-md-6">
<div class="mb-3"><label class="fw-bold">Harga (Rp)</label><input type="number" name="harga" class="form-control" value="<?= esc($produk['harga']) ?>" required></div>
<div class="mb-3"><label class="fw-bold">Berat (gram)</label><input type="number" name="berat" class="form-control" value="<?= esc($produk['berat']) ?>" required></div>
<div class="mb-3"><label class="fw-bold">Deskripsi Khasiat</label><textarea name="deskripsi" class="form-control" rows="4"><?= esc($produk['deskripsi']) ?></textarea></div>
</div></div><button type="submit" class="btn btn-success mt-3"><i class="bi bi-save me-1"></i>Update Produk</button> <a href="/admin/produk" class="btn btn-secondary mt-3">Batal</a></form></div>"""
}

for path, content in produk_files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
print("Menu Edit dan Hapus untuk Produk berhasil ditambahkan!")