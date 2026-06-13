</div> <!-- Menutup container utama halaman katalog produk secara aman -->

<?php
// 📡 QUERY AMAN: Mengambil data kontak dan profil toko dari database
$db = \Config\Database::connect();
try {
    $kontak_data = $db->query("SELECT * FROM kontak LIMIT 1")->getRowArray();
    $profil_data = $db->query("SELECT * FROM profil_toko LIMIT 1")->getRowArray();
} catch (\Exception $e) {
    $kontak_data = [];
    $profil_data = [];
}
?>

<!-- 🟢 SECTION KEUNGGULAN (BAR IJO) -->
<div class="text-white py-4 mt-5 shadow-sm" style="background-color: #5f8923 !important; width: 100%;">
    <div class="container-xl">
        <div class="row text-center text-md-start g-4">
            
            <div class="col-md-4 d-flex align-items-center justify-content-center justify-content-md-start gap-3">
                <img src="<?= base_url('assets/images/whatsapp.png'); ?>" alt="WhatsApp" style="width: 45px; height: 45px; object-fit: contain;">
                <div>
                    <h6 class="fw-bold mb-1 m-0 p-0 text-white" style="font-size: 1rem;">Pesan via WhatsApp</h6>
                    <small class="opacity-90 d-block lh-sm" style="font-size: 0.85rem;">Proses Pemesanan Mudah (via WhatsApp). Instan checkout, tanpa registrasi / login.</small>
                </div>
            </div>
            
            <div class="col-md-4 d-flex align-items-center justify-content-center justify-content-md-start gap-3">
                <img src="<?= base_url('assets/images/box.png'); ?>" alt="Gratis Ongkir" style="width: 45px; height: 45px; object-fit: contain;">
                <div>
                    <h6 class="fw-bold mb-1 m-0 p-0 text-white" style="font-size: 1rem;">Gratis Ongkir</h6>
                    <small class="opacity-90 d-block lh-sm" style="font-size: 0.85rem;">Gratis Ongkir s.d. Rp 10k untuk pembelian minimal Rp 100k</small>
                </div>
            </div>
            
            <div class="col-md-4 d-flex align-items-center justify-content-center justify-content-md-start gap-3">
                <img src="<?= base_url('assets/images/wallet.png'); ?>" alt="Metode Pembayaran" style="width: 45px; height: 45px; object-fit: contain;">
                <div>
                    <h6 class="fw-bold mb-1 m-0 p-0 text-white" style="font-size: 1rem;">Metode Pembayaran Lengkap</h6>
                    <small class="opacity-90 d-block lh-sm" style="font-size: 0.85rem;">Bayar via Bank Transfer atau E-Wallet? Bisa banget!</small>
                </div>
            </div>

        </div>
    </div>
</div>

<!-- 🟤 SECTION FOOTER UTAMA (KONTEN PUTIH) -->
<footer class="bg-white text-dark pt-5 pb-3 border-top" style="font-size: 0.9rem; width: 100%;">
    <div class="container-xl">
        <div class="row g-4 justify-content-between mb-4">
            
            <div class="col-md-6 col-lg-7 text-start">
                <h5 class="fw-bold mb-3" style="color: #5f8923; font-size: 1.1rem;">Tentang TokoMadu.com</h5>
                <p class="text-muted m-0 p-0 lh-lg" style="text-align: justify; max-width: 95%;">
                    <?= !empty($profil_data['tentang']) ? esc($profil_data['tentang']) : 'Distributor madu murni dan aneka herbal sejak tahun 2010. Produk yang tersedia telah terstandardisasi dengan baik, memiliki sertifikasi dari Dinas Kesehatan, Badan Pengawas Obat dan Makanan (BPOM) RI, dan jaminan halal dari LPPOM MUI.'; ?>
                </p>
            </div>
            
            <div class="col-md-5 col-lg-4 text-start">
                <h5 class="fw-bold mb-3" style="color: #5f8923; font-size: 1.1rem;">Hubungi Kami</h5>
                <div class="text-muted lh-md">
                    <p class="mb-2"><?= !empty($kontak_data['alamat']) ? esc($kontak_data['alamat']) : 'Gambiran UH 5, Umbulharjo - Kota Yogyakarta'; ?></p>
                    <p class="mb-2">Instagram: <?= !empty($kontak_data['instagram']) ? esc($kontak_data['instagram']) : '@tokomaducom'; ?></p>
                    <p class="mb-2">WhatsApp: <?= !empty($kontak_data['whatsapp']) ? esc($kontak_data['whatsapp']) : '081228444430'; ?></p>
                    <p class="mb-0">E-mail: <?= !empty($kontak_data['email']) ? esc($kontak_data['email']) : 'cs.tokomadu@gmail.com'; ?></p>
                </div>
            </div>

        </div>

        <!-- 💳 LOGO METODE PEMBAYARAN -->
        <div class="d-flex flex-wrap align-items-center gap-3 py-4 border-top border-bottom border-light-subtle">
            <span class="fw-bold text-dark me-2" style="font-size: 0.85rem;">Metode Pembayaran :</span>
            
            <div class="d-flex align-items-center border px-3 py-2 bg-light" style="border-radius: 20px; gap: 8px; font-size: 0.8rem; font-weight: 500;">
                <img src="<?= base_url('assets/images/bca.png'); ?>" alt="BCA" style="height: 18px; width: auto; object-fit: contain;">
                <span>Transfer BCA</span>
            </div>

            <div class="d-flex align-items-center border px-3 py-2 bg-light" style="border-radius: 20px; gap: 8px; font-size: 0.8rem; font-weight: 500;">
                <img src="<?= base_url('assets/images/mandiri.png'); ?>" alt="Mandiri" style="height: 16px; width: auto; object-fit: contain;">
                <span>Transfer Mandiri</span>
            </div>

            <div class="d-flex align-items-center border px-3 py-2 bg-light" style="border-radius: 20px; gap: 8px; font-size: 0.8rem; font-weight: 500;">
                <img src="<?= base_url('assets/images/gopay.png'); ?>" alt="GoPay" style="height: 18px; width: auto; object-fit: contain;">
                <span>Transfer Go-Pay</span>
            </div>

            <div class="d-flex align-items-center border px-3 py-2 bg-light" style="border-radius: 20px; gap: 8px; font-size: 0.8rem; font-weight: 500;">
                <img src="<?= base_url('assets/images/shopeepay.png'); ?>" alt="ShopeePay" style="height: 18px; width: auto; object-fit: contain;">
                <span>Transfer Shopee-Pay</span>
            </div>
        </div>

        <!-- 📱 SOSIAL MEDIA & COPYRIGHT -->
        <div class="d-flex justify-content-between align-items-center pt-4 text-muted" style="font-size: 0.8rem;">
            <div class="d-flex gap-3 align-items-center">
                <a href="#" class="text-decoration-none">
                    <img src="<?= base_url('assets/images/instagram.png'); ?>" alt="Instagram" style="width: 22px; height: 22px; object-fit: contain;">
                </a>
                <a href="#" class="text-decoration-none">
                    <img src="<?= base_url('assets/images/facebook.png'); ?>" alt="Facebook" style="width: 22px; height: 22px; object-fit: contain;">
                </a>
            </div>
            <div>
                &copy;2010-2026 — <span class="fw-bold text-secondary">Toko Madu Murni dan Herbal Alami</span>
            </div>
        </div>

    </div>
</footer>

<!-- 💬 FLOATING WHATSAPP BUTTON -->
<a href="https://wa.me/<?= !empty($kontak_data['whatsapp']) ? esc($kontak_data['whatsapp']) : '6281228444430'; ?>" target="_blank" class="position-fixed" style="bottom: 25px; right: 25px; z-index: 2000; text-decoration: none;">
    <img src="<?= base_url('assets/images/whatsapp.png'); ?>" alt="WhatsApp Chat" style="width: 50px; height: 50px; object-fit: contain;">
</a>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>

</body>
</html>