<div class="d-flex justify-content-between align-items-center mb-3"><h2>Data Pengiriman</h2><a href="/admin/pengiriman/create" class="btn btn-primary"><i class="bi bi-plus-circle me-1"></i>Tambah</a></div>
    <?php if(session()->getFlashdata('error')): ?><div class="alert alert-danger"><?= session()->getFlashdata('error') ?></div><?php endif; ?>
    <div class="card shadow-sm border-0"><div class="card-body"><table class="table table-striped table-hover"><thead><tr class="table-dark">
    <th>ID</th><th>Data Inti</th><th width="150" class="text-center">Aksi</th></tr></thead><tbody>
    <?php foreach($data as $row): ?><tr><td><?= $row['id_pengiriman'] ?></td><td class="fw-bold"><?= esc($row['metode_pengiriman']) ?></td><td class="text-center">
    <a href="/admin/pengiriman/edit/<?= $row['id_pengiriman'] ?>" class="btn btn-warning btn-sm" title="Edit"><i class="bi bi-pencil"></i></a> 
    <a href="/admin/pengiriman/delete/<?= $row['id_pengiriman'] ?>" class="btn btn-danger btn-sm" onclick="return confirm('Yakin ingin menghapus data ini?')" title="Hapus"><i class="bi bi-trash"></i></a>
    </td></tr><?php endforeach; ?></tbody></table></div></div>