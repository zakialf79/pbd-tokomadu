<?php namespace App\Controllers; use App\Models\PelangganModel; use App\Models\PesananModel; use App\Models\DetailPesananModel; use App\Models\ProdukModel; use App\Models\ProfilTokoModel;
class Checkout extends BaseController {
    public function proses() {
        $pelangganModel = new PelangganModel(); $pesananModel = new PesananModel(); $detailModel = new DetailPesananModel();
        
        $no_telepon = $this->request->getPost('no_telepon');
        $pelanggan = $pelangganModel->where('no_telepon', $no_telepon)->first();
        if(!$pelanggan) { $pelangganModel->insert(['nama_pelanggan' => $this->request->getPost('nama_pelanggan'), 'no_telepon' => $no_telepon, 'alamat_pelanggan' => $this->request->getPost('alamat')]); $id_pelanggan = $pelangganModel->getInsertID(); } 
        else { $pelangganModel->update($pelanggan['id_pelanggan'], ['nama_pelanggan' => $this->request->getPost('nama_pelanggan'), 'alamat_pelanggan' => $this->request->getPost('alamat')]); $id_pelanggan = $pelanggan['id_pelanggan']; }

        $pesananModel->insert(['id_pelanggan' => $id_pelanggan, 'id_pengiriman' => $this->request->getPost('id_pengiriman'), 'id_pembayaran' => $this->request->getPost('id_pembayaran'), 'catatan_pesanan' => $this->request->getPost('catatan'), 'total_pesanan' => $this->request->getPost('harga'), 'berat' => 1000, 'status' => 'Pending']);
        $id_pesanan = $pesananModel->getInsertID();
        $detailModel->insert(['id_pesanan' => $id_pesanan, 'id_produk' => $this->request->getPost('id_produk'), 'kuantitas' => 1, 'harga_satuan' => $this->request->getPost('harga')]);

        $profil = (new ProfilTokoModel())->first(); $no_wa = $profil['whatsapp'] ?? ''; if(substr($no_wa, 0, 1) == '0') { $no_wa = '62' . substr($no_wa, 1); }
        
        $harga_format = number_format($this->request->getPost('harga'),0,',','.');
        $catatan = $this->request->getPost('catatan') ?: '-';
        
        // FORMAT WA SUPER RAPI
        $text = "Halo admin, saya mau pesan :%0A%0A*".$this->request->getPost('nama_produk')."*%0A%0A    Qty & Harga : *1* x ".$harga_format." = *".$harga_format."*%0A    Keterangan : -%0A%0A= = = = = = = = = = = = = = =%0A%0ABerat Pesanan = *1 Kg*%0ATotal ( 1 Pesanan ) = *".$harga_format."*%0A%0A= = = = = = = = = = = = = = =%0A%0AInformasi Pemesan :%0A%0A*".$this->request->getPost('nama_pelanggan')."* ( ".$no_telepon." )%0A%0A*Alamat Pemesan* :%0A%0A".$this->request->getPost('alamat')."%0A%0A*Catatan Pesanan* : ".$catatan."%0A%0A*Metode Pengiriman* : ".$this->request->getPost('nama_kirim')."%0A".$this->request->getPost('ket_kirim')."%0A%0A*Metode Pembayaran* : ".$this->request->getPost('nama_bayar')."%0A".$this->request->getPost('ket_bayar')."%0A%0Avia. https://www.tokomadu.com";
        
        return $this->response->setJSON(['status' => 'success', 'wa_link' => 'https://wa.me/'.$no_wa.'?text='.$text]);
    }
}