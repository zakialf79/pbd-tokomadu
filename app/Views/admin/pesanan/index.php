<div class="d-flex justify-content-between align-items-center mb-3"><h2>Daftar Pesanan Pelanggan</h2></div>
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
</tbody></table></div></div></div>