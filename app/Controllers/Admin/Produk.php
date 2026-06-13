<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\ProdukModel; use App\Models\KategoriModel;
class Produk extends BaseController {
    public function index() {
        $produkModel = new ProdukModel();
        echo view('admin/layout/header', ['title'=>'Kelola Produk']); echo view('admin/produk/index', ['produks' => $produkModel->findAll()]); echo view('admin/layout/footer');
    }
    public function create() {
        $kategoriModel = new KategoriModel();
        echo view('admin/layout/header', ['title'=>'Tambah Produk']); echo view('admin/produk/create', ['kategoris' => $kategoriModel->findAll()]); echo view('admin/layout/footer');
    }
    public function store() {
        $produkModel = new ProdukModel();
        $produkModel->insert([
            'id_kategori' => $this->request->getPost('id_kategori'), 'nama_produk' => $this->request->getPost('nama_produk'),
            'gambar' => $this->request->getPost('gambar'),
            'harga' => $this->request->getPost('harga'), 'berat' => $this->request->getPost('berat'), 'deskripsi' => $this->request->getPost('deskripsi')
        ]);
        return redirect()->to('/admin/produk');
    }
    public function edit($id) {
        $produkModel = new ProdukModel(); $kategoriModel = new KategoriModel();
        echo view('admin/layout/header', ['title'=>'Edit Produk']); 
        echo view('admin/produk/edit', ['produk' => $produkModel->find($id), 'kategoris' => $kategoriModel->findAll()]); 
        echo view('admin/layout/footer');
    }
    public function update($id) {
        $produkModel = new ProdukModel();
        $produkModel->update($id, [
            'id_kategori' => $this->request->getPost('id_kategori'), 'nama_produk' => $this->request->getPost('nama_produk'),
            'gambar' => $this->request->getPost('gambar'),
            'harga' => $this->request->getPost('harga'), 'berat' => $this->request->getPost('berat'), 'deskripsi' => $this->request->getPost('deskripsi')
        ]);
        return redirect()->to('/admin/produk');
    }
    public function delete($id) {
        $produkModel = new ProdukModel();
        try { $produkModel->delete($id); } catch (\Exception $e) { session()->setFlashdata('error', 'Gagal menghapus: Produk ini sudah pernah dibeli (ada di tabel Detail Pesanan).'); }
        return redirect()->to('/admin/produk');
    }
}