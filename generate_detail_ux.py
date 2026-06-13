import os

files = {
    # 1. CONTROLLER HOME (Menambahkan fungsi untuk membuka Halaman Detail Produk)
    "app/Controllers/Home.php": r"""<?php namespace App\Controllers; use App\Models\ProdukModel; use App\Models\BannerModel;
class Home extends BaseController {
    public function index() {
        $produkModel = new ProdukModel(); $bannerModel = new BannerModel(); $keyword = $this->request->getGet('q');
        if ($keyword) { $produks = $produkModel->like('nama_produk', $keyword)->findAll(); } else { $produks = $produkModel->findAll(); }
        // Coba ambil kategori untuk search modal
        $db = \Config\Database::connect(); try { $kategori_counts = $db->query("SELECT k.nama_kategori as jenis_kategori, COUNT(p.id_produk) as jumlah FROM Kategori k LEFT JOIN Produk p ON k.id_kategori = p.id_kategori GROUP BY k.id_kategori")->getResultArray(); } catch (\Exception $e) { $kategori_counts = []; }
        $data = ['title' => 'TokoMadu', 'keyword' => $keyword, 'produks' => $produks, 'banners' => $bannerModel->findAll(), 'kategori_counts' => $kategori_counts];
        echo view('layout/header', $data); echo view('home/index', $data); echo view('layout/footer');
    }
    
    public function detail($id) {
        $produkModel = new ProdukModel(); $produk = $produkModel->find($id);
        if (!$produk) { return redirect()->to('/'); } // Jika produk tak ada, kembali ke home
        $db = \Config\Database::connect(); try { $kategori_counts = $db->query("SELECT k.nama_kategori as jenis_kategori, COUNT(p.id_produk) as jumlah FROM Kategori k LEFT JOIN Produk p ON k.id_kategori = p.id_kategori GROUP BY k.id_kategori")->getResultArray(); } catch (\Exception $e) { $kategori_counts = []; }
        $data = ['title' => $produk['nama_produk'], 'produk' => $produk, 'kategori_counts' => $kategori_counts];
        echo view('layout/header', $data); echo view('home/detail', $data); echo view('layout/footer');
    }
}""",

    # 2. HALAMAN DETAIL PRODUK (UI Baru Persis Screenshot)
    "app/Views/home/detail.php": r"""
<div class="container mt-4 mb-5">
    <nav aria-label="breadcrumb" class="mb-4">
        <ol class="breadcrumb small">
            <li class="breadcrumb-item"><a href="/" class="text-success text-decoration-none">Beranda</a></li>
            <li class="breadcrumb-item"><a href="/#katalog" class="text-success text-decoration-none">Produk</a></li>
            <li class="breadcrumb-item active" aria-current="page"><?= esc($produk['nama_produk']) ?></li>
        </ol>
    </nav>

    <div class="row bg-white p-4 p-md-5 rounded shadow-sm border">
        <!-- Foto Produk Kiri -->
        <div class="col-md-5 text-center mb-4 mb-md-0 pe-md-4 border-end">
            <img src="/assets/images/<?= esc($produk['gambar'] ?? 'placeholder.jpg') ?>" class="img-fluid rounded" style="max-height: 400px; object-fit: contain;">
        </div>
        
        <!-- Detail Kanan -->
        <div class="col-md-7 ps-md-4">
            <h3 class="fw-bold text-dark mb-3" style="line-height: 1.4;"><?= esc($produk['nama_produk']) ?></h3>
            <h4 class="text-success fw-bold mb-4">Rp <?= number_format($produk['harga'], 0, ',', '.') ?> <span class="text-muted fs-6 fw-normal">/pcs</span></h4>
            
            <div class="d-flex align-items-center mb-4">
                <span class="me-4 text-muted small">Kuantitas</span>
                <div class="input-group" style="width: 130px;">
                    <button class="btn btn-outline-secondary btn-sm px-3" type="button">-</button>
                    <input type="text" class="form-control form-control-sm text-center bg-white shadow-none" value="1" readonly>
                    <button class="btn btn-outline-secondary btn-sm px-3" type="button">+</button>
                </div>
            </div>
            
            <!-- Tombol Keranjang -->
            <div class="d-flex gap-2 mb-4">
                <button class="btn btn-light border px-3 text-success fs-5"><i class="bi bi-whatsapp"></i></button>
                <button class="btn btn-success flex-grow-1 fw-bold py-2 shadow-sm" data-bs-toggle="offcanvas" data-bs-target="#offcanvasPesanan" onclick="siapkanPesanan('<?= $produk['id_produk'] ?>', '<?= esc($produk['nama_produk']) ?>', '<?= $produk['harga'] ?>', '<?= esc($produk['gambar'] ?? 'placeholder.jpg') ?>')">
                    <i class="bi bi-basket3 me-2"></i> + Tambahkan
                </button>
            </div>
            
            <!-- Placeholder Marketplace -->
            <div class="mb-4 small text-muted">
                atau, checkout via marketplace favorit anda : <br>
                <div class="d-flex gap-2 mt-2">
                    <span class="border rounded p-1"><img src="https://cdn-icons-png.flaticon.com/512/825/825501.png" height="20" style="opacity: 0.5;"></span>
                    <span class="border rounded p-1"><img src="https://cdn-icons-png.flaticon.com/512/825/825510.png" height="20" style="opacity: 0.5;"></span>
                </div>
            </div>

            <hr class="text-muted opacity-25 mt-4 mb-4">
            
            <!-- Deskripsi -->
            <h6 class="fw-bold mb-3">Deskripsi & Khasiat</h6>
            <div class="text-secondary small" style="line-height: 1.8;">
                <?= nl2br(esc($produk['deskripsi_khasiat'] ?? 'Madu murni alami berkualitas dari TokoMadu.')) ?>
            </div>
        </div>
    </div>
</div>
""",

    # 3. UPDATE HOME INDEX (Tombol Buy Now diubah jadi Link ke Halaman Detail)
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
                            <!-- SEKARANG JADI LINK KE HALAMAN DETAIL! -->
                            <a href="/produk/detail/<?= $p['id_produk'] ?>" class="btn btn-tokomadu w-100 rounded-pill fw-bold text-decoration-none">BUY NOW</a>
                        </div>
                    </div>
                </div>
            <?php endforeach; ?>
        <?php endif; ?>
    </div>
</div>
""",

    # 4. UPDATE FOOTER (Menambahkan Logic Empty State Keranjang)
    "app/Views/layout/footer.php": r"""
<?php 
$profil = (new \App\Models\ProfilTokoModel())->first(); $kontak = (new \App\Models\KontakModel())->findAll(); $metodeBayar = (new \App\Models\PembayaranModel())->findAll(); $metodeKirim = (new \App\Models\PengirimanModel())->findAll(); $keunggulan = (new \App\Models\KeunggulanModel())->findAll(); $warnaJudul = $profil['warna_header'] ?? '#558b2f'; 
?>
</div>
<div class="offcanvas offcanvas-end shadow" tabindex="-1" id="offcanvasPesanan" aria-labelledby="offcanvasPesananLabel" style="width: 400px; background-color: #f8f9fa;">
    <div class="offcanvas-header bg-white border-bottom"><h5 class="offcanvas-title fw-bold text-dark" id="offcanvasPesananLabel">Pesanan</h5><button type="button" class="btn-close" data-bs-dismiss="offcanvas"></button></div>
    
    <div class="offcanvas-body p-3 d-flex flex-column" style="overflow-y: auto;">
        
        <!-- EMPTY STATE (Muncul jika belum ada produk) -->
        <div id="cart-empty-state" class="d-flex flex-column align-items-center justify-content-center h-100 text-muted" style="margin-top: 50%; opacity: 0.4;">
            <i class="bi bi-basket3 mb-4" style="font-size: 7rem;"></i>
            <h5 class="fw-normal">Belum ada pesanan..</h5>
        </div>

        <!-- FORM CHECKOUT (Sembunyi by default) -->
        <div id="cart-form-state" class="d-none flex-column h-100">
            <div class="bg-white p-3 rounded shadow-sm mb-3 d-flex align-items-center gap-3 border"><img id="cart-img" src="/assets/images/placeholder.jpg" width="60" height="60" class="rounded object-fit-cover border"><div><h6 id="cart-nama" class="fw-bold mb-1" style="font-size: 0.9rem;">Pilih produk</h6><span id="cart-harga" class="text-success fw-bold small">Rp 0</span></div><input type="hidden" id="input-id-produk"><input type="hidden" id="input-produk"><input type="hidden" id="input-harga"></div>
            
            <div class="bg-white p-3 rounded shadow-sm mb-3 border">
                <div class="mb-3 d-flex align-items-center"><i class="bi bi-person text-muted me-2 fs-5"></i><input type="text" id="wa_nama" class="form-control border-0 border-bottom rounded-0 px-0 shadow-none" required placeholder="Nama Lengkap"></div>
                <div class="mb-3 d-flex align-items-center"><i class="bi bi-telephone text-muted me-2 fs-5"></i><input type="number" id="wa_hp" class="form-control border-0 border-bottom rounded-0 px-0 shadow-none" required placeholder="0812..."></div>
                <div class="mb-3 d-flex align-items-center"><i class="bi bi-house text-muted me-2 fs-5"></i><textarea id="wa_alamat" class="form-control border-0 border-bottom rounded-0 px-0 shadow-none" rows="1" required placeholder="Alamat Lengkap"></textarea></div>
                <div class="mb-1 d-flex align-items-center"><i class="bi bi-pencil text-muted me-2 fs-5"></i><input type="text" id="wa_catatan" class="form-control border-0 border-bottom rounded-0 px-0 shadow-none" placeholder="Catatan Pesanan"></div>
            </div>

            <div class="mb-3"><div id="card-kirim" class="card p-3 mb-2 shadow-sm border-0 d-none" style="border-radius: 10px;"><div class="d-flex justify-content-between align-items-center"><div><h6 class="mb-1 text-success fw-bold" style="font-size: 0.85rem;" id="judul-kirim"></h6><div class="text-dark" style="font-size: 0.75rem;" id="ket-kirim"></div></div><img id="logo-kirim" src="" height="25" class="d-none"></div></div>
            <div class="d-flex align-items-center border bg-white rounded overflow-hidden"><div class="px-3 text-muted"><i class="bi bi-box-seam"></i></div><select class="form-select border-0 shadow-none py-2" id="select-kirim" onchange="updateKirim()"><option value="" selected disabled>Metode Pengiriman</option><?php foreach($metodeKirim as $k): ?><option value="<?= $k['id_pengiriman'] ?>" data-nama="<?= esc($k['metode_pengiriman']) ?>" data-ket="<?= esc($k['keterangan_pengiriman']) ?>" data-logo="<?= esc($k['logo']) ?>"><?= esc($k['metode_pengiriman']) ?></option><?php endforeach; ?></select></div></div>

            <div class="mb-3"><div id="card-bayar" class="card p-3 mb-2 shadow-sm border-0 d-none" style="border-radius: 10px;"><div class="d-flex justify-content-between align-items-center"><div><h6 class="mb-1 text-success fw-bold" style="font-size: 0.85rem;" id="judul-bayar"></h6><div class="text-dark" style="font-size: 0.75rem;" id="ket-bayar"></div></div><img id="logo-bayar" src="" height="25" class="d-none"></div></div>
            <div class="d-flex align-items-center border bg-white rounded overflow-hidden"><div class="px-3 text-muted"><i class="bi bi-wallet2"></i></div><select class="form-select border-0 shadow-none py-2" id="select-bayar" onchange="updateBayar()"><option value="" selected disabled>Metode Pembayaran</option><?php foreach($metodeBayar as $b): ?><option value="<?= $b['id_pembayaran'] ?>" data-nama="<?= esc($b['metode_pembayaran']) ?>" data-ket="<?= esc($b['keterangan_pembayaran']) ?>" data-logo="<?= esc($b['logo']) ?>"><?= esc($b['metode_pembayaran']) ?></option><?php endforeach; ?></select></div></div>

            <div class="mt-auto bg-white p-3 border rounded shadow-sm"><div class="d-flex justify-content-between mb-1"><span class="text-muted small">Berat Pesanan</span><span class="fw-bold text-success small">1 Kg</span></div><div class="d-flex justify-content-between mb-3"><span class="text-muted small">Total ( 1 Pesanan )</span><span class="fw-bold text-success" id="cart-total">Rp 0</span></div>
            <button type="button" id="btn-checkout" onclick="prosesCheckout()" class="btn w-100 fw-bold py-2 rounded text-white d-flex justify-content-center align-items-center gap-2" style="background-color: #25D366;"><i class="bi bi-whatsapp fs-5"></i> Kirim Pesanan</button></div>
        </div>

    </div>
</div>

<div class="py-5 text-white" style="background-color: <?= esc($profil['warna_header'] ?? '#558b2f') ?>;"><div class="container"><div class="row"><?php foreach($keunggulan as $k): ?><div class="col-md-4 d-flex align-items-start mb-3 mb-md-0"><img src="/assets/images/<?= esc($k['icon']) ?>" height="50" class="me-3 object-fit-contain" onerror="this.src='/assets/images/placeholder.jpg'"><div><h6 class="fw-bold mb-1"><?= esc($k['judul']) ?></h6><small style="opacity: 0.9;"><?= esc($k['deskripsi']) ?></small></div></div><?php endforeach; ?></div></div></div>
<footer class="pt-5 pb-4 bg-white border-top"><div class="container"><div class="row"><div class="col-md-6 mb-4 pe-md-5"><h5 class="fw-bold mb-4" style="color: <?= $warnaJudul ?>;">Tentang TokoMadu.com</h5><div class="text-secondary small" style="line-height: 1.8;"><?= $profil['tentang_toko'] ?? 'Distributor madu...' ?></div><p class="text-secondary small mt-4"><i class="bi bi-geo-alt-fill text-warning me-2"></i> <?= esc($profil['alamat'] ?? '-') ?></p></div><div class="col-md-6 mb-4 ps-md-5 border-start"><h5 class="fw-bold mb-4" style="color: <?= $warnaJudul ?>;">Hubungi Kami</h5><ul class="list-unstyled text-secondary small" style="line-height: 2;"><?php foreach($kontak as $k): ?><li><i class="bi bi-check2-circle me-2 text-success"></i> <strong><?= esc($k['nama_kontak']) ?>:</strong> <?= esc($k['keterangan_kontak']) ?></li><?php endforeach; ?></ul></div></div><hr class="border-secondary opacity-25 mt-4 mb-4"><div class="d-flex flex-column flex-md-row align-items-center justify-content-between"><div class="d-flex align-items-center mb-3 mb-md-0"><span class="fw-bold me-3 text-dark">Metode Pembayaran :</span><div class="d-flex flex-wrap gap-2"><?php foreach($metodeBayar as $b): ?><div class="border px-3 py-1 rounded bg-white text-dark d-flex align-items-center" style="font-size: 0.8rem;"><?php if(!empty($b['logo'])): ?><img src="/assets/images/<?= esc($b['logo']) ?>" height="15" class="me-2"><?php endif; ?><?= esc($b['metode_pembayaran']) ?></div><?php endforeach; ?></div></div><div class="text-muted small">&copy; <?= date('Y') ?> — Toko Madu Murni dan Herbal Alami</div></div></div></footer>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>

<script>
    function updateKirim() { let sel = document.getElementById('select-kirim'); let opt = sel.options[sel.selectedIndex]; document.getElementById('card-kirim').classList.remove('d-none'); document.getElementById('judul-kirim').innerText = opt.getAttribute('data-nama'); document.getElementById('ket-kirim').innerText = opt.getAttribute('data-ket'); let logo = opt.getAttribute('data-logo'); if(logo) { document.getElementById('logo-kirim').src = '/assets/images/' + logo; document.getElementById('logo-kirim').classList.remove('d-none'); } else { document.getElementById('logo-kirim').classList.add('d-none'); } }
    function updateBayar() { let sel = document.getElementById('select-bayar'); let opt = sel.options[sel.selectedIndex]; document.getElementById('card-bayar').classList.remove('d-none'); document.getElementById('judul-bayar').innerText = opt.getAttribute('data-nama'); document.getElementById('ket-bayar').innerText = opt.getAttribute('data-ket'); let logo = opt.getAttribute('data-logo'); if(logo) { document.getElementById('logo-bayar').src = '/assets/images/' + logo; document.getElementById('logo-bayar').classList.remove('d-none'); } else { document.getElementById('logo-bayar').classList.add('d-none'); } }

    function siapkanPesanan(id, nama, harga, gambar) { 
        // 1. Sembunyikan Empty State, Tampilkan Form!
        document.getElementById('cart-empty-state').classList.add('d-none');
        document.getElementById('cart-form-state').classList.remove('d-none');
        document.getElementById('cart-form-state').classList.add('d-flex');

        // 2. Isi Data Produk
        document.getElementById('input-id-produk').value = id; 
        document.getElementById('input-produk').value = nama; 
        document.getElementById('input-harga').value = harga; 
        document.getElementById('cart-nama').innerText = nama; 
        document.getElementById('cart-harga').innerText = 'Rp ' + parseInt(harga).toLocaleString('id-ID'); 
        document.getElementById('cart-total').innerText = 'Rp ' + parseInt(harga).toLocaleString('id-ID'); 
        document.getElementById('cart-img').src = '/assets/images/' + gambar; 
    }
    
    function prosesCheckout() { 
        let id_produk = document.getElementById('input-id-produk').value; let nama_produk = document.getElementById('input-produk').value; let harga = document.getElementById('input-harga').value;
        let nama = document.getElementById('wa_nama').value; let no_hp = document.getElementById('wa_hp').value; let alamat = document.getElementById('wa_alamat').value; let catatan = document.getElementById('wa_catatan').value; 
        let selKirim = document.getElementById('select-kirim'); let selBayar = document.getElementById('select-bayar');
        if(id_produk === '') { alert('Pilih produk dulu!'); return; } 
        if(nama === '' || no_hp === '' || alamat === '') { alert('Lengkapi Data Pelanggan!'); return; } 
        if(selKirim.value === '' || selBayar.value === '') { alert('Pilih Metode Pengiriman & Pembayaran!'); return; } 
        let optKirim = selKirim.options[selKirim.selectedIndex]; let optBayar = selBayar.options[selBayar.selectedIndex];
        let btn = document.getElementById('btn-checkout'); btn.innerHTML = '<span class="spinner-border spinner-border-sm"></span> Memproses...'; btn.disabled = true;
        let formData = new FormData(); formData.append('id_produk', id_produk); formData.append('nama_produk', nama_produk); formData.append('harga', harga); formData.append('nama_pelanggan', nama); formData.append('no_telepon', no_hp); formData.append('alamat', alamat); formData.append('catatan', catatan); formData.append('id_pengiriman', selKirim.value); formData.append('nama_kirim', optKirim.getAttribute('data-nama')); formData.append('ket_kirim', optKirim.getAttribute('data-ket')); formData.append('id_pembayaran', selBayar.value); formData.append('nama_bayar', optBayar.getAttribute('data-nama')); formData.append('ket_bayar', optBayar.getAttribute('data-ket'));
        fetch('/checkout/proses', { method: 'POST', body: formData }).then(res => res.json()).then(data => { if(data.status === 'success') { window.open(data.wa_link, '_blank'); location.reload(); } });
    }
</script>
</body></html>"""
}

# Fungsi tambahan untuk mendaftarkan rute Halaman Detail secara otomatis
import re
routes_path = "app/Config/Routes.php"
if os.path.exists(routes_path):
    with open(routes_path, "r") as f:
        routes_content = f.read()
    if "produk/detail" not in routes_content:
        with open(routes_path, "a") as f:
            f.write("\n// Rute Halaman Detail Produk Publik\n$routes->get('produk/detail/(:num)', 'Home::detail/$1');\n")

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
print("Alur Keranjang (Empty State) dan Halaman Detail Berhasil Diterapkan!")