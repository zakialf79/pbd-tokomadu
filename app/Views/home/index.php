<?php $keunggulan = (new \App\Models\KeunggulanModel())->findAll(); $tema = (new \App\Models\ProfilTokoModel())->first(); ?>

<?php if (empty($keyword)) : ?>
    <?php if (!empty($banners)) : ?><?php foreach ($banners as $b) : ?>
        <div class="container mt-4 mb-4"><img src="/assets/images/<?= esc($b['gambar']) ?>" class="img-fluid rounded shadow-sm w-100"></div>
    <?php endforeach; ?><?php endif; ?>
    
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
                        <?php if(isset($p['total_terjual']) && $p['total_terjual'] > 0): ?>
                            <span class="position-absolute top-0 start-0 bg-warning text-dark fw-bold px-2 py-1 small rounded-bottom-end" style="z-index: 1;">Terjual <?= $p['total_terjual'] ?></span>
                        <?php endif; ?>
                        
                        <a href="/produk/detail/<?= $p['id_produk'] ?>" class="text-decoration-none">
                            <div class="bg-light p-3 text-center">
                                <img src="/assets/images/<?= esc($p['gambar'] ?? 'placeholder.jpg') ?>" class="img-fluid" style="max-height: 200px; object-fit: contain;">
                            </div>
                        </a>
                        
                        <div class="card-body d-flex flex-column pt-3 pb-4">
                            <a href="/produk/detail/<?= $p['id_produk'] ?>" class="text-decoration-none text-dark flex-grow-1">
                                <h6 class="card-title fw-bold" style="font-size: 0.95rem; line-height: 1.4;"><?= esc($p['nama_produk']) ?></h6>
                            </a>
                            <p class="card-text text-success fw-bold mb-0 mt-2" style="font-size: 1.1rem;">Rp <?= number_format($p['harga'], 0, ',', '.') ?></p>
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
                        
                        <a href="/produk/detail/<?= $p['id_produk'] ?>" class="text-decoration-none">
                            <div class="bg-light p-3 text-center">
                                <img src="/assets/images/<?= esc($p['gambar'] ?? 'placeholder.jpg') ?>" class="img-fluid" style="max-height: 200px; object-fit: contain;">
                            </div>
                        </a>
                        
                        <div class="card-body d-flex flex-column pt-3 pb-4">
                            <a href="/produk/detail/<?= $p['id_produk'] ?>" class="text-decoration-none text-dark flex-grow-1">
                                <h6 class="card-title fw-bold" style="font-size: 0.95rem; line-height: 1.4;"><?= esc($p['nama_produk']) ?></h6>
                            </a>
                            <p class="card-text text-success fw-bold mb-0 mt-2" style="font-size: 1.1rem;">Rp <?= number_format($p['harga'], 0, ',', '.') ?></p>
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
