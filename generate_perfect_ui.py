import os

files = {
    # 1. Bersihkan Model & Controller Profil Toko
    "app/Models/ProfilTokoModel.php": r"""<?php namespace App\Models; use CodeIgniter\Model; class ProfilTokoModel extends Model { protected $table = 'Profil_Toko'; protected $primaryKey = 'id_profil'; protected $allowedFields = ['tentang_toko', 'alamat', 'warna_header', 'warna_footer']; }""",
    "app/Controllers/Admin/Profil.php": r"""<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\ProfilTokoModel; class Profil extends BaseController { public function index() { $model = new ProfilTokoModel(); echo view('admin/layout/header', ['title'=>'Profil & Tema']); echo view('admin/profil/edit', ['profil' => $model->first()]); echo view('admin/layout/footer'); } public function update() { $model = new ProfilTokoModel(); $id = $this->request->getPost('id_profil'); $data = ['tentang_toko' => $this->request->getPost('tentang_toko'), 'alamat' => $this->request->getPost('alamat'), 'warna_header' => $this->request->getPost('warna_header'), 'warna_footer' => $this->request->getPost('warna_footer')]; if($id) { $model->update($id, $data); } else { $model->insert($data); } return redirect()->to('/admin/profil'); } }""",
    
    # 2. View Admin Profil (Tanpa Kontak & Keunggulan)
    "app/Views/admin/profil/edit.php": r"""<h3>Update Profil & Tema Toko</h3><div class="card p-4 shadow-sm border-0"><form action="/admin/profil/update" method="post"><input type="hidden" name="id_profil" value="<?= $profil['id_profil'] ?? '' ?>"><div class="row mb-4"><div class="col-md-6"><div class="card bg-light border-0 p-3"><label class="fw-bold mb-2"><i class="bi bi-palette me-2"></i>Warna Tema Utama</label><input type="color" name="warna_header" class="form-control form-control-color w-100" value="<?= esc($profil['warna_header'] ?? '#558b2f') ?>"></div></div></div><div class="mb-3"><label class="fw-bold">Tentang Toko / Sejarah</label><textarea name="tentang_toko" id="editor_tentang" class="form-control" rows="5"><?= $profil['tentang_toko'] ?? '' ?></textarea></div><div class="mb-3"><label class="fw-bold">Alamat Fisik</label><textarea name="alamat" class="form-control" rows="2"><?= esc($profil['alamat'] ?? '') ?></textarea></div><button type="submit" class="btn btn-success mt-3 btn-lg w-100"><i class="bi bi-save me-1"></i> Simpan Profil</button></form></div><script src="https://cdn.ckeditor.com/4.22.1/standard/ckeditor.js"></script><script>CKEDITOR.replace('editor_tentang', {versionCheck: false});</script>""",

    # 3. Model Keunggulan
    "app/Models/KeunggulanModel.php": r"""<?php namespace App\Models; use CodeIgniter\Model; class KeunggulanModel extends Model { protected $table = 'Keunggulan'; protected $primaryKey = 'id_keunggulan'; protected $allowedFields = ['judul', 'deskripsi', 'icon']; }""",

    # 4. Tambah Menu Keunggulan di Sidebar Admin (Header)
    "app/Views/admin/layout/header.php": r"""<!DOCTYPE html><html lang="id"><head><title><?= $title ?></title><link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.1/font/bootstrap-icons.css"></head><body class="bg-light"><div class="container-fluid"><div class="row"><div class="col-md-3 col-lg-2 bg-dark text-white min-vh-100 p-3 shadow"><h4 class="text-center fw-bold text-warning mb-4"><i class="bi bi-hexagon-fill me-2"></i>Admin Panel</h4><ul class="nav flex-column gap-2"><li class="nav-item"><a class="nav-link text-white" href="/admin/dashboard"><i class="bi bi-speedometer2 me-2"></i> Dashboard</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/banner"><i class="bi bi-images me-2"></i> Banner</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/keunggulan"><i class="bi bi-star me-2"></i> Keunggulan</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/kategori"><i class="bi bi-tags me-2"></i> Kategori</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/produk"><i class="bi bi-box-seam me-2"></i> Produk</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/pengiriman"><i class="bi bi-truck me-2"></i> Pengiriman</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/pembayaran"><i class="bi bi-wallet2 me-2"></i> Pembayaran</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/kontak"><i class="bi bi-person-lines-fill me-2"></i> Data Kontak</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/profil"><i class="bi bi-shop me-2"></i> Profil Toko</a></li><li class="nav-item mt-5"><a class="nav-link text-danger" href="/admin/logout"><i class="bi bi-box-arrow-left me-2"></i> Logout</a></li></ul></div><div class="col-md-9 col-lg-10 p-4">""",

    # 5. Halaman Depan (Menampilkan Banner Keunggulan Hijau)
    "app/Views/home/index.php": r"""
<?php $keunggulan = (new \App\Models\KeunggulanModel())->findAll(); $tema = (new \App\Models\ProfilTokoModel())->first(); ?>
<?php if (empty($keyword)) : ?>
    <div class="py-4 text-white" style="background-color: <?= esc($tema['warna_header'] ?? '#558b2f') ?>;">
        <div class="container">
            <div class="row">
                <?php foreach($keunggulan as $k): ?>
                <div class="col-md-4 d-flex align-items-start mb-3 mb-md-0">
                    <i class="bi <?= esc($k['icon']) ?> fs-1 me-3 opacity-75"></i>
                    <div>
                        <h6 class="fw-bold mb-1"><?= esc($k['judul']) ?></h6>
                        <small style="opacity: 0.9;"><?= esc($k['deskripsi']) ?></small>
                    </div>
                </div>
                <?php endforeach; ?>
            </div>
        </div>
    </div>
    
    <?php if (!empty($banners)) : ?>
        <?php foreach ($banners as $b) : ?>
            <div class="container mt-4 mb-4"><img src="/assets/images/<?= esc($b['gambar']) ?>" class="img-fluid rounded shadow-sm w-100"></div>
        <?php endforeach; ?>
    <?php endif; ?>
<?php else : ?>
    <div class="container mt-4 mb-4"><div class="d-flex justify-content-between align-items-center bg-white p-3 rounded shadow-sm border border-light"><h5 class="mb-0 text-dark fw-normal">Hasil untuk "<?= esc($keyword) ?>"</h5></div></div>
<?php endif; ?>

<div class="container mt-5" id="katalog">
    <div class="row">
        <?php if (!empty($produks)) : ?>
            <?php foreach ($produks as $p) : ?>
                <div class="col-lg-3 col-md-4 col-6 mb-4">
                    <div class="card h-100 shadow-sm border-0 rounded-3 overflow-hidden">
                        <div class="bg-light p-3 text-center"><img src="/assets/images/<?= esc($p['gambar'] ?? 'placeholder.jpg') ?>" class="img-fluid" style="max-height: 200px; object-fit: contain;"></div>
                        <div class="card-body d-flex flex-column">
                            <h6 class="card-title fw-bold text-dark flex-grow-1"><?= esc($p['nama_produk']) ?></h6>
                            <p class="card-text text-success fw-bold mb-3">Rp <?= number_format($p['harga'], 0, ',', '.') ?></p>
                            <button class="btn btn-tokomadu w-100 rounded-pill fw-bold" data-bs-toggle="offcanvas" data-bs-target="#offcanvasPesanan">BUY NOW</button>
                        </div>
                    </div>
                </div>
            <?php endforeach; ?>
        <?php endif; ?>
    </div>
</div>
""",

    # 6. Footer (Background Putih, Judul Hijau, Ambil dari tabel Kontak & Profil)
    "app/Views/layout/footer.php": r"""
<?php 
$profil = (new \App\Models\ProfilTokoModel())->first(); 
$kontak = (new \App\Models\KontakModel())->findAll(); 
$metodeBayar = (new \App\Models\PembayaranModel())->findAll(); 
$warnaJudul = $profil['warna_header'] ?? '#558b2f';
?>
</div> <footer class="mt-5 pt-5 pb-4 bg-white border-top">
    <div class="container">
        <div class="row">
            <div class="col-md-6 mb-4 pe-md-5">
                <h5 class="fw-bold mb-4" style="color: <?= $warnaJudul ?>;">Tentang TokoMadu.com</h5>
                <div class="text-secondary small" style="line-height: 1.8; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;">
                    <?= $profil['tentang_toko'] ?? 'Distributor madu...' ?>
                </div>
                <p class="text-secondary small mt-4">
                    <i class="bi bi-geo-alt-fill text-warning me-2"></i> <?= esc($profil['alamat'] ?? '-') ?>
                </p>
            </div>
            
            <div class="col-md-6 mb-4 ps-md-5 border-start">
                <h5 class="fw-bold mb-4" style="color: <?= $warnaJudul ?>;">Hubungi Kami</h5>
                <ul class="list-unstyled text-secondary small" style="line-height: 2;">
                    <?php foreach($kontak as $k): ?>
                        <li><i class="bi bi-check2-circle me-2 text-success"></i> <strong><?= esc($k['nama_kontak']) ?>:</strong> <?= esc($k['keterangan_kontak']) ?></li>
                    <?php endforeach; ?>
                </ul>
            </div>
        </div>
        
        <hr class="border-secondary opacity-25 mt-4 mb-4">
        
        <div class="d-flex flex-column flex-md-row align-items-center justify-content-between">
            <div class="d-flex align-items-center mb-3 mb-md-0">
                <span class="fw-bold me-3 text-dark">Metode Pembayaran :</span>
                <div class="d-flex flex-wrap gap-2">
                    <?php foreach($metodeBayar as $b): ?>
                        <div class="border px-3 py-1 rounded bg-white text-dark d-flex align-items-center" style="font-size: 0.8rem;">
                            <?php if(!empty($b['logo'])): ?><img src="/assets/images/<?= esc($b['logo']) ?>" height="15" class="me-2"><?php endif; ?>
                            <?= esc($b['metode_pembayaran']) ?>
                        </div>
                    <?php endforeach; ?>
                </div>
            </div>
            
            <div class="text-muted small">
                &copy; <?= date('Y') ?> — Toko Madu Murni dan Herbal Alami
            </div>
        </div>
    </div>
</footer>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
</body></html>"""
}

# (Controller Keunggulan karena dilooping di routes, otomatis bisa pakai CRUD generator lama, kita sediakan standar)
import urllib.request
with open("generate_crud_final.py", "r") as f:
    pass # Cukup file yang diatas untuk merombak UI

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
print("Perombakan UI sempurna berhasil dieksekusi!")