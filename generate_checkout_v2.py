import os

files = {
    # Update Footer: Menambahkan Accordion Pengiriman & Pembayaran lengkap dengan Logo di Offcanvas
    "app/Views/layout/footer.php": r"""
<?php 
$profil = (new \App\Models\ProfilTokoModel())->first(); 
$kontak = (new \App\Models\KontakModel())->findAll(); 
$metodeBayar = (new \App\Models\PembayaranModel())->findAll(); 
$metodeKirim = (new \App\Models\PengirimanModel())->findAll(); // <-- Tambahan Panggil Pengiriman
$warnaJudul = $profil['warna_header'] ?? '#558b2f'; 
$no_wa = $profil['whatsapp'] ?? '';
if(substr($no_wa, 0, 1) == '0') { $no_wa = '62' . substr($no_wa, 1); }
?>
</div>

<div class="offcanvas offcanvas-end shadow" tabindex="-1" id="offcanvasPesanan" aria-labelledby="offcanvasPesananLabel" style="width: 400px; background-color: #f8f9fa;">
    <div class="offcanvas-header bg-white border-bottom">
        <h5 class="offcanvas-title fw-bold text-dark" id="offcanvasPesananLabel">Pesanan</h5>
        <button type="button" class="btn-close" data-bs-dismiss="offcanvas" aria-label="Close"></button>
    </div>
    <div class="offcanvas-body p-3 d-flex flex-column" style="overflow-y: auto;">
        
        <div class="bg-white p-3 rounded shadow-sm mb-3 d-flex align-items-center gap-3 border">
            <img id="cart-img" src="/assets/images/placeholder.jpg" width="60" height="60" class="rounded object-fit-cover border">
            <div>
                <h6 id="cart-nama" class="fw-bold mb-1" style="font-size: 0.9rem;">Pilih produk</h6>
                <span id="cart-harga" class="text-success fw-bold small">Rp 0</span>
            </div>
            <input type="hidden" id="input-produk" value="">
            <input type="hidden" id="input-harga" value="0">
        </div>

        <div class="bg-white p-3 rounded shadow-sm mb-3 border">
            <div class="mb-3">
                <label class="small text-muted mb-1"><i class="bi bi-person me-1"></i> Nama Lengkap</label>
                <input type="text" id="wa_nama" class="form-control form-control-sm border-0 border-bottom rounded-0 px-0 shadow-none" required placeholder="Masukkan nama Anda">
            </div>
            <div class="mb-3">
                <label class="small text-muted mb-1"><i class="bi bi-geo-alt me-1"></i> Alamat Lengkap</label>
                <textarea id="wa_alamat" class="form-control form-control-sm border-0 border-bottom rounded-0 px-0 shadow-none" rows="2" required placeholder="Kecamatan, Kota..."></textarea>
            </div>
            <div class="mb-1">
                <label class="small text-muted mb-1"><i class="bi bi-pencil me-1"></i> Catatan Pesanan</label>
                <input type="text" id="wa_catatan" class="form-control form-control-sm border-0 border-bottom rounded-0 px-0 shadow-none" placeholder="Misal: Titip di pos">
            </div>
        </div>

        <div class="accordion accordion-flush border rounded mb-3 shadow-sm bg-white" id="accordionCheckout">
            
            <div class="accordion-item">
                <h2 class="accordion-header">
                    <button class="accordion-button collapsed py-2 text-dark small" type="button" data-bs-toggle="collapse" data-bs-target="#colKirim">
                        <i class="bi bi-box-seam me-2 text-muted"></i> Metode Pengiriman
                    </button>
                </h2>
                <div id="colKirim" class="accordion-collapse collapse" data-bs-parent="#accordionCheckout">
                    <div class="accordion-body p-2 bg-light">
                        <?php foreach($metodeKirim as $k): ?>
                        <label class="d-flex justify-content-between align-items-center p-2 mb-2 bg-white border rounded w-100" style="cursor:pointer;">
                            <div class="d-flex align-items-start gap-2">
                                <input class="form-check-input mt-1" type="radio" name="pilih_kirim" value="<?= esc($k['metode_pengiriman']) ?>">
                                <div>
                                    <div class="text-success fw-bold" style="font-size: 0.85rem;"><?= esc($k['metode_pengiriman']) ?></div>
                                    <div class="text-dark" style="font-size: 0.75rem;"><?= esc($k['keterangan_pengiriman']) ?></div>
                                </div>
                            </div>
                            <?php if(!empty($k['logo'])): ?>
                                <img src="/assets/images/<?= esc($k['logo']) ?>" height="20" class="object-fit-contain ms-2">
                            <?php endif; ?>
                        </label>
                        <?php endforeach; ?>
                    </div>
                </div>
            </div>

            <div class="accordion-item">
                <h2 class="accordion-header">
                    <button class="accordion-button collapsed py-2 text-dark small" type="button" data-bs-toggle="collapse" data-bs-target="#colBayar">
                        <i class="bi bi-wallet2 me-2 text-muted"></i> Metode Pembayaran
                    </button>
                </h2>
                <div id="colBayar" class="accordion-collapse collapse" data-bs-parent="#accordionCheckout">
                    <div class="accordion-body p-2 bg-light">
                        <?php foreach($metodeBayar as $b): ?>
                        <label class="d-flex justify-content-between align-items-center p-2 mb-2 bg-white border rounded w-100" style="cursor:pointer;">
                            <div class="d-flex align-items-start gap-2">
                                <input class="form-check-input mt-1" type="radio" name="pilih_bayar" value="<?= esc($b['metode_pembayaran']) ?>">
                                <div>
                                    <div class="text-success fw-bold" style="font-size: 0.85rem;"><?= esc($b['metode_pembayaran']) ?></div>
                                    <div class="text-dark" style="font-size: 0.75rem;"><?= esc($b['keterangan_pembayaran']) ?></div>
                                </div>
                            </div>
                            <?php if(!empty($b['logo'])): ?>
                                <img src="/assets/images/<?= esc($b['logo']) ?>" height="20" class="object-fit-contain ms-2">
                            <?php endif; ?>
                        </label>
                        <?php endforeach; ?>
                    </div>
                </div>
            </div>

        </div>

        <div class="mt-auto bg-white p-3 border rounded shadow-sm">
            <div class="d-flex justify-content-between mb-3">
                <span class="text-muted small">Total Pembayaran</span>
                <span class="fw-bold text-success" id="cart-total">Rp 0</span>
            </div>
            <button type="button" onclick="kirimWA()" class="btn w-100 fw-bold py-2 rounded text-white d-flex justify-content-center align-items-center gap-2" style="background-color: #25D366;">
                <i class="bi bi-whatsapp fs-5"></i> Kirim Pesanan
            </button>
        </div>
    </div>
</div>
<footer class="pt-5 pb-4 bg-white border-top"><div class="container"><div class="row"><div class="col-md-6 mb-4 pe-md-5"><h5 class="fw-bold mb-4" style="color: <?= $warnaJudul ?>;">Tentang TokoMadu.com</h5><div class="text-secondary small" style="line-height: 1.8; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;"><?= $profil['tentang_toko'] ?? 'Distributor madu...' ?></div><p class="text-secondary small mt-4"><i class="bi bi-geo-alt-fill text-warning me-2"></i> <?= esc($profil['alamat'] ?? '-') ?></p></div><div class="col-md-6 mb-4 ps-md-5 border-start"><h5 class="fw-bold mb-4" style="color: <?= $warnaJudul ?>;">Hubungi Kami</h5><ul class="list-unstyled text-secondary small" style="line-height: 2;"><?php foreach($kontak as $k): ?><li><i class="bi bi-check2-circle me-2 text-success"></i> <strong><?= esc($k['nama_kontak']) ?>:</strong> <?= esc($k['keterangan_kontak']) ?></li><?php endforeach; ?></ul></div></div><hr class="border-secondary opacity-25 mt-4 mb-4"><div class="d-flex flex-column flex-md-row align-items-center justify-content-between"><div class="d-flex align-items-center mb-3 mb-md-0"><span class="fw-bold me-3 text-dark">Metode Pembayaran :</span><div class="d-flex flex-wrap gap-2"><?php foreach($metodeBayar as $b): ?><div class="border px-3 py-1 rounded bg-white text-dark d-flex align-items-center" style="font-size: 0.8rem;"><?php if(!empty($b['logo'])): ?><img src="/assets/images/<?= esc($b['logo']) ?>" height="15" class="me-2"><?php endif; ?><?= esc($b['metode_pembayaran']) ?></div><?php endforeach; ?></div></div><div class="text-muted small">&copy; <?= date('Y') ?> — Toko Madu Murni dan Herbal Alami</div></div></div></footer>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>

<script>
    function siapkanPesanan(nama, harga, gambar) {
        document.getElementById('cart-nama').innerText = nama;
        document.getElementById('cart-harga').innerText = 'Rp ' + parseInt(harga).toLocaleString('id-ID');
        document.getElementById('cart-total').innerText = 'Rp ' + parseInt(harga).toLocaleString('id-ID');
        document.getElementById('cart-img').src = '/assets/images/' + gambar;
        document.getElementById('input-produk').value = nama;
        document.getElementById('input-harga').value = harga;
    }

    function kirimWA() {
        let no_wa = "<?= $no_wa ?>";
        let produk = document.getElementById('input-produk').value;
        let nama = document.getElementById('wa_nama').value;
        let alamat = document.getElementById('wa_alamat').value;
        let catatan = document.getElementById('wa_catatan').value;
        
        // Cek radio button pengiriman & pembayaran yang dipilih
        let opsiKirim = document.querySelector('input[name="pilih_kirim"]:checked');
        let opsiBayar = document.querySelector('input[name="pilih_bayar"]:checked');

        // Validasi
        if(produk === '') { alert('Silakan klik BUY NOW pada produk terlebih dahulu!'); return; }
        if(nama === '' || alamat === '') { alert('Mohon lengkapi Nama dan Alamat pengiriman!'); return; }
        if(!opsiKirim) { alert('Silakan buka dan pilih Metode Pengiriman!'); return; }
        if(!opsiBayar) { alert('Silakan buka dan pilih Metode Pembayaran!'); return; }

        let text = `Halo Admin TokoMadu, saya ingin memesan:%0A%0A`;
        text += `🛍️ *${produk}*%0A`;
        text += `💰 Harga: Rp ${parseInt(document.getElementById('input-harga').value).toLocaleString('id-ID')}%0A%0A`;
        text += `*Data Pengiriman:*%0A`;
        text += `👤 Nama: ${nama}%0A`;
        text += `📍 Alamat: ${alamat}%0A`;
        if(catatan !== '') { text += `📝 Catatan: ${catatan}%0A`; }
        text += `%0A📦 *Metode Kirim:* ${opsiKirim.value}%0A`;
        text += `💳 *Metode Bayar:* ${opsiBayar.value}%0A`;
        text += `%0AMohon info ketersediaan stok dan total tagihannya. Terima kasih.`;
        
        window.open(`https://wa.me/${no_wa}?text=${text}`, '_blank');
    }
</script>
</body></html>"""
}

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
print("Offcanvas Pesanan dengan Accordion Logo berhasil diupdate!")