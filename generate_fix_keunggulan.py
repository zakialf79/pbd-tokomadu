import os

files = {
    # 1. Bersihkan Home (Pastikan Keunggulan tidak nyangkut di sini)
    "app/Views/home/index.php": r"""
<?php if (empty($keyword)) : ?>
    <?php if (!empty($banners)) : ?>
        <?php foreach ($banners as $b) : ?>
            <div class="container mt-4 mb-4"><img src="/assets/images/<?= esc($b['gambar']) ?>" class="img-fluid rounded shadow-sm w-100" alt="Promo"></div>
        <?php endforeach; ?>
    <?php endif; ?>
<?php else : ?>
    <div class="container mt-4 mb-4"><div class="d-flex justify-content-between align-items-center bg-white p-3 rounded shadow-sm border border-light"><h5 class="mb-0 text-dark fw-normal">Hasil untuk "<?= esc($keyword) ?>"</h5><select class="form-select w-auto border-light rounded-pill bg-light text-muted"><option selected>Urutkan</option><option value="terbaru">Terbaru</option><option value="termurah">Termurah</option></select></div></div>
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
                            <button class="btn btn-tokomadu w-100 rounded-pill fw-bold" data-bs-toggle="offcanvas" data-bs-target="#offcanvasPesanan" onclick="siapkanPesanan('<?= esc($p['nama_produk']) ?>', '<?= $p['harga'] ?>', '<?= esc($p['gambar'] ?? 'placeholder.jpg') ?>')">BUY NOW</button>
                        </div>
                    </div>
                </div>
            <?php endforeach; ?>
        <?php else : ?>
            <div class="col-12 text-center p-5 bg-white rounded shadow-sm"><h5 class="text-muted">Oops! Produk yang dicari tidak ada.</h5><a href="/" class="btn btn-outline-success mt-3">Lihat Semua Produk</a></div>
        <?php endif; ?>
    </div>
</div>
""",

    # 2. Update Footer (Mengembalikan Keunggulan yg terhapus + Ubah icon jd Gambar)
    "app/Views/layout/footer.php": r"""
<?php 
$profil = (new \App\Models\ProfilTokoModel())->first(); 
$kontak = (new \App\Models\KontakModel())->findAll(); 
$metodeBayar = (new \App\Models\PembayaranModel())->findAll(); 
$metodeKirim = (new \App\Models\PengirimanModel())->findAll(); 
$keunggulan = (new \App\Models\KeunggulanModel())->findAll(); // Panggil Data Keunggulan Lagi!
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
        <div class="bg-white p-3 rounded shadow-sm mb-3 d-flex align-items-center gap-3 border"><img id="cart-img" src="/assets/images/placeholder.jpg" width="60" height="60" class="rounded object-fit-cover border"><div><h6 id="cart-nama" class="fw-bold mb-1" style="font-size: 0.9rem;">Pilih produk</h6><span id="cart-harga" class="text-success fw-bold small">Rp 0</span></div><input type="hidden" id="input-produk" value=""><input type="hidden" id="input-harga" value="0"></div>
        <div class="bg-white p-3 rounded shadow-sm mb-3 border"><div class="mb-3"><label class="small text-muted mb-1">Nama Lengkap</label><input type="text" id="wa_nama" class="form-control form-control-sm border-0 border-bottom rounded-0 px-0 shadow-none" required placeholder="Masukkan nama Anda"></div><div class="mb-3"><label class="small text-muted mb-1">Alamat Lengkap</label><textarea id="wa_alamat" class="form-control form-control-sm border-0 border-bottom rounded-0 px-0 shadow-none" rows="2" required placeholder="Kecamatan, Kota..."></textarea></div><div class="mb-1"><label class="small text-muted mb-1">Catatan Pesanan</label><input type="text" id="wa_catatan" class="form-control form-control-sm border-0 border-bottom rounded-0 px-0 shadow-none" placeholder="Misal: Titip di pos"></div></div>
        <div class="accordion accordion-flush border rounded mb-3 shadow-sm bg-white" id="accordionCheckout">
            <div class="accordion-item"><h2 class="accordion-header"><button class="accordion-button collapsed py-2 text-dark small" type="button" data-bs-toggle="collapse" data-bs-target="#colKirim"><i class="bi bi-box-seam me-2 text-muted"></i> Metode Pengiriman</button></h2><div id="colKirim" class="accordion-collapse collapse" data-bs-parent="#accordionCheckout"><div class="accordion-body p-2 bg-light"><?php foreach($metodeKirim as $k): ?><label class="d-flex justify-content-between align-items-center p-2 mb-2 bg-white border rounded w-100" style="cursor:pointer;"><div class="d-flex align-items-start gap-2"><input class="form-check-input mt-1" type="radio" name="pilih_kirim" value="<?= esc($k['metode_pengiriman']) ?>"><div><div class="text-success fw-bold" style="font-size: 0.85rem;"><?= esc($k['metode_pengiriman']) ?></div><div class="text-dark" style="font-size: 0.75rem;"><?= esc($k['keterangan_pengiriman']) ?></div></div></div><?php if(!empty($k['logo'])): ?><img src="/assets/images/<?= esc($k['logo']) ?>" height="20" class="object-fit-contain ms-2"><?php endif; ?></label><?php endforeach; ?></div></div></div>
            <div class="accordion-item"><h2 class="accordion-header"><button class="accordion-button collapsed py-2 text-dark small" type="button" data-bs-toggle="collapse" data-bs-target="#colBayar"><i class="bi bi-wallet2 me-2 text-muted"></i> Metode Pembayaran</button></h2><div id="colBayar" class="accordion-collapse collapse" data-bs-parent="#accordionCheckout"><div class="accordion-body p-2 bg-light"><?php foreach($metodeBayar as $b): ?><label class="d-flex justify-content-between align-items-center p-2 mb-2 bg-white border rounded w-100" style="cursor:pointer;"><div class="d-flex align-items-start gap-2"><input class="form-check-input mt-1" type="radio" name="pilih_bayar" value="<?= esc($b['metode_pembayaran']) ?>"><div><div class="text-success fw-bold" style="font-size: 0.85rem;"><?= esc($b['metode_pembayaran']) ?></div><div class="text-dark" style="font-size: 0.75rem;"><?= esc($b['keterangan_pembayaran']) ?></div></div></div><?php if(!empty($b['logo'])): ?><img src="/assets/images/<?= esc($b['logo']) ?>" height="20" class="object-fit-contain ms-2"><?php endif; ?></label><?php endforeach; ?></div></div></div>
        </div>
        <div class="mt-auto bg-white p-3 border rounded shadow-sm"><div class="d-flex justify-content-between mb-3"><span class="text-muted small">Total Pembayaran</span><span class="fw-bold text-success" id="cart-total">Rp 0</span></div><button type="button" onclick="kirimWA()" class="btn w-100 fw-bold py-2 rounded text-white d-flex justify-content-center align-items-center gap-2" style="background-color: #25D366;"><i class="bi bi-whatsapp fs-5"></i> Kirim Pesanan</button></div>
    </div>
</div>

<div class="py-5 text-white" style="background-color: <?= esc($profil['warna_header'] ?? '#558b2f') ?>;">
    <div class="container">
        <div class="row">
            <?php foreach($keunggulan as $k): ?>
            <div class="col-md-4 d-flex align-items-start mb-3 mb-md-0">
                <img src="/assets/images/<?= esc($k['icon']) ?>" height="50" class="me-3 object-fit-contain" alt="icon" onerror="this.src='/assets/images/placeholder.jpg'">
                <div>
                    <h6 class="fw-bold mb-1"><?= esc($k['judul']) ?></h6>
                    <small style="opacity: 0.9;"><?= esc($k['deskripsi']) ?></small>
                </div>
            </div>
            <?php endforeach; ?>
        </div>
    </div>
</div>

<footer class="pt-5 pb-4 bg-white border-top"><div class="container"><div class="row"><div class="col-md-6 mb-4 pe-md-5"><h5 class="fw-bold mb-4" style="color: <?= $warnaJudul ?>;">Tentang TokoMadu.com</h5><div class="text-secondary small" style="line-height: 1.8; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;"><?= $profil['tentang_toko'] ?? 'Distributor madu...' ?></div><p class="text-secondary small mt-4"><i class="bi bi-geo-alt-fill text-warning me-2"></i> <?= esc($profil['alamat'] ?? '-') ?></p></div><div class="col-md-6 mb-4 ps-md-5 border-start"><h5 class="fw-bold mb-4" style="color: <?= $warnaJudul ?>;">Hubungi Kami</h5><ul class="list-unstyled text-secondary small" style="line-height: 2;"><?php foreach($kontak as $k): ?><li><i class="bi bi-check2-circle me-2 text-success"></i> <strong><?= esc($k['nama_kontak']) ?>:</strong> <?= esc($k['keterangan_kontak']) ?></li><?php endforeach; ?></ul></div></div><hr class="border-secondary opacity-25 mt-4 mb-4"><div class="d-flex flex-column flex-md-row align-items-center justify-content-between"><div class="d-flex align-items-center mb-3 mb-md-0"><span class="fw-bold me-3 text-dark">Metode Pembayaran :</span><div class="d-flex flex-wrap gap-2"><?php foreach($metodeBayar as $b): ?><div class="border px-3 py-1 rounded bg-white text-dark d-flex align-items-center" style="font-size: 0.8rem;"><?php if(!empty($b['logo'])): ?><img src="/assets/images/<?= esc($b['logo']) ?>" height="15" class="me-2"><?php endif; ?><?= esc($b['metode_pembayaran']) ?></div><?php endforeach; ?></div></div><div class="text-muted small">&copy; <?= date('Y') ?> — Toko Madu Murni dan Herbal Alami</div></div></div></footer>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>

<script>
    function siapkanPesanan(nama, harga, gambar) { document.getElementById('cart-nama').innerText = nama; document.getElementById('cart-harga').innerText = 'Rp ' + parseInt(harga).toLocaleString('id-ID'); document.getElementById('cart-total').innerText = 'Rp ' + parseInt(harga).toLocaleString('id-ID'); document.getElementById('cart-img').src = '/assets/images/' + gambar; document.getElementById('input-produk').value = nama; document.getElementById('input-harga').value = harga; }
    function kirimWA() { let no_wa = "<?= $no_wa ?>"; let produk = document.getElementById('input-produk').value; let nama = document.getElementById('wa_nama').value; let alamat = document.getElementById('wa_alamat').value; let catatan = document.getElementById('wa_catatan').value; let opsiKirim = document.querySelector('input[name="pilih_kirim"]:checked'); let opsiBayar = document.querySelector('input[name="pilih_bayar"]:checked'); if(produk === '') { alert('Silakan klik BUY NOW pada produk terlebih dahulu!'); return; } if(nama === '' || alamat === '') { alert('Mohon lengkapi Nama dan Alamat pengiriman!'); return; } if(!opsiKirim) { alert('Silakan buka dan pilih Metode Pengiriman!'); return; } if(!opsiBayar) { alert('Silakan buka dan pilih Metode Pembayaran!'); return; } let text = `Halo Admin TokoMadu, saya ingin memesan:%0A%0A🛍️ *${produk}*%0A💰 Harga: Rp ${parseInt(document.getElementById('input-harga').value).toLocaleString('id-ID')}%0A%0A*Data Pengiriman:*%0A👤 Nama: ${nama}%0A📍 Alamat: ${alamat}%0A`; if(catatan !== '') { text += `📝 Catatan: ${catatan}%0A`; } text += `%0A📦 *Metode Kirim:* ${opsiKirim.value}%0A💳 *Metode Bayar:* ${opsiBayar.value}%0A%0AMohon info ketersediaan stok dan tagihannya.`; window.open(`https://wa.me/${no_wa}?text=${text}`, '_blank'); }
</script>
</body></html>""",

    # 3. Update Admin View (Tabel Index Keunggulan agar nampilin Gambar)
    "app/Views/admin/keunggulan/index.php": r"""<div class="d-flex justify-content-between align-items-center mb-3"><h2>Data Keunggulan Toko</h2><a href="/admin/keunggulan/create" class="btn btn-primary"><i class="bi bi-plus-circle me-1"></i>Tambah Data</a></div>
<div class="card shadow-sm border-0"><div class="card-body"><table class="table table-striped table-hover"><thead><tr class="table-dark">
<th>ID</th><th>Icon / Gambar</th><th>Judul</th><th>Deskripsi</th><th width="150" class="text-center">Aksi</th></tr></thead><tbody>
<?php foreach($data as $row): ?><tr><td><?= $row['id_keunggulan'] ?></td>
<td><img src="/assets/images/<?= esc($row['icon']) ?>" height="40" class="object-fit-contain bg-secondary p-1 rounded" onerror="this.src='/assets/images/placeholder.jpg'"></td>
<td class="fw-bold"><?= esc($row['judul']) ?></td><td><?= esc($row['deskripsi']) ?></td><td class="text-center">
<a href="/admin/keunggulan/edit/<?= $row['id_keunggulan'] ?>" class="btn btn-warning btn-sm" title="Edit"><i class="bi bi-pencil"></i></a> 
<a href="/admin/keunggulan/delete/<?= $row['id_keunggulan'] ?>" class="btn btn-danger btn-sm" onclick="return confirm('Yakin ingin menghapus?')" title="Hapus"><i class="bi bi-trash"></i></a>
</td></tr><?php endforeach; ?></tbody></table></div></div>""",

    # 4. Update Form Create (Ganti Label ke Gambar)
    "app/Views/admin/keunggulan/create.php": r"""<h2>Tambah Keunggulan</h2><div class="card shadow-sm border-0 p-4 mt-3"><form action="/admin/keunggulan/store" method="post">
<div class="mb-3"><label class="fw-bold">Judul Keunggulan</label><input type="text" name="judul" class="form-control" required></div>
<div class="mb-3"><label class="fw-bold">Deskripsi Singkat</label><textarea name="deskripsi" class="form-control" rows="2" required></textarea></div>
<div class="mb-3"><label class="fw-bold text-success">Nama File Gambar Icon (Misal: icon_wa.png)</label><input type="text" name="icon" class="form-control" placeholder="Pastikan gambar ada di folder assets/images/" required></div>
<button type="submit" class="btn btn-success"><i class="bi bi-save me-1"></i>Simpan Data</button> <a href="/admin/keunggulan" class="btn btn-secondary">Batal</a></form></div>""",

    # 5. Update Form Edit (Ganti Label ke Gambar)
    "app/Views/admin/keunggulan/edit.php": r"""<h2>Edit Keunggulan</h2><div class="card shadow-sm border-0 p-4 mt-3"><form action="/admin/keunggulan/update/<?= $row['id_keunggulan'] ?>" method="post">
<div class="mb-3"><label class="fw-bold">Judul Keunggulan</label><input type="text" name="judul" class="form-control" value="<?= esc($row['judul']) ?>" required></div>
<div class="mb-3"><label class="fw-bold">Deskripsi Singkat</label><textarea name="deskripsi" class="form-control" rows="2" required><?= esc($row['deskripsi']) ?></textarea></div>
<div class="mb-3"><label class="fw-bold text-success">Nama File Gambar Icon</label><input type="text" name="icon" class="form-control" value="<?= esc($row['icon']) ?>" required></div>
<button type="submit" class="btn btn-success"><i class="bi bi-save me-1"></i>Update Data</button> <a href="/admin/keunggulan" class="btn btn-secondary">Batal</a></form></div>"""
}

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
print("Perbaikan Keunggulan Selesai!")