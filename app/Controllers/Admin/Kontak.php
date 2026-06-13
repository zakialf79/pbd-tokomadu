<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\KontakModel; 
class Kontak extends BaseController {
    public function index() { $m = new KontakModel(); echo view('admin/layout/header',['title'=>'Data Kontak']); echo view('admin/kontak/index',['data'=>$m->findAll()]); echo view('admin/layout/footer'); }
    public function create() { echo view('admin/layout/header',['title'=>'Tambah Kontak']); echo view('admin/kontak/create'); echo view('admin/layout/footer'); }
    public function store() { $m = new KontakModel(); $data = $this->request->getPost(); if('kontak'=='kontak') {$data['id_profil']=1;} $m->insert($data); return redirect()->to('/admin/kontak'); }
    public function edit($id) { $m = new KontakModel(); echo view('admin/layout/header',['title'=>'Edit Kontak']); echo view('admin/kontak/edit',['row'=>$m->find($id)]); echo view('admin/layout/footer'); }
    public function update($id) { $m = new KontakModel(); $m->update($id, $this->request->getPost()); return redirect()->to('/admin/kontak'); }
    public function delete($id) { $m = new KontakModel(); try { $m->delete($id); } catch (\Exception $e) { session()->setFlashdata('error', 'Gagal menghapus: Data ini sedang digunakan di tabel lain.'); } return redirect()->to('/admin/kontak'); }
}