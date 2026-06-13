import os

files = {
    # 1. PERBAIKAN CONTROLLER HOME (Memperbaiki typo kategori & Menambahkan Query Best Seller)
    "app/Controllers/Home.php": r"""<?php namespace App\Controllers; use App\Models\ProdukModel; use App\Models\BannerModel;
class Home extends BaseController {
    public function index() {
        $produkModel = new ProdukModel(); $bannerModel = new BannerModel(); $keyword = $this->request->getGet('q'); $db = \Config\Database::connect();
        
        // 1. FIX ERROR KATEGORI: Diubah dari nama_kategori menjadi jenis_kategori (Sesuai database asli)
        try { $kategori_counts = $db->query("SELECT k.jenis_kategori, COUNT(p.id_produk) as jumlah FROM Kategori k LEFT JOIN Produk p ON k.id_kategori = p.id_kategori GROUP BY k.id_kategori")->getResultArray(); } catch (\Exception $e) { $kategori_counts = []; }

        // 2. LOGIC BEST SELLER & TERBARU
        if ($keyword) { 
            $produks = $produkModel->like('nama_produk', $keyword)->findAll(); $best_seller = []; $terbaru = []; 
        } else { 
            $produks = $produkModel->findAll(); 
            // Ambil 4 Produk Terbaru
            $terbaru = $produkModel->orderBy('id_produk', 'DESC')->findAll(4);
            // Ambil 4 Produk Best Seller (Menghitung total kuantitas dari tabel Detail_Pesanan)
            try {
                $best_seller = $db->query("SELECT p.*, COALESCE(SUM(dp.kuantitas), 0) as total_terjual FROM Produk p LEFT JOIN Detail_Pesanan dp ON p.id_produk = dp.id_produk GROUP BY p.id_produk ORDER BY total_terjual DESC LIMIT 4")->getResultArray();
            } catch (\Exception $e) { $best_seller = $terbaru; } // Fallback aman
        }
        
        $data = ['title' => 'TokoMadu', 'keyword' => $keyword, 'produks' => $produks, 'banners' => $bannerModel->findAll(), 'kategori_counts' => $kategori_counts, 'best_seller' => $best_seller, 'terbaru' => $terbaru];
        echo view('layout/header', $data); echo view('home/index', $data); echo view('layout/footer');
    }
    
    public function detail($id) {
        $produkModel = new ProdukModel(); $produk = $produkModel->find($id);
        if (!$produk) { return redirect()->to('/'); }
        $db = \Config\Database::connect(); 
        // FIX ERROR KATEGORI DI HALAMAN DETAIL
        try { $kategori_counts = $db->query("SELECT k.jenis_kategori, COUNT(p.id_produk) as jumlah FROM Kategori k LEFT JOIN Produk p ON k.id_kategori = p.id_kategori GROUP BY k.id_kategori")->getResultArray(); } catch (\Exception $e) { $kategori_counts = []; }
        $data = ['title' => $produk['nama_produk'], 'produk' => $produk, 'kategori_counts' => $kategori_counts];
        echo view('layout/header', $data); echo view('home/detail', $data); echo view('layout/footer');
    }
}""",

    # 2. UPDATE VIEW HOME (Menambahkan Seksi Best Seller & Terbaru)
    "app/Views/home/index.php": r"""
<?php $keunggulan = (new \App\Models\KeunggulanModel())->findAll(); $tema = (new \App\Models\ProfilTokoModel())->first(); ?>
<?php if (empty($keyword)) : ?>
    <?php if (!empty($banners)) : ?><?php foreach ($banners as $b) : ?><div class="container mt-4 mb-4"><img src="/assets/images/<?= esc($b['gambar']) ?>" class="img-fluid rounded shadow-sm w-100"></div><?php endforeach; ?><?php endif; ?>
    
    <!-- SECTION BEST SELLER -->
    <div class="container mt-5">
        <div class="d-flex justify-content-between align-items-center mb-3">
            <h5 class="fw-bold text-dark mb-0">Best Seller 🔥</h5>
            <a href="#katalog" class="text-success text-decoration-none small fw-bold">Semua &gt;</a>
        </div>
        <div class="row">
            <?php foreach ($best_seller as $p) : ?>
                <div class="col-lg-3 col-md-4 col-6 mb-4">
                    <div class="card h-100 shadow-sm border-0 rounded-3 overflow-hidden position-relative">
                        <!-- Badge Total Terjual (Muncul jika ada transaksi) -->
                        <?php if(isset($p['total_terjual']) && $p['total_terjual'] > 0): ?>
                            <span class="position-absolute top-0 start-0 bg-warning text-dark fw-bold px-2 py-1 small rounded-bottom-end" style="z-index: 1;">Terjual <?= $p['total_terjual'] ?></span>
                        <?php endif; ?>
                        <div class="bg-light p-3 text-center"><img src="/assets/images/<?= esc($p['gambar'] ?? 'placeholder.jpg') ?>" class="img-fluid" style="max-height: 200px; object-fit: contain;"></div>
                        <div class="card-body d-flex flex-column">
                            <h6 class="card-title fw-bold text-dark flex-grow-1" style="font-size: 0.9rem;"><?= esc($p['nama_produk']) ?></h6>
                            <p class="card-text text-success fw-bold mb-3">Rp <?= number_format($p['harga'], 0, ',', '.') ?></p>
                            <a href="/produk/detail/<?= $p['id_produk'] ?>" class="btn btn-tokomadu w-100 rounded-pill fw-bold text-decoration-none py-1">BUY NOW</a>
                        </div>
                    </div>
                </div>
            <?php endforeach; ?>
        </div>
    </div>

    <!-- SECTION TERBARU -->
    <div class="container mt-4">
        <div class="d-flex justify-content-between align-items-center mb-3">
            <h5 class="fw-bold text-dark mb-0">Terbaru ✨</h5>
            <a href="#katalog" class="text-success text-decoration-none small fw-bold">Semua &gt;</a>
        </div>
        <div class="row">
            <?php foreach ($terbaru as $p) : ?>
                <div class="col-lg-3 col-md-4 col-6 mb-4">
                    <div class="card h-100 shadow-sm border-0 rounded-3 overflow-hidden">
                        <div class="bg-light p-3 text-center"><img src="/assets/images/<?= esc($p['gambar'] ?? 'placeholder.jpg') ?>" class="img-fluid" style="max-height: 200px; object-fit: contain;"></div>
                        <div class="card-body d-flex flex-column">
                            <h6 class="card-title fw-bold text-dark flex-grow-1" style="font-size: 0.9rem;"><?= esc($p['nama_produk']) ?></h6>
                            <p class="card-text text-success fw-bold mb-3">Rp <?= number_format($p['harga'], 0, ',', '.') ?></p>
                            <a href="/produk/detail/<?= $p['id_produk'] ?>" class="btn btn-tokomadu w-100 rounded-pill fw-bold text-decoration-none py-1">BUY NOW</a>
                        </div>
                    </div>
                </div>
            <?php endforeach; ?>
        </div>
    </div>
<?php else : ?>
    <div class="container mt-4 mb-4"><div class="d-flex justify-content-between align-items-center bg-white p-3 rounded shadow-sm border border-light"><h5 class="mb-0 text-dark fw-normal">Hasil untuk "<?= esc($keyword) ?>"</h5></div></div>
<?php endif; ?>

<!-- SEMUA PRODUK (KATALOG BAWAH) -->
<div class="container mt-5 mb-5" id="katalog">
    <h4 class="fw-bold mb-4 border-bottom pb-2">Semua Produk</h4>
    <div class="row">
        <?php if (!empty($produks)) : ?>
            <?php foreach ($produks as $p) : ?>
                <div class="col-lg-3 col-md-4 col-6 mb-4">
                    <div class="card h-100 shadow-sm border-0 rounded-3 overflow-hidden">
                        <div class="bg-light p-3 text-center"><img src="/assets/images/<?= esc($p['gambar'] ?? 'placeholder.jpg') ?>" class="img-fluid" style="max-height: 200px; object-fit: contain;"></div>
                        <div class="card-body d-flex flex-column">
                            <h6 class="card-title fw-bold text-dark flex-grow-1" style="font-size: 0.9rem;"><?= esc($p['nama_produk']) ?></h6>
                            <p class="card-text text-success fw-bold mb-3">Rp <?= number_format($p['harga'], 0, ',', '.') ?></p>
                            <a href="/produk/detail/<?= $p['id_produk'] ?>" class="btn btn-tokomadu w-100 rounded-pill fw-bold text-decoration-none py-1">BUY NOW</a>
                        </div>
                    </div>
                </div>
            <?php endforeach; ?>
        <?php else : ?>
            <div class="col-12 text-center p-5 bg-white rounded shadow-sm"><h5 class="text-muted">Oops! Produk yang dicari tidak ada.</h5><a href="/" class="btn btn-outline-success mt-3">Lihat Semua Produk</a></div>
        <?php endif; ?>
    </div>
</div>
"""
}

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
print("Error Kategori Diperbaiki & Fitur Best Seller Berhasil Ditambahkan!")