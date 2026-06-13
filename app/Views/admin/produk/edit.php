<h2>Edit Produk</h2><div class="card shadow-sm border-0 p-4 mt-3"><form action="/admin/produk/update/<?= $produk['id_produk'] ?>" method="post">
<div class="row"><div class="col-md-6">
<div class="mb-3"><label class="fw-bold">Kategori</label><select name="id_kategori" class="form-select">
<?php foreach($kategoris as $k): ?>
    <option value="<?= $k['id_kategori'] ?>" <?= ($produk['id_kategori'] == $k['id_kategori']) ? 'selected' : '' ?>><?= esc($k['jenis_kategori']) ?></option>
<?php endforeach; ?>
</select></div>
<div class="mb-3"><label class="fw-bold">Nama Produk</label><input type="text" name="nama_produk" class="form-control" value="<?= esc($produk['nama_produk']) ?>" required></div>
<div class="mb-3"><label class="fw-bold">Nama File Gambar</label><input type="text" name="gambar" class="form-control" value="<?= esc($produk['gambar']) ?>" required></div>
</div><div class="col-md-6">
<div class="mb-3"><label class="fw-bold">Harga (Rp)</label><input type="number" name="harga" class="form-control" value="<?= esc($produk['harga']) ?>" required></div>
<div class="mb-3"><label class="fw-bold">Berat (gram)</label><input type="number" name="berat" class="form-control" value="<?= esc($produk['berat']) ?>" required></div>
<div class="mb-3"><label class="fw-bold">Deskripsi Khasiat</label><textarea name="deskripsi" class="form-control" rows="4"><?= esc($produk['deskripsi']) ?></textarea></div>
</div></div><button type="submit" class="btn btn-success mt-3"><i class="bi bi-save me-1"></i>Update Produk</button> <a href="/admin/produk" class="btn btn-secondary mt-3">Batal</a></form></div>