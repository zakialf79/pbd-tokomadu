<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\PengirimanModel; 
class Pengiriman extends BaseController {
    public function index() { $m = new PengirimanModel(); echo view('admin/layout/header',['title'=>'Data Pengiriman']); echo view('admin/pengiriman/index',['data'=>$m->findAll()]); echo view('admin/layout/footer'); }
    public function create() { echo view('admin/layout/header',['title'=>'Tambah Pengiriman']); echo view('admin/pengiriman/create'); echo view('admin/layout/footer'); }
    public function store() { $m = new PengirimanModel(); $data = $this->request->getPost(); if('pengiriman'=='kontak') {$data['id_profil']=1;} $m->insert($data); return redirect()->to('/admin/pengiriman'); }
    public function edit($id) { $m = new PengirimanModel(); echo view('admin/layout/header',['title'=>'Edit Pengiriman']); echo view('admin/pengiriman/edit',['row'=>$m->find($id)]); echo view('admin/layout/footer'); }
    public function update($id) { $m = new PengirimanModel(); $m->update($id, $this->request->getPost()); return redirect()->to('/admin/pengiriman'); }
    public function delete($id) { $m = new PengirimanModel(); try { $m->delete($id); } catch (\Exception $e) { session()->setFlashdata('error', 'Gagal menghapus: Data ini sedang digunakan di tabel lain.'); } return redirect()->to('/admin/pengiriman'); }
}