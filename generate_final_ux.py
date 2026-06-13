import os

files = {
    # 1. UPDATE CHECKOUT CONTROLLER (Format WA Persis Sesuai Request)
    "app/Controllers/Checkout.php": r"""<?php namespace App\Controllers; use App\Models\PelangganModel; use App\Models\PesananModel; use App\Models\DetailPesananModel; use App\Models\ProdukModel; use App\Models\ProfilTokoModel;
class Checkout extends BaseController {
    public function proses() {
        $pelangganModel = new PelangganModel(); $pesananModel = new PesananModel(); $detailModel = new DetailPesananModel();
        
        $no_telepon = $this->request->getPost('no_telepon');
        $pelanggan = $pelangganModel->where('no_telepon', $no_telepon)->first();
        if(!$pelanggan) { $pelangganModel->insert(['nama_pelanggan' => $this->request->getPost('nama_pelanggan'), 'no_telepon' => $no_telepon, 'alamat_pelanggan' => $this->request->getPost('alamat')]); $id_pelanggan = $pelangganModel->getInsertID(); } 
        else { $pelangganModel->update($pelanggan['id_pelanggan'], ['nama_pelanggan' => $this->request->getPost('nama_pelanggan'), 'alamat_pelanggan' => $this->request->getPost('alamat')]); $id_pelanggan = $pelanggan['id_pelanggan']; }

        $pesananModel->insert(['id_pelanggan' => $id_pelanggan, 'id_pengiriman' => $this->request->getPost('id_pengiriman'), 'id_pembayaran' => $this->request->getPost('id_pembayaran'), 'catatan_pesanan' => $this->request->getPost('catatan'), 'total_pesanan' => $this->request->getPost('harga'), 'berat' => 1000, 'status' => 'Pending']);
        $id_pesanan = $pesananModel->getInsertID();
        $detailModel->insert(['id_pesanan' => $id_pesanan, 'id_produk' => $this->request->getPost('id_produk'), 'kuantitas' => 1, 'harga_satuan' => $this->request->getPost('harga')]);

        $profil = (new ProfilTokoModel())->first(); $no_wa = $profil['whatsapp'] ?? ''; if(substr($no_wa, 0, 1) == '0') { $no_wa = '62' . substr($no_wa, 1); }
        
        $harga_format = number_format($this->request->getPost('harga'),0,',','.');
        $catatan = $this->request->getPost('catatan') ?: '-';
        
        // FORMAT WA SUPER RAPI
        $text = "Halo admin, saya mau pesan :%0A%0A*".$this->request->getPost('nama_produk')."*%0A%0A    Qty & Harga : *1* x ".$harga_format." = *".$harga_format."*%0A    Keterangan : -%0A%0A= = = = = = = = = = = = = = =%0A%0ABerat Pesanan = *1 Kg*%0ATotal ( 1 Pesanan ) = *".$harga_format."*%0A%0A= = = = = = = = = = = = = = =%0A%0AInformasi Pemesan :%0A%0A*".$this->request->getPost('nama_pelanggan')."* ( ".$no_telepon." )%0A%0A*Alamat Pemesan* :%0A%0A".$this->request->getPost('alamat')."%0A%0A*Catatan Pesanan* : ".$catatan."%0A%0A*Metode Pengiriman* : ".$this->request->getPost('nama_kirim')."%0A".$this->request->getPost('ket_kirim')."%0A%0A*Metode Pembayaran* : ".$this->request->getPost('nama_bayar')."%0A".$this->request->getPost('ket_bayar')."%0A%0Avia. https://www.tokomadu.com";
        
        return $this->response->setJSON(['status' => 'success', 'wa_link' => 'https://wa.me/'.$no_wa.'?text='.$text]);
    }
}""",

    # 2. UPDATE FOOTER (UI Select Box & Card Info ala Screenshot)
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
            <div class="mb-3 d-flex align-items-center"><i class="bi bi-person text-muted me-2 fs-5"></i><input type="text" id="wa_nama" class="form-control border-0 border-bottom rounded-0 px-0 shadow-none" required placeholder="Nama Lengkap"></div>
            <div class="mb-3 d-flex align-items-center"><i class="bi bi-telephone text-muted me-2 fs-5"></i><input type="number" id="wa_hp" class="form-control border-0 border-bottom rounded-0 px-0 shadow-none" required placeholder="0812..."></div>
            <div class="mb-3 d-flex align-items-center"><i class="bi bi-house text-muted me-2 fs-5"></i><textarea id="wa_alamat" class="form-control border-0 border-bottom rounded-0 px-0 shadow-none" rows="1" required placeholder="Alamat Lengkap"></textarea></div>
            <div class="mb-1 d-flex align-items-center"><i class="bi bi-pencil text-muted me-2 fs-5"></i><input type="text" id="wa_catatan" class="form-control border-0 border-bottom rounded-0 px-0 shadow-none" placeholder="Catatan Pesanan"></div>
        </div>

        <div class="mb-3">
            <div id="card-kirim" class="card p-3 mb-2 shadow-sm border-0 d-none" style="border-radius: 10px;">
                <div class="d-flex justify-content-between align-items-center">
                    <div><h6 class="mb-1 text-success fw-bold" style="font-size: 0.85rem;" id="judul-kirim"></h6><div class="text-dark" style="font-size: 0.75rem;" id="ket-kirim"></div></div>
                    <img id="logo-kirim" src="" height="25" class="d-none">
                </div>
            </div>
            <div class="d-flex align-items-center border bg-white rounded overflow-hidden">
                <div class="px-3 text-muted"><i class="bi bi-box-seam"></i></div>
                <select class="form-select border-0 shadow-none py-2" id="select-kirim" onchange="updateKirim()">
                    <option value="" selected disabled>Metode Pengiriman</option>
                    <?php foreach($metodeKirim as $k): ?><option value="<?= $k['id_pengiriman'] ?>" data-nama="<?= esc($k['metode_pengiriman']) ?>" data-ket="<?= esc($k['keterangan_pengiriman']) ?>" data-logo="<?= esc($k['logo']) ?>"><?= esc($k['metode_pengiriman']) ?></option><?php endforeach; ?>
                </select>
            </div>
        </div>

        <div class="mb-3">
            <div id="card-bayar" class="card p-3 mb-2 shadow-sm border-0 d-none" style="border-radius: 10px;">
                <div class="d-flex justify-content-between align-items-center">
                    <div><h6 class="mb-1 text-success fw-bold" style="font-size: 0.85rem;" id="judul-bayar"></h6><div class="text-dark" style="font-size: 0.75rem;" id="ket-bayar"></div></div>
                    <img id="logo-bayar" src="" height="25" class="d-none">
                </div>
            </div>
            <div class="d-flex align-items-center border bg-white rounded overflow-hidden">
                <div class="px-3 text-muted"><i class="bi bi-wallet2"></i></div>
                <select class="form-select border-0 shadow-none py-2" id="select-bayar" onchange="updateBayar()">
                    <option value="" selected disabled>Metode Pembayaran</option>
                    <?php foreach($metodeBayar as $b): ?><option value="<?= $b['id_pembayaran'] ?>" data-nama="<?= esc($b['metode_pembayaran']) ?>" data-ket="<?= esc($b['keterangan_pembayaran']) ?>" data-logo="<?= esc($b['logo']) ?>"><?= esc($b['metode_pembayaran']) ?></option><?php endforeach; ?>
                </select>
            </div>
        </div>

        <div class="mt-auto bg-white p-3 border rounded shadow-sm"><div class="d-flex justify-content-between mb-1"><span class="text-muted small">Berat Pesanan</span><span class="fw-bold text-success small">1 Kg</span></div><div class="d-flex justify-content-between mb-3"><span class="text-muted small">Total ( 1 Pesanan )</span><span class="fw-bold text-success" id="cart-total">Rp 0</span></div>
        <button type="button" id="btn-checkout" onclick="prosesCheckout()" class="btn w-100 fw-bold py-2 rounded text-white d-flex justify-content-center align-items-center gap-2" style="background-color: #25D366;"><i class="bi bi-whatsapp fs-5"></i> Kirim Pesanan</button></div>
    </div>
</div>

<div class="py-5 text-white" style="background-color: <?= esc($profil['warna_header'] ?? '#558b2f') ?>;"><div class="container"><div class="row"><?php foreach($keunggulan as $k): ?><div class="col-md-4 d-flex align-items-start mb-3 mb-md-0"><img src="/assets/images/<?= esc($k['icon']) ?>" height="50" class="me-3 object-fit-contain" onerror="this.src='/assets/images/placeholder.jpg'"><div><h6 class="fw-bold mb-1"><?= esc($k['judul']) ?></h6><small style="opacity: 0.9;"><?= esc($k['deskripsi']) ?></small></div></div><?php endforeach; ?></div></div></div>
<footer class="pt-5 pb-4 bg-white border-top"><div class="container"><div class="row"><div class="col-md-6 mb-4 pe-md-5"><h5 class="fw-bold mb-4" style="color: <?= $warnaJudul ?>;">Tentang TokoMadu.com</h5><div class="text-secondary small" style="line-height: 1.8;"><?= $profil['tentang_toko'] ?? 'Distributor madu...' ?></div><p class="text-secondary small mt-4"><i class="bi bi-geo-alt-fill text-warning me-2"></i> <?= esc($profil['alamat'] ?? '-') ?></p></div><div class="col-md-6 mb-4 ps-md-5 border-start"><h5 class="fw-bold mb-4" style="color: <?= $warnaJudul ?>;">Hubungi Kami</h5><ul class="list-unstyled text-secondary small" style="line-height: 2;"><?php foreach($kontak as $k): ?><li><i class="bi bi-check2-circle me-2 text-success"></i> <strong><?= esc($k['nama_kontak']) ?>:</strong> <?= esc($k['keterangan_kontak']) ?></li><?php endforeach; ?></ul></div></div><hr class="border-secondary opacity-25 mt-4 mb-4"><div class="d-flex flex-column flex-md-row align-items-center justify-content-between"><div class="d-flex align-items-center mb-3 mb-md-0"><span class="fw-bold me-3 text-dark">Metode Pembayaran :</span><div class="d-flex flex-wrap gap-2"><?php foreach($metodeBayar as $b): ?><div class="border px-3 py-1 rounded bg-white text-dark d-flex align-items-center" style="font-size: 0.8rem;"><?php if(!empty($b['logo'])): ?><img src="/assets/images/<?= esc($b['logo']) ?>" height="15" class="me-2"><?php endif; ?><?= esc($b['metode_pembayaran']) ?></div><?php endforeach; ?></div></div><div class="text-muted small">&copy; <?= date('Y') ?> — Toko Madu Murni dan Herbal Alami</div></div></div></footer>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>

<script>
    function updateKirim() { let sel = document.getElementById('select-kirim'); let opt = sel.options[sel.selectedIndex]; document.getElementById('card-kirim').classList.remove('d-none'); document.getElementById('judul-kirim').innerText = opt.getAttribute('data-nama'); document.getElementById('ket-kirim').innerText = opt.getAttribute('data-ket'); let logo = opt.getAttribute('data-logo'); if(logo) { document.getElementById('logo-kirim').src = '/assets/images/' + logo; document.getElementById('logo-kirim').classList.remove('d-none'); } else { document.getElementById('logo-kirim').classList.add('d-none'); } }
    function updateBayar() { let sel = document.getElementById('select-bayar'); let opt = sel.options[sel.selectedIndex]; document.getElementById('card-bayar').classList.remove('d-none'); document.getElementById('judul-bayar').innerText = opt.getAttribute('data-nama'); document.getElementById('ket-bayar').innerText = opt.getAttribute('data-ket'); let logo = opt.getAttribute('data-logo'); if(logo) { document.getElementById('logo-bayar').src = '/assets/images/' + logo; document.getElementById('logo-bayar').classList.remove('d-none'); } else { document.getElementById('logo-bayar').classList.add('d-none'); } }

    function siapkanPesanan(id, nama, harga, gambar) { document.getElementById('input-id-produk').value = id; document.getElementById('input-produk').value = nama; document.getElementById('input-harga').value = harga; document.getElementById('cart-nama').innerText = nama; document.getElementById('cart-harga').innerText = 'Rp ' + parseInt(harga).toLocaleString('id-ID'); document.getElementById('cart-total').innerText = parseInt(harga).toLocaleString('id-ID'); document.getElementById('cart-img').src = '/assets/images/' + gambar; }
    
    function prosesCheckout() { 
        let id_produk = document.getElementById('input-id-produk').value; let nama_produk = document.getElementById('input-produk').value; let harga = document.getElementById('input-harga').value;
        let nama = document.getElementById('wa_nama').value; let no_hp = document.getElementById('wa_hp').value; let alamat = document.getElementById('wa_alamat').value; let catatan = document.getElementById('wa_catatan').value; 
        let selKirim = document.getElementById('select-kirim'); let selBayar = document.getElementById('select-bayar');
        
        if(id_produk === '') { alert('Pilih produk dulu!'); return; } 
        if(nama === '' || no_hp === '' || alamat === '') { alert('Lengkapi Data Pelanggan!'); return; } 
        if(selKirim.value === '' || selBayar.value === '') { alert('Pilih Metode Pengiriman & Pembayaran!'); return; } 
        
        let optKirim = selKirim.options[selKirim.selectedIndex]; let optBayar = selBayar.options[selBayar.selectedIndex];
        let btn = document.getElementById('btn-checkout'); btn.innerHTML = '<span class="spinner-border spinner-border-sm"></span> Memproses...'; btn.disabled = true;

        let formData = new FormData();
        formData.append('id_produk', id_produk); formData.append('nama_produk', nama_produk); formData.append('harga', harga);
        formData.append('nama_pelanggan', nama); formData.append('no_telepon', no_hp); formData.append('alamat', alamat); formData.append('catatan', catatan);
        formData.append('id_pengiriman', selKirim.value); formData.append('nama_kirim', optKirim.getAttribute('data-nama')); formData.append('ket_kirim', optKirim.getAttribute('data-ket'));
        formData.append('id_pembayaran', selBayar.value); formData.append('nama_bayar', optBayar.getAttribute('data-nama')); formData.append('ket_bayar', optBayar.getAttribute('data-ket'));

        fetch('/checkout/proses', { method: 'POST', body: formData }).then(res => res.json()).then(data => { if(data.status === 'success') { window.open(data.wa_link, '_blank'); location.reload(); } });
    }
</script>
</body></html>""",

    # 3. CONTROLLER PELANGGAN DI ADMIN
    "app/Controllers/Admin/Pelanggan.php": r"""<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\PelangganModel; 
class Pelanggan extends BaseController {
    public function index() { $m = new PelangganModel(); echo view('admin/layout/header',['title'=>'Data Pelanggan']); echo view('admin/pelanggan/index',['data'=>$m->findAll()]); echo view('admin/layout/footer'); }
    public function edit($id) { $m = new PelangganModel(); echo view('admin/layout/header',['title'=>'Edit Pelanggan']); echo view('admin/pelanggan/edit',['row'=>$m->find($id)]); echo view('admin/layout/footer'); }
    public function update($id) { $m = new PelangganModel(); $m->update($id, $this->request->getPost()); return redirect()->to('/admin/pelanggan'); }
    public function delete($id) { $m = new PelangganModel(); try { $m->delete($id); } catch(\Exception $e) { session()->setFlashdata('error', 'Gagal hapus: Pelanggan ini punya riwayat pesanan.'); } return redirect()->to('/admin/pelanggan'); }
}""",

    # 4. VIEW INDEX PELANGGAN
    "app/Views/admin/pelanggan/index.php": r"""<div class="d-flex justify-content-between align-items-center mb-3"><h2>Data Pelanggan (Leads)</h2></div>
<?php if(session()->getFlashdata('error')): ?><div class="alert alert-danger"><?= session()->getFlashdata('error') ?></div><?php endif; ?>
<div class="card shadow-sm border-0"><div class="card-body"><table class="table table-striped table-hover"><thead><tr class="table-dark">
<th>ID</th><th>Nama Pelanggan</th><th>No. WhatsApp</th><th>Alamat Lengkap</th><th width="120" class="text-center">Aksi</th></tr></thead><tbody>
<?php foreach($data as $row): ?><tr><td><?= $row['id_pelanggan'] ?></td><td class="fw-bold"><?= esc($row['nama_pelanggan']) ?></td>
<td><a href="https://wa.me/<?= $row['no_telepon'] ?>" target="_blank" class="text-decoration-none text-success"><i class="bi bi-whatsapp"></i> <?= esc($row['no_telepon']) ?></a></td>
<td><?= esc($row['alamat_pelanggan']) ?></td><td class="text-center">
<a href="/admin/pelanggan/edit/<?= $row['id_pelanggan'] ?>" class="btn btn-warning btn-sm" title="Edit"><i class="bi bi-pencil"></i></a> 
<a href="/admin/pelanggan/delete/<?= $row['id_pelanggan'] ?>" class="btn btn-danger btn-sm" onclick="return confirm('Yakin ingin menghapus?')" title="Hapus"><i class="bi bi-trash"></i></a>
</td></tr><?php endforeach; ?>
<?php if(empty($data)): ?><tr><td colspan="5" class="text-center text-muted py-3">Belum ada pelanggan terdaftar.</td></tr><?php endif; ?>
</tbody></table></div></div>""",

    # 5. VIEW EDIT PELANGGAN
    "app/Views/admin/pelanggan/edit.php": r"""<h2>Edit Data Pelanggan</h2><div class="card shadow-sm border-0 p-4 mt-3"><form action="/admin/pelanggan/update/<?= $row['id_pelanggan'] ?>" method="post">
<div class="mb-3"><label class="fw-bold">Nama Lengkap</label><input type="text" name="nama_pelanggan" class="form-control" value="<?= esc($row['nama_pelanggan']) ?>" required></div>
<div class="mb-3"><label class="fw-bold">No. Telepon / WhatsApp</label><input type="text" name="no_telepon" class="form-control" value="<?= esc($row['no_telepon']) ?>" required></div>
<div class="mb-3"><label class="fw-bold">Alamat Lengkap</label><textarea name="alamat_pelanggan" class="form-control" rows="3" required><?= esc($row['alamat_pelanggan']) ?></textarea></div>
<button type="submit" class="btn btn-success"><i class="bi bi-save me-1"></i>Update Data</button> <a href="/admin/pelanggan" class="btn btn-secondary">Batal</a></form></div>""",

    # 6. UPDATE SIDEBAR HEADER (Menambah Menu Pelanggan)
    "app/Views/admin/layout/header.php": r"""<!DOCTYPE html><html lang="id"><head><title><?= $title ?></title><link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.1/font/bootstrap-icons.css"></head><body class="bg-light"><div class="container-fluid"><div class="row"><div class="col-md-3 col-lg-2 bg-dark text-white min-vh-100 p-3 shadow"><h4 class="text-center fw-bold text-warning mb-4"><i class="bi bi-hexagon-fill me-2"></i>Admin Panel</h4><ul class="nav flex-column gap-2"><li class="nav-item"><a class="nav-link text-white" href="/admin/dashboard"><i class="bi bi-speedometer2 me-2"></i> Dashboard</a></li><li class="nav-item"><a class="nav-link text-warning fw-bold bg-secondary bg-opacity-25 rounded" href="/admin/pesanan"><i class="bi bi-cart-check me-2"></i> Data Pesanan</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/pelanggan"><i class="bi bi-people me-2"></i> Data Pelanggan</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/banner"><i class="bi bi-images me-2"></i> Banner</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/keunggulan"><i class="bi bi-star me-2"></i> Keunggulan</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/kategori"><i class="bi bi-tags me-2"></i> Kategori</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/produk"><i class="bi bi-box-seam me-2"></i> Produk</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/pengiriman"><i class="bi bi-truck me-2"></i> Pengiriman</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/pembayaran"><i class="bi bi-wallet2 me-2"></i> Pembayaran</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/kontak"><i class="bi bi-person-lines-fill me-2"></i> Data Kontak</a></li><li class="nav-item"><a class="nav-link text-white" href="/admin/profil"><i class="bi bi-shop me-2"></i> Profil Toko</a></li><li class="nav-item mt-5"><a class="nav-link text-danger" href="/admin/logout"><i class="bi bi-box-arrow-left me-2"></i> Logout</a></li></ul></div><div class="col-md-9 col-lg-10 p-4">"""
}

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
print("Menu Pelanggan, Format WA rapi, dan UI Dropdown berhasil dipasang!")