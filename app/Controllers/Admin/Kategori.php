<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\KategoriModel; 
class Kategori extends BaseController {
    public function index() { $m = new KategoriModel(); echo view('admin/layout/header',['title'=>'Data Kategori']); echo view('admin/kategori/index',['data'=>$m->findAll()]); echo view('admin/layout/footer'); }
    public function create() { echo view('admin/layout/header',['title'=>'Tambah Kategori']); echo view('admin/kategori/create'); echo view('admin/layout/footer'); }
    public function store() { $m = new KategoriModel(); $data = $this->request->getPost(); if('kategori'=='kontak') {$data['id_profil']=1;} $m->insert($data); return redirect()->to('/admin/kategori'); }
    public function edit($id) { $m = new KategoriModel(); echo view('admin/layout/header',['title'=>'Edit Kategori']); echo view('admin/kategori/edit',['row'=>$m->find($id)]); echo view('admin/layout/footer'); }
    public function update($id) { $m = new KategoriModel(); $m->update($id, $this->request->getPost()); return redirect()->to('/admin/kategori'); }
    public function delete($id) { $m = new KategoriModel(); try { $m->delete($id); } catch (\Exception $e) { session()->setFlashdata('error', 'Gagal menghapus: Data ini sedang digunakan di tabel lain.'); } return redirect()->to('/admin/kategori'); }
}