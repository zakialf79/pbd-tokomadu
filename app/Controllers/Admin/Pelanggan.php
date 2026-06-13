<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\PelangganModel; 
class Pelanggan extends BaseController {
    public function index() { $m = new PelangganModel(); echo view('admin/layout/header',['title'=>'Data Pelanggan']); echo view('admin/pelanggan/index',['data'=>$m->findAll()]); echo view('admin/layout/footer'); }
    public function edit($id) { $m = new PelangganModel(); echo view('admin/layout/header',['title'=>'Edit Pelanggan']); echo view('admin/pelanggan/edit',['row'=>$m->find($id)]); echo view('admin/layout/footer'); }
    public function update($id) { $m = new PelangganModel(); $m->update($id, $this->request->getPost()); return redirect()->to('/admin/pelanggan'); }
    public function delete($id) { $m = new PelangganModel(); try { $m->delete($id); } catch(\Exception $e) { session()->setFlashdata('error', 'Gagal hapus: Pelanggan ini punya riwayat pesanan.'); } return redirect()->to('/admin/pelanggan'); }
}