<?php namespace App\Controllers\Admin; use App\Controllers\BaseController; use App\Models\AdminModel;
class Auth extends BaseController {
    public function index() { return view('admin/login'); }
    public function proses() {
        $session = session(); $model = new AdminModel();
        $user = $model->where('username', $this->request->getPost('username'))->first();
        if ($user && $user['password'] === $this->request->getPost('password')) {
            $session->set(['id_admin' => $user['id_admin'], 'username' => $user['username'], 'isLoggedIn' => TRUE]);
            return redirect()->to('/admin/dashboard');
        } else {
            $session->setFlashdata('msg', 'Username atau Password salah'); return redirect()->to('/admin/login');
        }
    }
    public function logout() { session()->destroy(); return redirect()->to('/admin/login'); }
}