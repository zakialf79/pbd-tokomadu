<?php namespace App\Controllers; use App\Models\ProdukModel; use App\Models\BannerModel;
class Home extends BaseController {
    public function index() {
        $produkModel = new ProdukModel(); $bannerModel = new BannerModel(); 
        $keyword = $this->request->getGet('q'); 
        $sort = $this->request->getGet('sort') ?? 'baru'; // Tangkap jenis sortir dari URL
        $db = \Config\Database::connect();
        
        try { $kategori_counts = $db->query("SELECT k.jenis_kategori, COUNT(p.id_produk) as jumlah FROM Kategori k LEFT JOIN Produk p ON k.id_kategori = p.id_kategori GROUP BY k.id_kategori")->getResultArray(); } catch (\Exception $e) { $kategori_counts = []; }

        // LOGIC BEST SELLER (Hanya tampil di halaman depan jika tidak ada pencarian)
        $best_seller = [];
        if (empty($keyword)) { 
            try { $best_seller = $db->query("SELECT p.*, COALESCE(SUM(dp.kuantitas), 0) as total_terjual FROM Produk p LEFT JOIN Detail_Pesanan dp ON p.id_produk = dp.id_produk GROUP BY p.id_produk ORDER BY total_terjual DESC LIMIT 4")->getResultArray(); } catch (\Exception $e) { $best_seller = []; }
        }
        
        // LOGIC KATALOG UTAMA + PENGURUTAN (SORTIR)
        $prodBuilder = clone $produkModel;
        if ($keyword) { $prodBuilder = $prodBuilder->like('nama_produk', $keyword); }
        
        if ($sort == 'harga_asc') { $prodBuilder = $prodBuilder->orderBy('harga', 'ASC'); }
        elseif ($sort == 'harga_desc') { $prodBuilder = $prodBuilder->orderBy('harga', 'DESC'); }
        elseif ($sort == 'lama') { $prodBuilder = $prodBuilder->orderBy('id_produk', 'ASC'); }
        else { $prodBuilder = $prodBuilder->orderBy('id_produk', 'DESC'); } // Default: Paling Baru
        
        $produks = $prodBuilder->findAll();
        
        $data = ['title' => 'TokoMadu', 'keyword' => $keyword, 'produks' => $produks, 'banners' => $bannerModel->findAll(), 'kategori_counts' => $kategori_counts, 'best_seller' => $best_seller, 'sort' => $sort];
        echo view('layout/header', $data); echo view('home/index', $data); echo view('layout/footer');
    }
    
    public function detail($id) {
        $produkModel = new ProdukModel(); $produk = $produkModel->find($id);
        if (!$produk) { return redirect()->to('/'); }
        $db = \Config\Database::connect(); 
        try { $kategori_counts = $db->query("SELECT k.jenis_kategori, COUNT(p.id_produk) as jumlah FROM Kategori k LEFT JOIN Produk p ON k.id_kategori = p.id_kategori GROUP BY k.id_kategori")->getResultArray(); } catch (\Exception $e) { $kategori_counts = []; }
        $data = ['title' => $produk['nama_produk'], 'produk' => $produk, 'kategori_counts' => $kategori_counts];
        echo view('layout/header', $data); echo view('home/detail', $data); echo view('layout/footer');
    }
}