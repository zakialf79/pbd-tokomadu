<div class="container my-5">
    <div class="row justify-content-center">
        <div class="col-md-10">
            <h2 class="text-center mb-4">Tentang Kami</h2>
            <hr>
            <div class="content mt-4 leading-relaxed text-secondary" style="font-size: 1.1rem;">
                <?php if (!empty($profil) && isset($profil['tentang_kami'])) : ?>
                    <?= $profil['tentang_kami']; ?>
                <?php else : ?>
                    <p class="text-center">Toko Madu menyediakan madu asli murni berkualitas tinggi langsung dari peternakan lebah terbaik.</p>
                <?php endif; ?>
            </div>
        </div>
    </div>
</div>