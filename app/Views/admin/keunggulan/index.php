<div class="d-flex justify-content-between align-items-center mb-3"><h2>Data Keunggulan Toko</h2><a href="/admin/keunggulan/create" class="btn btn-primary"><i class="bi bi-plus-circle me-1"></i>Tambah Data</a></div>
<div class="card shadow-sm border-0"><div class="card-body"><table class="table table-striped table-hover"><thead><tr class="table-dark">
<th>ID</th><th>Icon / Gambar</th><th>Judul</th><th>Deskripsi</th><th width="150" class="text-center">Aksi</th></tr></thead><tbody>
<?php foreach($data as $row): ?><tr><td><?= $row['id_keunggulan'] ?></td>
<td><img src="/assets/images/<?= esc($row['icon']) ?>" height="40" class="object-fit-contain bg-secondary p-1 rounded" onerror="this.src='/assets/images/placeholder.jpg'"></td>
<td class="fw-bold"><?= esc($row['judul']) ?></td><td><?= esc($row['deskripsi']) ?></td><td class="text-center">
<a href="/admin/keunggulan/edit/<?= $row['id_keunggulan'] ?>" class="btn btn-warning btn-sm" title="Edit"><i class="bi bi-pencil"></i></a> 
<a href="/admin/keunggulan/delete/<?= $row['id_keunggulan'] ?>" class="btn btn-danger btn-sm" onclick="return confirm('Yakin ingin menghapus?')" title="Hapus"><i class="bi bi-trash"></i></a>
</td></tr><?php endforeach; ?></tbody></table></div></div>