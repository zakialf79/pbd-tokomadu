<!DOCTYPE html>
<html lang='id'>
<head>
    <meta charset='UTF-8'/>
    <meta content='width=device-width, initial-scale=1, maximum-scale=1' name='viewport'/>
    <script src='https://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js'></script>
    <link href='https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css' rel='stylesheet'>
    <link href='<?= base_url('favicon.ico'); ?>' rel='icon'/>
    <title><?= $title ?? 'Toko Madu Murni dan Herbal Alami'; ?></title>
    
    <style type='text/css'>
        :root {
            --key: #5f8923; --black: #000000; --silver: #f5f5f5; --gray: #818181;
            --border: rgba(0 0 0 / 7.5%); --radius: 12px;
            --card_shadow : 0 10px 15px -3px rgb(0 0 0 / 5%), 0 4px 6px -2px rgb(0 0 0 / 5%);
        }
        body { background: #f8f9fa !important; color: var(--black) !important; min-height: 100vh !important; }
        
        #header { position: sticky !important; top: 0 !important; z-index: 1020 !important; background: var(--key) !important; width: 100% !important; box-shadow: 0 2px 4px rgba(0,0,0,0.08) !important; }
        .navbar-custom { display: flex !important; align-items: center !important; justify-content: space-between !important; height: 65px !important; width: 100% !important; }
        
        .nav-btn-link { display: flex !important; align-items: center !important; justify-content: center !important; width: 60px !important; height: 65px !important; color: white !important; text-decoration: none !important; cursor: pointer !important; background: transparent !important; border: none !important; }
        .nav-btn-link:hover { background: rgba(255,255,255,0.1) !important; }
        .nav-btn-link svg { fill: white !important; width: 24px !important; height: 24px !important; }
        
        .brand-zone { display: flex !important; align-items: center !important; text-decoration: none !important; color: white !important; }
        .brand-zone h1 { font-weight: 700 !important; font-size: 1.5rem !important; margin: 0 !important; letter-spacing: -0.5px !important; }
        .brand-zone small { margin-left: 15px !important; font-size: 75% !important; opacity: 0.85 !important; font-style: italic !important; white-space: nowrap !important; font-weight: 400 !important; }
        
        .modal-custom .modal-content { border-radius: var(--radius) !important; border: none !important; box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1) !important; }
        .modal-custom .modal-header { border-bottom: 1px solid var(--border) !important; padding: 20px 25px !important; }
        .modal-custom .modal-title { font-weight: 700 !important; color: #222 !important; font-size: 1.2rem !important; }
        .modal-custom .modal-body { padding: 25px !important; }
        
        .dropbox-menu-btn { display: flex !important; align-items: center !important; justify-content: space-between !important; width: 100% !important; padding: 15px 20px !important; background: transparent !important; border: none !important; color: #333 !important; font-weight: 600 !important; text-align: left !important; border-radius: 8px !important; transition: 0.2s !important; }
        .dropbox-menu-btn:hover { background: var(--silver) !important; color: var(--key) !important; }
        
        .dropbox-content { background: #fdfdfd !important; border-radius: 8px !important; margin-top: 5px !important; padding-left: 15px !important; border-left: 3px solid var(--key) !important; }
        .dropbox-content a { display: block !important; padding: 12px 20px !important; color: #555 !important; text-decoration: none !important; font-size: 0.95rem !important; font-weight: 500 !important; }
        .dropbox-content a:hover { color: var(--key) !important; }

        .modal-menu-list { padding: 0 !important; margin: 0 !important; list-style: none !important; }
        .modal-menu-list li a.nav-direct-link { display: block !important; padding: 15px 20px !important; color: #333 !important; text-decoration: none !important; font-weight: 600 !important; border-radius: 8px !important; transition: 0.2s !important; }
        .modal-menu-list li a.nav-direct-link:hover { background: var(--silver) !important; color: var(--key) !important; }
        
        .is_loop, #katalog, [class*="product-grid"], .feed-label { 
            display: flex !important; 
            flex-wrap: wrap !important; 
            margin-right: -10px !important; 
            margin-left: -10px !important; 
            width: 100% !important;
        }
        
        .is_loop article, #katalog article, .product { 
            flex: 0 0 auto !important; 
            width: 25% !important; 
            padding-right: 10px !important; 
            padding-left: 10px !important; 
            margin-bottom: 30px !important;
            display: block !important;
        }
        
        .is_loop article figure.cover, #katalog article figure.cover { margin-bottom: 12px !important; display: block !important; width: 100% !important; }
        .is_loop article figure.cover img, #katalog article figure.cover img { 
            width: 100% !important; 
            height: auto !important; 
            aspect-ratio: 1/1 !important;
            object-fit: cover !important;
            border-radius: var(--radius) !important; 
            box-shadow: var(--card_shadow) !important;
            border: 1px solid rgba(0,0,0,0.03) !important;
        }
        
        .is_loop article .title, #katalog article .title { 
            font-size: 0.95rem !important; 
            font-weight: 600 !important; 
            color: #333 !important; 
            line-height: 1.4 !important;
            text-decoration: none !important; 
            display: -webkit-box !important;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
            height: 2.8rem;
            margin-top: 8px !important;
        }
        
        .is_loop article .price b, #katalog article .price b { color: var(--key) !important; font-size: 1.05rem !important; font-weight: 700 !important; }
        .is_loop article .price small, #katalog article .price small { color: #aaa !important; font-size: 0.8rem !important; }

        @media only screen and (max-width: 768px) { 
            .is_loop article, #katalog article, .product { width: 50% !important; }
            .brand-zone small { display: none !important; }
        }
    </style>
</head>
<body>

<div id='header'>
    <div class='container-xl'>
        <div class='navbar-custom'>
            
            <button class='nav-btn-link' data-bs-toggle='modal' data-bs-target='#menuModalBootstrap' type='button'>
                <svg viewBox='0 0 512 512' xmlns='http://www.w3.org/2000/svg'>
                    <path d='M432 176H80c-8.8 0-16-7.2-16-16s7.2-16 16-16h352c8.8 0 16 7.2 16 16s-7.2 16-16 16zM432 272H80c-8.8 0-16-7.2-16-16s7.2-16 16-16h352c8.8 0 16 7.2 16 16s-7.2 16-16 16zM432 368H80c-8.8 0-16-7.2-16-16s7.2-16 16-16h352c8.8 0 16 7.2 16 16s-7.2 16-16 16z'></path>
                </svg>
            </button>

            <a class='brand-zone' href='<?= base_url(); ?>'>
                <h1>TokoMadu</h1>
                <small>Jual madu murni dan aneka herbal</small>
            </a>

            <button class='nav-btn-link' data-bs-toggle='modal' data-bs-target='#searchModalBootstrap' type='button'>
                <svg viewBox='0 0 512 512' xmlns='http://www.w3.org/2000/svg'>
                    <path d='M443.5 420.2L336.7 312.4c20.9-26.2 33.5-59.4 33.5-59.5 0-84.5-68.5-153-153.1-153S64 132.5 64 217s68.5 153 153.1 153c36.6 0 70.1-12.8 96.5-34.2l106.1 107.1c3.2 3.4 7.6 5.1 11.9 5.1 4.1 0 8.2-1.5 11.3-4.5 6.6-6.3 6.8-16.7.6-23.3zm-226.4-83.1c-32.1 0-62.3-12.5-85-35.2-22.7-22.7-35.2-52.9-35.2-84.9 0-32.1 12.5-62.3 35.2-84.9 22.7-22.7 52.9-35.2 85-35.2s62.3 12.5 85 35.2c22.7 22.7 35.2 52.9 35.2 84.9 0 32.1-12.5-62.3-35.2 84.9-22.7 22.7-52.9 35.2-85 35.2z'></path>
                </svg>
            </button>

            <button class='nav-btn-link' data-bs-toggle='modal' data-bs-target='#cartModalBootstrap' type='button'>
                <svg viewBox='0 0 512 512' xmlns='http://www.w3.org/2000/svg'>
                    <path d='M387.9 373.7h49.2l17.5-75.4h-66.7zM387.9 448h.5c18.7 0 33.4-12.5 38.3-29.5l6-25.9h-44.8V448zM265.4 392.5h103.7V448H265.4zM75 373.7h49v-75.4H57.5zM142.9 192h103.7v87.5H142.9zM265.4 192h103.7v87.5H265.4zM85.5 418.3c4.7 17 19.4 29.7 38.1 29.7h.5v-55.5H79.4l6.1 25.8zM142.9 392.5h103.7V448H142.9zM265.4 298.3h103.7v75.4H265.4zM142.9 298.3h103.7v75.4H142.9z'></path>
                    <path d='M464 192h-47.9V96c0-17.6-14.4-32-32-32H127.9c-17.6 0-32 14.4-32 32v96H48c-10.3 0-17.9 9.6-15.6 19.6l19.7 67.9H124V106c0-7.7 6.3-14 14-14h236c7.7 0 14 6.3 14 14v173.5h72l19.6-67.9c2.3-10-5.3-19.6-15.6-19.6z'></path>
                </svg>
            </button>

        </div>
    </div>
</div>

<div class='modal fade modal-custom' id='menuModalBootstrap' tabindex='-1' aria-hidden='true'>
    <div class='modal-dialog modal-dialog-centered'>
        <div class='modal-content'>
            <div class='modal-header'>
                <h5 class='modal-title'>Menu</h5>
                <button type='button' class='btn-close' data-bs-dismiss='modal' aria-label='Close'></button>
            </div>
            <div class='modal-body p-3'>
                <ul class='modal-menu-list'>
                    <li><a class="nav-direct-link" href='<?= base_url('tentang-kami'); ?>'>Tentang Kami</a></li>
                    
                    <li class="mt-2">
                        <button class="dropbox-menu-btn" type="button" data-bs-toggle="collapse" data-bs-target="#dropboxKategori" aria-expanded="false">
                            <span>Kategori Produk</span>
                            <span class="fs-6">▼</span>
                        </button>
                        
                        <div class="collapse dropbox-content" id="dropboxKategori">
                            <?php 
                            $db = \Config\Database::connect();
                            try { $kategori_nav = $db->query("SELECT * FROM Kategori ORDER BY id_kategori ASC")->getResultArray(); } catch (\Exception $e) { $kategori_nav = []; }
                            if(!empty($kategori_nav)): foreach($kategori_nav as $k):
                            ?>
                            <a href='<?= base_url('?q=' . urlencode($k['jenis_kategori'])); ?>'>Madu <?= esc($k['jenis_kategori']); ?></a>
                            <?php endforeach; else: ?>
                            <div class="p-3 text-muted text-center" style="font-size:0.85rem;">Belum ada kategori..</div>
                            <?php endif; ?>
                        </div>
                    </li>
                </ul>
            </div>
        </div>
    </div>
</div>

<div class='modal fade modal-custom' id='searchModalBootstrap' tabindex='-1' aria-hidden='true'>
    <div class='modal-dialog modal-dialog-centered modal-lg'>
        <div class='modal-content'>
            <div class='modal-header'>
                <h5 class='modal-title'>Pencarian</h5>
                <button type='button' class='btn-close' data-bs-dismiss='modal' aria-label='Close'></button>
            </div>
            <div class='modal-body'>
                <form action='<?= base_url(); ?>' method='get' class='row g-2'>
                    <div class='col-10'>
                        <input autocomplete='off' class='form-control py-2' name='q' placeholder='Cari disini..' required='' type='search' value='<?= $keyword ?? ''; ?>'/>
                    </div>
                    <div class='col-2'>
                        <button type='submit' class='btn w-100 text-white' style='background: var(--key);'>Cari</button>
                    </div>
                </form>
                <div class='row g-2 mt-4'>
                    <?php if (!empty($kategori_counts)) : foreach ($kategori_counts as $kc) : ?>
                    <div class='col-6 col-md-4'>
                        <a href='<?= base_url('?q=' . urlencode($kc['jenis_kategori'])); ?>' class='btn btn-light border w-100 text-start d-flex justify-content-between align-items-center' style='font-size: 0.85rem;'>
                            <span><?= esc($kc['jenis_kategori']); ?></span>
                            <span class='badge rounded-pill text-white' style='background:var(--key);'><?= $kc['jumlah']; ?></span>
                        </a>
                    </div>
                    <?php endforeach; endif; ?>
                </div>
            </div>
        </div>
    </div>
</div>

<div class='modal fade modal-custom' id='cartModalBootstrap' tabindex='-1' aria-hidden='true'>
    <div class='modal-dialog modal-dialog-centered'>
        <div class='modal-content'>
            <div class='modal-header'>
                <h5 class='modal-title'>Pesanan</h5>
                <button type='button' class='btn-close' data-bs-dismiss='modal' aria-label='Close'></button>
            </div>
            <div class='modal-body text-center py-5 text-muted'>
                <span class='fs-1'>🛒</span><br><br>Belum ada pesanan..
            </div>
        </div>
    </div>
</div>

<div class='container-xl mt-4'>