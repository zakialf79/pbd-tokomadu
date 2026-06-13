import os

files = {
    "app/Views/home/detail.php": r"""
<?php $profil = (new \App\Models\ProfilTokoModel())->first(); ?>
<div class="container mt-5 mb-5">
    <div class="row">
        <div class="col-md-5 text-center mb-4 mb-md-0 pe-md-4">
            <img src="/assets/images/<?= esc($produk['gambar'] ?? 'placeholder.jpg') ?>" class="img-fluid rounded" style="max-height: 480px; object-fit: contain;">
        </div>
        
        <div class="col-md-7 ps-md-4">
            <h2 class="fw-bold text-dark mb-3" style="font-size: 2rem; line-height: 1.3;"><?= esc($produk['nama_produk']) ?></h2>
            <h3 class="mb-4">
                <span class="text-success fw-bold">Rp <?= number_format($produk['harga'], 0, ',', '.') ?></span> 
                <span class="text-muted fw-normal" style="font-size: 1.1rem;">/pcs</span>
            </h3>
            
            <div class="d-flex align-items-center mb-4">
                <span class="me-4 text-dark" style="font-size: 0.95rem;">Kuantitas</span>
                <div class="input-group" style="width: 140px;">
                    <button class="btn border shadow-none px-3 bg-white" type="button" onclick="kurangQty()">-</button>
                    <input type="text" id="qty-input" class="form-control text-center bg-white border shadow-none" value="1" readonly>
                    <button class="btn border shadow-none px-3 bg-white" type="button" onclick="tambahQty()">+</button>
                </div>
            </div>
            
            <div class="d-flex gap-2 mb-4">
                <a href="https://wa.me/<?= $profil['whatsapp'] ?? '' ?>?text=Halo admin, saya mau tanya tentang <?= esc($produk['nama_produk']) ?>" target="_blank" class="btn d-flex align-items-center justify-content-center rounded" style="width: 60px; border: 2px solid #558b2f; color: #558b2f;">
                    <i class="bi bi-whatsapp fs-5"></i>
                </a>
                <button class="btn flex-grow-1 fw-bold text-white d-flex align-items-center justify-content-center gap-2 py-2 rounded shadow-sm" style="background-color: #558b2f; font-size: 1.1rem;" data-bs-toggle="offcanvas" data-bs-target="#offcanvasPesanan" onclick="tambahkanKeKeranjang()">
                    <i class="bi bi-basket3-fill"></i> + Tambahkan
                </button>
            </div>
            
            <div class="mb-4 small text-muted" style="font-size: 0.85rem;">
                atau, checkout via marketplace favorit anda : <br>
                <div class="d-flex gap-2 mt-3">
                    <a href="#" class="border rounded p-2 d-inline-flex align-items-center justify-content-center" style="width: 45px; height: 45px; border-color: #eaeaea;"><img src="/assets/images/faviconV2.png" class="img-fluid" alt="Shopee" onerror="this.style.display='none'"></a>
                    <a href="#" class="border rounded p-2 d-inline-flex align-items-center justify-content-center" style="width: 45px; height: 45px; border-color: #eaeaea;"><img src="/assets/images/tokopedia.png" class="img-fluid" alt="Tokopedia" onerror="this.style.display='none'"></a>
                    <a href="#" class="border rounded p-2 d-inline-flex align-items-center justify-content-center" style="width: 45px; height: 45px; border-color: #eaeaea;"><img src="/assets/images/grab.png" class="img-fluid" alt="Grab" onerror="this.style.display='none'"></a>
                    <a href="#" class="border rounded p-2 d-inline-flex align-items-center justify-content-center" style="width: 45px; height: 45px; border-color: #eaeaea;"><i class="bi bi-globe fs-5 text-muted"></i></a>
                </div>
            </div>

            <div class="text-dark mt-5" style="line-height: 1.8; font-size: 0.95rem;">
                <?= nl2br(esc($produk['deskripsi_khasiat'] ?? '')) ?>
            </div>
        </div>
    </div>
</div>

<script>
    function tambahQty() { 
        let qty = document.getElementById('qty-input'); 
        qty.value = parseInt(qty.value) + 1; 
    }
    
    function kurangQty() { 
        let qty = document.getElementById('qty-input'); 
        if(parseInt(qty.value) > 1) { qty.value = parseInt(qty.value) - 1; } 
    }
    
    function tambahkanKeKeranjang() {
        let qty = document.getElementById('qty-input').value;
        let hargaSatuan = <?= $produk['harga'] ?>;
        
        // Kalikan harga dengan kuantitas yang dipilih!
        let hargaTotal = hargaSatuan * parseInt(qty);
        
        // Modifikasi nama produk agar admin tahu pelanggan beli berapa Pcs
        let namaProduk = '<?= esc($produk['nama_produk']) ?> ( Beli ' + qty + ' Pcs )';
        
        // Panggil fungsi keranjang yang ada di footer
        siapkanPesanan('<?= $produk['id_produk'] ?>', namaProduk, hargaTotal, '<?= esc($produk['gambar'] ?? 'placeholder.jpg') ?>');
    }
</script>
"""
}

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
print("Halaman Detail sudah disulap menjadi kembar identik!")