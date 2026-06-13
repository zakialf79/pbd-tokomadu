<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\KeunggulanModel; 
class Keunggulan extends BaseController {
    public function index() { $m = new KeunggulanModel(); echo view('admin/layout/header',['title'=>'Data Keunggulan']); echo view('admin/keunggulan/index',['data'=>$m->findAll()]); echo view('admin/layout/footer'); }
    public function create() { echo view('admin/layout/header',['title'=>'Tambah Keunggulan']); echo view('admin/keunggulan/create'); echo view('admin/layout/footer'); }
    public function store() { $m = new KeunggulanModel(); $m->insert($this->request->getPost()); return redirect()->to('/admin/keunggulan'); }
    public function edit($id) { $m = new KeunggulanModel(); echo view('admin/layout/header',['title'=>'Edit Keunggulan']); echo view('admin/keunggulan/edit',['row'=>$m->find($id)]); echo view('admin/layout/footer'); }
    public function update($id) { $m = new KeunggulanModel(); $m->update($id, $this->request->getPost()); return redirect()->to('/admin/keunggulan'); }
    public function delete($id) { $m = new KeunggulanModel(); $m->delete($id); return redirect()->to('/admin/keunggulan'); }
}