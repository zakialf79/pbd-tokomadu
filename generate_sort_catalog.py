import os

files = {
    # 1. UPDATE CONTROLLER HOME (Menambahkan Logika Sortir berdasarkan URL parameter)
    "app/Controllers/Home.php": r"""<?php namespace App\Controllers; use App\Models\ProdukModel; use App\Models\BannerModel;
class Home extends BaseController {
    public function index() {
        $produkModel = new ProdukModel(); $bannerModel = new BannerModel(); 
        $keyword = $this->request->getGet('q'); 
        $sort = $this->request->getGet('sort') ?? 'baru'; // Tangkap jenis sortir dari URL
        $db = \Config\Database::connect();
        
        try { $kategori_counts = $db->query("SELECT k.jenis_kategori, COUNT(p.id_produk) as jumlah FROM Kategori k LEFT JOIN Produk p ON k.id_kategori = p.id_kategori GROUP BY k.id_kategori")->getResultArray(); } catch (\Exception $e) { $kategori_counts = []; }

        // LOGIC BEST SELLER (Hanya tampil di halaman depan jika tidak ada pencarian)
        $best_seller = [];
        if (empty($keyword)) { 
            try { $best_seller = $db->query("SELECT p.*, COALESCE(SUM(dp.kuantitas), 0) as total_terjual FROM Produk p LEFT JOIN Detail_Pesanan dp ON p.id_produk = dp.id_produk GROUP BY p.id_produk ORDER BY total_terjual DESC LIMIT 4")->getResultArray(); } catch (\Exception $e) { $best_seller = []; }
        }
        
        // LOGIC KATALOG UTAMA + PENGURUTAN (SORTIR)
        $prodBuilder = clone $produkModel;
        if ($keyword) { $prodBuilder = $prodBuilder->like('nama_produk', $keyword); }
        
        if ($sort == 'harga_asc') { $prodBuilder = $prodBuilder->orderBy('harga', 'ASC'); }
        elseif ($sort == 'harga_desc') { $prodBuilder = $prodBuilder->orderBy('harga', 'DESC'); }
        elseif ($sort == 'lama') { $prodBuilder = $prodBuilder->orderBy('id_produk', 'ASC'); }
        else { $prodBuilder = $prodBuilder->orderBy('id_produk', 'DESC'); } // Default: Paling Baru
        
        $produks = $prodBuilder->findAll();
        
        $data = ['title' => 'TokoMadu', 'keyword' => $keyword, 'produks' => $produks, 'banners' => $bannerModel->findAll(), 'kategori_counts' => $kategori_counts, 'best_seller' => $best_seller, 'sort' => $sort];
        echo view('layout/header', $data); echo view('home/index', $data); echo view('layout/footer');
    }
    
    public function detail($id) {
        $produkModel = new ProdukModel(); $produk = $produkModel->find($id);
        if (!$produk) { return redirect()->to('/'); }
        $db = \Config\Database::connect(); 
        try { $kategori_counts = $db->query("SELECT k.jenis_kategori, COUNT(p.id_produk) as jumlah FROM Kategori k LEFT JOIN Produk p ON k.id_kategori = p.id_kategori GROUP BY k.id_kategori")->getResultArray(); } catch (\Exception $e) { $kategori_counts = []; }
        $data = ['title' => $produk['nama_produk'], 'produk' => $produk, 'kategori_counts' => $kategori_counts];
        echo view('layout/header', $data); echo view('home/detail', $data); echo view('layout/footer');
    }
}""",

    # 2. UPDATE VIEW INDEX (Menghapus Semua Produk bawah, Menggabungkannya menjadi Katalog Utama + Sortir)
    "app/Views/home/index.php": r"""
<?php $keunggulan = (new \App\Models\KeunggulanModel())->findAll(); $tema = (new \App\Models\ProfilTokoModel())->first(); ?>
<?php if (empty($keyword)) : ?>
    <?php if (!empty($banners)) : ?><?php foreach ($banners as $b) : ?><div class="container mt-4 mb-4"><img src="/assets/images/<?= esc($b['gambar']) ?>" class="img-fluid rounded shadow-sm w-100"></div><?php endforeach; ?><?php endif; ?>
    
    <?php if(!empty($best_seller)): ?>
    <div class="container mt-5">
        <div class="d-flex justify-content-between align-items-center mb-3">
            <h5 class="fw-bold text-dark mb-0">Best Seller</h5>
            <a href="#katalog" class="text-muted text-decoration-none small">Semua &gt;</a>
        </div>
        <div class="row">
            <?php foreach ($best_seller as $p) : ?>
                <div class="col-lg-3 col-md-4 col-6 mb-4">
                    <div class="card h-100 shadow-sm border-0 rounded-3 overflow-hidden position-relative">
                        <?php if(isset($p['total_terjual']) && $p['total_terjual'] > 0): ?><span class="position-absolute top-0 start-0 bg-warning text-dark fw-bold px-2 py-1 small rounded-bottom-end" style="z-index: 1;">Terjual <?= $p['total_terjual'] ?></span><?php endif; ?>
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
    <?php endif; ?>
<?php endif; ?>

<div class="container <?= empty($keyword) ? 'mt-4' : 'mt-5' ?> mb-5" id="katalog">
    <div class="d-flex justify-content-between align-items-center mb-4 border-bottom pb-3">
        <?php 
            $judulKatalog = 'Terbaru . .';
            if($sort == 'lama') $judulKatalog = 'Produk Lama . .';
            if($sort == 'harga_asc') $judulKatalog = 'Harga Terendah . .';
            if($sort == 'harga_desc') $judulKatalog = 'Harga Tertinggi . .';
            if(!empty($keyword)) $judulKatalog = 'Hasil Pencarian . .';
        ?>
        <h5 class="fw-bold text-dark mb-0"><?= $judulKatalog ?></h5>
        
        <div class="d-flex align-items-center">
            <select class="form-select shadow-sm border bg-white text-dark w-auto py-2" onchange="window.location.href=this.value" style="border-radius: 8px; font-size: 0.9rem; cursor: pointer;">
                <option value="?sort=baru<?= !empty($keyword)?'&q='.urlencode($keyword):'' ?>" <?= $sort=='baru'?'selected':'' ?>>Paling Baru</option>
                <option value="?sort=lama<?= !empty($keyword)?'&q='.urlencode($keyword):'' ?>" <?= $sort=='lama'?'selected':'' ?>>Paling Lama</option>
                <option value="?sort=harga_asc<?= !empty($keyword)?'&q='.urlencode($keyword):'' ?>" <?= $sort=='harga_asc'?'selected':'' ?>>Harga : Terendah</option>
                <option value="?sort=harga_desc<?= !empty($keyword)?'&q='.urlencode($keyword):'' ?>" <?= $sort=='harga_desc'?'selected':'' ?>>Harga : Tertinggi</option>
            </select>
        </div>
    </div>
    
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
            <div class="col-12 text-center p-5 bg-white rounded shadow-sm border">
                <i class="bi bi-box2 text-muted mb-3" style="font-size: 3rem;"></i>
                <h5 class="text-muted">Oops! Produk tidak ditemukan.</h5>
                <a href="/" class="btn btn-outline-success mt-3 rounded-pill px-4">Kembali ke Beranda</a>
            </div>
        <?php endif; ?>
    </div>
</div>
"""
}

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
print("Katalog Utama dengan Fitur Sortir berhasil dipasang!")