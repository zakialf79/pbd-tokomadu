<?php namespace App\Controllers\Admin; use App\Controllers\BaseController;
class Dashboard extends BaseController {
    public function index() { echo view('admin/layout/header', ['title'=>'Dashboard']); echo view('admin/dashboard/index'); echo view('admin/layout/footer'); }
}