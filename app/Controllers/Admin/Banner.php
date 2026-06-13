<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\BannerModel; 
class Banner extends BaseController {
    public function index() { $m = new BannerModel(); echo view('admin/layout/header',['title'=>'Data Banner']); echo view('admin/banner/index',['data'=>$m->findAll()]); echo view('admin/layout/footer'); }
    public function create() { echo view('admin/layout/header',['title'=>'Tambah Banner']); echo view('admin/banner/create'); echo view('admin/layout/footer'); }
    public function store() { $m = new BannerModel(); $data = $this->request->getPost(); if('banner'=='kontak') {$data['id_profil']=1;} $m->insert($data); return redirect()->to('/admin/banner'); }
    public function edit($id) { $m = new BannerModel(); echo view('admin/layout/header',['title'=>'Edit Banner']); echo view('admin/banner/edit',['row'=>$m->find($id)]); echo view('admin/layout/footer'); }
    public function update($id) { $m = new BannerModel(); $m->update($id, $this->request->getPost()); return redirect()->to('/admin/banner'); }
    public function delete($id) { $m = new BannerModel(); try { $m->delete($id); } catch (\Exception $e) { session()->setFlashdata('error', 'Gagal menghapus: Data ini sedang digunakan di tabel lain.'); } return redirect()->to('/admin/banner'); }
}