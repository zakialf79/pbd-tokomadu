<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\PembayaranModel; 
class Pembayaran extends BaseController {
    public function index() { $m = new PembayaranModel(); echo view('admin/layout/header',['title'=>'Data Pembayaran']); echo view('admin/pembayaran/index',['data'=>$m->findAll()]); echo view('admin/layout/footer'); }
    public function create() { echo view('admin/layout/header',['title'=>'Tambah Pembayaran']); echo view('admin/pembayaran/create'); echo view('admin/layout/footer'); }
    public function store() { $m = new PembayaranModel(); $data = $this->request->getPost(); if('pembayaran'=='kontak') {$data['id_profil']=1;} $m->insert($data); return redirect()->to('/admin/pembayaran'); }
    public function edit($id) { $m = new PembayaranModel(); echo view('admin/layout/header',['title'=>'Edit Pembayaran']); echo view('admin/pembayaran/edit',['row'=>$m->find($id)]); echo view('admin/layout/footer'); }
    public function update($id) { $m = new PembayaranModel(); $m->update($id, $this->request->getPost()); return redirect()->to('/admin/pembayaran'); }
    public function delete($id) { $m = new PembayaranModel(); try { $m->delete($id); } catch (\Exception $e) { session()->setFlashdata('error', 'Gagal menghapus: Data ini sedang digunakan di tabel lain.'); } return redirect()->to('/admin/pembayaran'); }
}