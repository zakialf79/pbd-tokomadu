import os

files = {
    # 1. MODELS TRANSAKSI
    "app/Models/PelangganModel.php": r"""<?php namespace App\Models; use CodeIgniter\Model; class PelangganModel extends Model { protected $table = 'Pelanggan'; protected $primaryKey = 'id_pelanggan'; protected $allowedFields = ['nama_pelanggan', 'no_telepon', 'alamat_pelanggan']; }""",
    "app/Models/PesananModel.php": r"""<?php namespace App\Models; use CodeIgniter\Model; class PesananModel extends Model { protected $table = 'Pesanan'; protected $primaryKey = 'id_pesanan'; protected $allowedFields = ['id_pelanggan', 'id_pengiriman', 'id_pembayaran', 'catatan_pesanan', 'total_pesanan', 'berat', 'status']; }""",
    "app/Models/DetailPesananModel.php": r"""<?php namespace App\Models; use CodeIgniter\Model; class DetailPesananModel extends Model { protected $table = 'Detail_Pesanan'; protected $primaryKey = 'id_detail'; protected $allowedFields = ['id_pesanan', 'id_produk', 'kuantitas', 'harga_satuan']; }""",

    # 2. CONTROLLER CHECKOUT (Menyimpan data ke MySQL, lalu mengirim link WA)
    "app/Controllers/Checkout.php": r"""<?php namespace App\Controllers; use App\Models\PelangganModel; use App\Models\PesananModel; use App\Models\DetailPesananModel; use App\Models\ProdukModel; use App\Models\ProfilTokoModel;
class Checkout extends BaseController {
    public function proses() {
        $pelangganModel = new PelangganModel(); $pesananModel = new PesananModel(); $detailModel = new DetailPesananModel(); $produkModel = new ProdukModel();
        
        // 1. Cek atau Simpan Pelanggan (Berdasarkan No HP)
        $no_telepon = $this->request->getPost('no_telepon');
        $pelanggan = $pelangganModel->where('no_telepon', $no_telepon)->first();
        if(!$pelanggan) {
            $pelangganModel->insert(['nama_pelanggan' => $this->request->getPost('nama_pelanggan'), 'no_telepon' => $no_telepon, 'alamat_pelanggan' => $this->request->getPost('alamat')]);
            $id_pelanggan = $pelangganModel->getInsertID();
        } else {
            $pelangganModel->update($pelanggan['id_pelanggan'], ['nama_pelanggan' => $this->request->getPost('nama_pelanggan'), 'alamat_pelanggan' => $this->request->getPost('alamat')]);
            $id_pelanggan = $pelanggan['id_pelanggan'];
        }

        // 2. Simpan Pesanan (Status Otomatis Pending)
        $pesananModel->insert(['id_pelanggan' => $id_pelanggan, 'id_pengiriman' => $this->request->getPost('id_pengiriman'), 'id_pembayaran' => $this->request->getPost('id_pembayaran'), 'catatan_pesanan' => $this->request->getPost('catatan'), 'total_pesanan' => $this->request->getPost('harga'), 'berat' => 1000, 'status' => 'Pending']);
        $id_pesanan = $pesananModel->getInsertID();

        // 3. Simpan Detail Pesanan
        $detailModel->insert(['id_pesanan' => $id_pesanan, 'id_produk' => $this->request->getPost('id_produk'), 'kuantitas' => 1, 'harga_satuan' => $this->request->getPost('harga')]);

        // 4. Siapkan Link WhatsApp
        $profil = (new ProfilTokoModel())->first();
        $no_wa = $profil['whatsapp'] ?? '';
        if(substr($no_wa, 0, 1) == '0') { $no_wa = '62' . substr($no_wa, 1); }
        
        $text = "Halo Admin, saya ada pesanan baru (Order ID: #".$id_pesanan.")%0A%0A🛍️ *".$this->request->getPost('nama_produk')."*%0A💰 Total: Rp ".number_format($this->request->getPost('harga'),0,',','.')."%0A%0A*Pengiriman:*%0A👤 ".$this->request->getPost('nama_pelanggan')."%0A📞 ".$no_telepon."%0A📍 ".$this->request->getPost('alamat')."%0A";
        if($this->request->getPost('catatan') != '') { $text .= "📝 Catatan: ".$this->request->getPost('catatan')."%0A"; }
        $text .= "%0A📦 Kirim via: ".$this->request->getPost('nama_kirim')."%0A💳 Bayar via: ".$this->request->getPost('nama_bayar')."%0A%0AMohon konfirmasi tagihannya.";
        
        return $this->response->setJSON(['status' => 'success', 'wa_link' => 'https://wa.me/'.$no_wa.'?text='.$text]);
    }
}""",

    # 3. CONTROLLER ADMIN PESANAN (Melihat & Mengubah Status)
    "app/Controllers/Admin/Pesanan.php": r"""<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\PesananModel; 
class Pesanan extends BaseController {
    public function index() { 
        $db = \Config\Database::connect();
        $builder = $db->table('Pesanan p')->select('p.*, pl.nama_pelanggan, pl.no_telepon, pr.nama_produk, k.metode_pengiriman, b.metode_pembayaran')->join('Pelanggan pl', 'p.id_pelanggan = pl.id_pelanggan')->join('Detail_Pesanan dp', 'p.id_pesanan = dp.id_pesanan', 'left')->join('Produk pr', 'dp.id_produk = pr.id_produk', 'left')->join('Pengiriman k', 'p.id_pengiriman = k.id_pengiriman', 'left')->join('Pembayaran b', 'p.id_pembayaran = b.id_pembayaran', 'left')->orderBy('p.tanggal_pesanan', 'DESC');
        echo view('admin/layout/header',['title'=>'Data Pesanan']); echo view('admin/pesanan/index',['pesanan'=>$builder->get()->getResultArray()]); echo view('admin/layout/footer'); 
    }
    public function updateStatus($id) { (new PesananModel())->update($id, ['status' => $this->request->getPost('status')]); return redirect()->to('/admin/pesanan'); }
    public function hapus($id) { $db = \Config\Database::connect(); $db->table('Detail_Pesanan')->where('id_pesanan', $id)->delete(); (new PesananModel())->delete($id); return redirect()->to('/admin/pesanan'); }
}""",

    # 4. VIEW ADMIN PESANAN (Tabel dengan fitur badge warna dan ubah status)
    "app/Views/admin/pesanan/index.php": r"""<div class="d-flex justify-content-between align-items-center mb-3"><h2>Daftar Pesanan Pelanggan</h2></div>
<div class="card shadow-sm border-0"><div class="card-body"><div class="table-responsive"><table class="table table-striped table-hover align-middle"><thead><tr class="table-dark"><th>Order ID</th><th>Tanggal</th><th>Pelanggan</th><th>Produk</th><th>Total</th><th>Status</th><th>Aksi</th></tr></thead><tbody>
<?php foreach($pesanan as $p): 
    $badge = ($p['status']=='Pending') ? 'bg-warning text-dark' : (($p['status']=='Lunas') ? 'bg-success' : 'bg-danger');
?>
<tr><td><span class="fw-bold">#<?= $p['id_pesanan'] ?></span></td>
<td class="small"><?= date('d M Y, H:i', strtotime($p['tanggal_pesanan'])) ?></td>
<td><span class="fw-bold d-block"><?= esc($p['nama_pelanggan']) ?></span><small class="text-muted"><i class="bi bi-whatsapp"></i> <?= esc($p['no_telepon']) ?></small></td>
<td class="small"><?= esc($p['nama_produk']) ?><br><span class="text-muted"><i class="bi bi-truck"></i> <?= esc($p['metode_pengiriman']) ?> | <i class="bi bi-wallet2"></i> <?= esc($p['metode_pembayaran']) ?></span></td>
<td class="fw-bold text-success">Rp <?= number_format($p['total_pesanan'],0,',','.') ?></td>
<td><span class="badge <?= $badge ?>"><?= $p['status'] ?></span></td>
<td>
    <form action="/admin/pesanan/status/<?= $p['id_pesanan'] ?>" method="post" class="d-inline-flex gap-1">
        <select name="status" class="form-select form-select-sm" onchange="this.form.submit()">
            <option value="Pending" <?= $p['status']=='Pending'?'selected':'' ?>>Pending</option>
            <option value="Lunas" <?= $p['status']=='Lunas'?'selected':'' ?>>Lunas</option>
            <option value="Batal" <?= $p['status']=='Batal'?'selected':'' ?>>Batal</option>
        </select>
    </form>
    <a href="/admin/pesanan/hapus/<?= $p['id_pesanan'] ?>" class="btn btn-sm btn-danger ms-1" onclick="return confirm('Hapus pesanan ini secara permanen?')"><i class="bi bi-trash"></i></a>
</td></tr><?php endforeach; ?>
<?php if(empty($pesanan)): ?><tr><td colspan="7" class="text-center text-muted py-4">Belum ada pesanan masuk.</td></tr><?php endif; ?>
</tbody></table></div></div></div>""",

    # 5. SIDEBAR ADMIN (Menambahkan Menu Pesanan dengan Badge Alert Pura-pura)
    "app/Views/admin/layout/header.php": r"""<!DOCTYPE html><html lang="id"><head><title><?= $title ?></title><link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.1/font/bootstrap-icons.css"></head><body class="bg-light"><div class="container-fluid"><div class="row"><div class="col-md-3 col-lg-2 bg-dark text-white min-vh-100 p-3 shadow"><h4 class="text-center fw-bold text-warning mb-4"><i class="bi bi-hexagon-fill me-2"></i>Admin Panel</h4><ul class="nav flex-column gap-2"><li class="nav-item"><a class="nav-link text-white" href="/admin/dashboard"><i class="bi bi-speedometer2 me-2"></i> Dashboard</a></li><li class="nav-item"><a class="nav-link text-warning fw-bold bg-secondary bg-opacity-25 rounded" href="/admin/pesanan"><i class="bi bi-cart-check me-2"></i> Data Pesanan</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/banner"><i class="bi bi-images me-2"></i> Banner</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/keunggulan"><i class="bi bi-star me-2"></i> Keunggulan</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/kategori"><i class="bi bi-tags me-2"></i> Kategori</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/produk"><i class="bi bi-box-seam me-2"></i> Produk</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/pengiriman"><i class="bi bi-truck me-2"></i> Pengiriman</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/pembayaran"><i class="bi bi-wallet2 me-2"></i> Pembayaran</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/kontak"><i class="bi bi-person-lines-fill me-2"></i> Data Kontak</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/profil"><i class="bi bi-shop me-2"></i> Profil Toko</a></li><li class="nav-item mt-5"><a class="nav-link text-danger" href="/admin/logout"><i class="bi bi-box-arrow-left me-2"></i> Logout</a></li></ul></div><div class="col-md-9 col-lg-10 p-4">""",
    
    # 6. UPDATE HOME (Untuk menambahkan ID ke tombol Buy Now agar dikirim ke checkout)
    "app/Views/home/index.php": r"""
<?php $keunggulan = (new \App\Models\KeunggulanModel())->findAll(); $tema = (new \App\Models\ProfilTokoModel())->first(); ?>
<?php if (empty($keyword)) : ?>
    <?php if (!empty($banners)) : ?><?php foreach ($banners as $b) : ?><div class="container mt-4 mb-4"><img src="/assets/images/<?= esc($b['gambar']) ?>" class="img-fluid rounded shadow-sm w-100"></div><?php endforeach; ?><?php endif; ?>
<?php else : ?>
    <div class="container mt-4 mb-4"><div class="d-flex justify-content-between align-items-center bg-white p-3 rounded shadow-sm border border-light"><h5 class="mb-0 text-dark fw-normal">Hasil untuk "<?= esc($keyword) ?>"</h5></div></div>
<?php endif; ?>
<div class="container mt-4 mb-5" id="katalog">
    <?php if (empty($keyword)) : ?><h3 class="fw-bold mb-4">Semua Produk</h3><?php endif; ?>
    <div class="row">
        <?php if (!empty($produks)) : ?>
            <?php foreach ($produks as $p) : ?>
                <div class="col-lg-3 col-md-4 col-6 mb-4">
                    <div class="card h-100 shadow-sm border-0 rounded-3 overflow-hidden">
                        <div class="bg-light p-3 text-center"><img src="/assets/images/<?= esc($p['gambar'] ?? 'placeholder.jpg') ?>" class="img-fluid" style="max-height: 200px; object-fit: contain;"></div>
                        <div class="card-body d-flex flex-column">
                            <h6 class="card-title fw-bold text-dark flex-grow-1"><?= esc($p['nama_produk']) ?></h6>
                            <p class="card-text text-success fw-bold mb-3">Rp <?= number_format($p['harga'], 0, ',', '.') ?></p>
                            <button class="btn btn-tokomadu w-100 rounded-pill fw-bold" data-bs-toggle="offcanvas" data-bs-target="#offcanvasPesanan" onclick="siapkanPesanan('<?= $p['id_produk'] ?>', '<?= esc($p['nama_produk']) ?>', '<?= $p['harga'] ?>', '<?= esc($p['gambar'] ?? 'placeholder.jpg') ?>')">BUY NOW</button>
                        </div>
                    </div>
                </div>
            <?php endforeach; ?>
        <?php endif; ?>
    </div>
</div>
""",

    # 7. FOOTER (Membungkus Form & Menggunakan AJAX API (Fetch) untuk save ke DB sblm buka WA)
    "app/Views/layout/footer.php": r"""
<?php 
$profil = (new \App\Models\ProfilTokoModel())->first(); $kontak = (new \App\Models\KontakModel())->findAll(); $metodeBayar = (new \App\Models\PembayaranModel())->findAll(); $metodeKirim = (new \App\Models\PengirimanModel())->findAll(); $keunggulan = (new \App\Models\KeunggulanModel())->findAll(); $warnaJudul = $profil['warna_header'] ?? '#558b2f'; 
?>
</div>
<div class="offcanvas offcanvas-end shadow" tabindex="-1" id="offcanvasPesanan" aria-labelledby="offcanvasPesananLabel" style="width: 400px; background-color: #f8f9fa;">
    <div class="offcanvas-header bg-white border-bottom"><h5 class="offcanvas-title fw-bold text-dark" id="offcanvasPesananLabel">Pesanan</h5><button type="button" class="btn-close" data-bs-dismiss="offcanvas"></button></div>
    <div class="offcanvas-body p-3 d-flex flex-column" style="overflow-y: auto;">
        
        <div class="bg-white p-3 rounded shadow-sm mb-3 d-flex align-items-center gap-3 border"><img id="cart-img" src="/assets/images/placeholder.jpg" width="60" height="60" class="rounded object-fit-cover border"><div><h6 id="cart-nama" class="fw-bold mb-1" style="font-size: 0.9rem;">Pilih produk</h6><span id="cart-harga" class="text-success fw-bold small">Rp 0</span></div><input type="hidden" id="input-id-produk"><input type="hidden" id="input-produk"><input type="hidden" id="input-harga"></div>
        <div class="bg-white p-3 rounded shadow-sm mb-3 border">
            <div class="mb-3"><label class="small text-muted mb-1">Nama Lengkap</label><input type="text" id="wa_nama" class="form-control form-control-sm border-0 border-bottom rounded-0 px-0 shadow-none" required></div>
            <div class="mb-3"><label class="small text-muted mb-1">No WhatsApp (Misal: 0812...)</label><input type="number" id="wa_hp" class="form-control form-control-sm border-0 border-bottom rounded-0 px-0 shadow-none" required></div>
            <div class="mb-3"><label class="small text-muted mb-1">Alamat Lengkap</label><textarea id="wa_alamat" class="form-control form-control-sm border-0 border-bottom rounded-0 px-0 shadow-none" rows="2" required></textarea></div>
            <div class="mb-1"><label class="small text-muted mb-1">Catatan</label><input type="text" id="wa_catatan" class="form-control form-control-sm border-0 border-bottom rounded-0 px-0 shadow-none"></div>
        </div>
        <div class="accordion accordion-flush border rounded mb-3 shadow-sm bg-white" id="accordionCheckout">
            <div class="accordion-item"><h2 class="accordion-header"><button class="accordion-button collapsed py-2 text-dark small" type="button" data-bs-toggle="collapse" data-bs-target="#colKirim"><i class="bi bi-box-seam me-2 text-muted"></i> Metode Pengiriman</button></h2><div id="colKirim" class="accordion-collapse collapse" data-bs-parent="#accordionCheckout"><div class="accordion-body p-2 bg-light"><?php foreach($metodeKirim as $k): ?>
                <label class="d-flex justify-content-between align-items-center p-2 mb-2 bg-white border rounded w-100" style="cursor:pointer;"><div class="d-flex align-items-start gap-2"><input class="form-check-input mt-1" type="radio" name="pilih_kirim" value="<?= $k['id_pengiriman'] ?>" data-nama="<?= esc($k['metode_pengiriman']) ?>"><div><div class="text-success fw-bold" style="font-size: 0.85rem;"><?= esc($k['metode_pengiriman']) ?></div><div class="text-dark" style="font-size: 0.75rem;"><?= esc($k['keterangan_pengiriman']) ?></div></div></div><?php if(!empty($k['logo'])): ?><img src="/assets/images/<?= esc($k['logo']) ?>" height="20" class="ms-2"><?php endif; ?></label>
            <?php endforeach; ?></div></div></div>
            <div class="accordion-item"><h2 class="accordion-header"><button class="accordion-button collapsed py-2 text-dark small" type="button" data-bs-toggle="collapse" data-bs-target="#colBayar"><i class="bi bi-wallet2 me-2 text-muted"></i> Metode Pembayaran</button></h2><div id="colBayar" class="accordion-collapse collapse" data-bs-parent="#accordionCheckout"><div class="accordion-body p-2 bg-light"><?php foreach($metodeBayar as $b): ?>
                <label class="d-flex justify-content-between align-items-center p-2 mb-2 bg-white border rounded w-100" style="cursor:pointer;"><div class="d-flex align-items-start gap-2"><input class="form-check-input mt-1" type="radio" name="pilih_bayar" value="<?= $b['id_pembayaran'] ?>" data-nama="<?= esc($b['metode_pembayaran']) ?>"><div><div class="text-success fw-bold" style="font-size: 0.85rem;"><?= esc($b['metode_pembayaran']) ?></div><div class="text-dark" style="font-size: 0.75rem;"><?= esc($b['keterangan_pembayaran']) ?></div></div></div><?php if(!empty($b['logo'])): ?><img src="/assets/images/<?= esc($b['logo']) ?>" height="20" class="ms-2"><?php endif; ?></label>
            <?php endforeach; ?></div></div></div>
        </div>
        <div class="mt-auto bg-white p-3 border rounded shadow-sm"><div class="d-flex justify-content-between mb-3"><span class="text-muted small">Total Pembayaran</span><span class="fw-bold text-success" id="cart-total">Rp 0</span></div>
        <button type="button" id="btn-checkout" onclick="prosesCheckout()" class="btn w-100 fw-bold py-2 rounded text-white d-flex justify-content-center align-items-center gap-2" style="background-color: #25D366;"><i class="bi bi-whatsapp fs-5"></i> Checkout & Kirim WA</button></div>
    </div>
</div>

<div class="py-5 text-white" style="background-color: <?= esc($profil['warna_header'] ?? '#558b2f') ?>;"><div class="container"><div class="row"><?php foreach($keunggulan as $k): ?><div class="col-md-4 d-flex align-items-start mb-3 mb-md-0"><img src="/assets/images/<?= esc($k['icon']) ?>" height="50" class="me-3 object-fit-contain" onerror="this.src='/assets/images/placeholder.jpg'"><div><h6 class="fw-bold mb-1"><?= esc($k['judul']) ?></h6><small style="opacity: 0.9;"><?= esc($k['deskripsi']) ?></small></div></div><?php endforeach; ?></div></div></div>
<footer class="pt-5 pb-4 bg-white border-top"><div class="container"><div class="row"><div class="col-md-6 mb-4 pe-md-5"><h5 class="fw-bold mb-4" style="color: <?= $warnaJudul ?>;">Tentang TokoMadu.com</h5><div class="text-secondary small" style="line-height: 1.8;"><?= $profil['tentang_toko'] ?? 'Distributor madu...' ?></div><p class="text-secondary small mt-4"><i class="bi bi-geo-alt-fill text-warning me-2"></i> <?= esc($profil['alamat'] ?? '-') ?></p></div><div class="col-md-6 mb-4 ps-md-5 border-start"><h5 class="fw-bold mb-4" style="color: <?= $warnaJudul ?>;">Hubungi Kami</h5><ul class="list-unstyled text-secondary small" style="line-height: 2;"><?php foreach($kontak as $k): ?><li><i class="bi bi-check2-circle me-2 text-success"></i> <strong><?= esc($k['nama_kontak']) ?>:</strong> <?= esc($k['keterangan_kontak']) ?></li><?php endforeach; ?></ul></div></div><hr class="border-secondary opacity-25 mt-4 mb-4"><div class="d-flex flex-column flex-md-row align-items-center justify-content-between"><div class="d-flex align-items-center mb-3 mb-md-0"><span class="fw-bold me-3 text-dark">Metode Pembayaran :</span><div class="d-flex flex-wrap gap-2"><?php foreach($metodeBayar as $b): ?><div class="border px-3 py-1 rounded bg-white text-dark d-flex align-items-center" style="font-size: 0.8rem;"><?php if(!empty($b['logo'])): ?><img src="/assets/images/<?= esc($b['logo']) ?>" height="15" class="me-2"><?php endif; ?><?= esc($b['metode_pembayaran']) ?></div><?php endforeach; ?></div></div><div class="text-muted small">&copy; <?= date('Y') ?> — Toko Madu Murni dan Herbal Alami</div></div></div></footer>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>

<script>
    function siapkanPesanan(id, nama, harga, gambar) { 
        document.getElementById('input-id-produk').value = id; document.getElementById('input-produk').value = nama; document.getElementById('input-harga').value = harga; 
        document.getElementById('cart-nama').innerText = nama; document.getElementById('cart-harga').innerText = 'Rp ' + parseInt(harga).toLocaleString('id-ID'); document.getElementById('cart-total').innerText = 'Rp ' + parseInt(harga).toLocaleString('id-ID'); document.getElementById('cart-img').src = '/assets/images/' + gambar; 
    }
    
    function prosesCheckout() { 
        let id_produk = document.getElementById('input-id-produk').value; let nama_produk = document.getElementById('input-produk').value; let harga = document.getElementById('input-harga').value;
        let nama = document.getElementById('wa_nama').value; let no_hp = document.getElementById('wa_hp').value; let alamat = document.getElementById('wa_alamat').value; let catatan = document.getElementById('wa_catatan').value; 
        let opsiKirim = document.querySelector('input[name="pilih_kirim"]:checked'); let opsiBayar = document.querySelector('input[name="pilih_bayar"]:checked'); 
        
        if(id_produk === '') { alert('Pilih produk dulu!'); return; } 
        if(nama === '' || no_hp === '' || alamat === '') { alert('Lengkapi Form Data Diri!'); return; } 
        if(!opsiKirim || !opsiBayar) { alert('Pilih Metode Kirim & Bayar!'); return; } 
        
        let btn = document.getElementById('btn-checkout');
        btn.innerHTML = '<span class="spinner-border spinner-border-sm"></span> Memproses...'; btn.disabled = true;

        let formData = new FormData();
        formData.append('id_produk', id_produk); formData.append('nama_produk', nama_produk); formData.append('harga', harga);
        formData.append('nama_pelanggan', nama); formData.append('no_telepon', no_hp); formData.append('alamat', alamat); formData.append('catatan', catatan);
        formData.append('id_pengiriman', opsiKirim.value); formData.append('nama_kirim', opsiKirim.getAttribute('data-nama'));
        formData.append('id_pembayaran', opsiBayar.value); formData.append('nama_bayar', opsiBayar.getAttribute('data-nama'));

        fetch('/checkout/proses', { method: 'POST', body: formData })
        .then(response => response.json())
        .then(data => {
            if(data.status === 'success') {
                window.open(data.wa_link, '_blank');
                location.reload();
            }
        });
    }
</script>
</body></html>"""
}

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
print("Sistem Order Full Otomatis dengan Fetch API Berhasil Dipasang!")