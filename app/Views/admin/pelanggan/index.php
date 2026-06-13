<div class="d-flex justify-content-between align-items-center mb-3"><h2>Data Pelanggan (Leads)</h2></div>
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
</tbody></table></div></div>