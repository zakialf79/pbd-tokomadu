<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\PesananModel; 
class Pesanan extends BaseController {
    public function index() { 
        $db = \Config\Database::connect();
        $builder = $db->table('Pesanan p')->select('p.*, pl.nama_pelanggan, pl.no_telepon, pr.nama_produk, k.metode_pengiriman, b.metode_pembayaran')->join('Pelanggan pl', 'p.id_pelanggan = pl.id_pelanggan')->join('Detail_Pesanan dp', 'p.id_pesanan = dp.id_pesanan', 'left')->join('Produk pr', 'dp.id_produk = pr.id_produk', 'left')->join('Pengiriman k', 'p.id_pengiriman = k.id_pengiriman', 'left')->join('Pembayaran b', 'p.id_pembayaran = b.id_pembayaran', 'left')->orderBy('p.tanggal_pesanan', 'DESC');
        echo view('admin/layout/header',['title'=>'Data Pesanan']); echo view('admin/pesanan/index',['pesanan'=>$builder->get()->getResultArray()]); echo view('admin/layout/footer'); 
    }
    public function updateStatus($id) { (new PesananModel())->update($id, ['status' => $this->request->getPost('status')]); return redirect()->to('/admin/pesanan'); }
    public function hapus($id) { $db = \Config\Database::connect(); $db->table('Detail_Pesanan')->where('id_pesanan', $id)->delete(); (new PesananModel())->delete($id); return redirect()->to('/admin/pesanan'); }
}