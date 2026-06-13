<h3 class="fw-bold mb-4">Detail Pemesanan</h3>

<div class="row">
    <div class="col-md-7">
        <div class="card border-0 shadow-sm p-4 mb-4">
            <form action="/checkout/proses" method="post">
            <input type="hidden" name="id_produk" value="<?= esc($id_produk) ?>">
            <input type="hidden" name="kuantitas" value="<?= esc($kuantitas) ?>">    
                <h5 class="fw-bold mb-3">Informasi Pelanggan</h5>
                <div class="mb-3">
                    <label class="form-label">Nama Lengkap</label>
                    <input type="text" name="nama_pelanggan" class="form-control" required>
                </div>
                <div class="mb-3">
                    <label class="form-label">No. Telepon / WhatsApp</label>
                    <input type="text" name="no_telepon" class="form-control" required>
                </div>
                <div class="mb-3">
                    <label class="form-label">Alamat Lengkap</label>
                    <textarea name="alamat_pelanggan" class="form-control" rows="3" required></textarea>
                </div>

                <hr class="my-4">

                <h5 class="fw-bold mb-3">Metode Pengiriman & Pembayaran</h5>
                <div class="row">
                    <div class="col-md-6 mb-3">
                        <label class="form-label">Pengiriman</label>
                        <select name="id_pengiriman" class="form-select">
                            <option value="1">Pesan Antar (Kota Padang)</option>
                            <option value="2">Ekspedisi (JNE/J&T)</option>
                        </select>
                    </div>
                    <div class="col-md-6 mb-3">
                        <label class="form-label">Pembayaran</label>
                        <select name="id_pembayaran" class="form-select">
                            <option value="1">Transfer BCA</option>
                            <option value="2">Transfer Mandiri</option>
                            <option value="3">ShopeePay</option>
                        </select>
                    </div>
                </div>

                <div class="mb-3">
                    <label class="form-label">Catatan Pesanan (Opsional)</label>
                    <textarea name="catatan_pesanan" class="form-control" rows="2" placeholder="Contoh: Titip di pos satpam"></textarea>
                </div>
                
                <button type="submit" class="btn btn-success w-100 btn-lg rounded-pill mt-3">
                    KIRIM PESANAN (KE WHATSAPP ADMIN)
                </button>
            </form>
        </div>
    </div>

    <div class="col-md-5">
        <div class="card border-0 shadow-sm p-4 sticky-top" style="top: 20px;">
            <h5 class="fw-bold mb-3">Ringkasan Pesanan</h5>
            <div class="d-flex align-items-center mb-3 pb-3 border-bottom">
                <img src="/assets/images/produk_seefa.jpg" class="rounded me-3" style="width: 60px;">
                <div>
                    <h6 class="mb-0 fw-bold">Madu Kelengkeng Seribu Bunga 1 Kg</h6>
                    <small class="text-muted">1 x Rp 105.000</small>
                </div>
            </div>
            
            <div class="d-flex justify-content-between mb-2">
                <span>Berat Total</span>
                <span class="fw-bold">1 Kg</span>
            </div>
            <div class="d-flex justify-content-between mb-3">
                <span class="fw-bold fs-5">Total Bayar</span>
                <span class="text-success fw-bold fs-5">Rp 105.000</span>
            </div>
        </div>
    </div>
</div>