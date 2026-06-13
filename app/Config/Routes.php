<?php

namespace Config;

// Create a new instance of our RouteCollection class.
$routes = Services::routes();

/*
 * --------------------------------------------------------------------
 * Router Setup
 * --------------------------------------------------------------------
 */
$routes->setDefaultNamespace('App\Controllers');
$routes->setDefaultController('Home');
$routes->setDefaultMethod('index');
$routes->setTranslateURIDashes(false);
$routes->set404Override();
// The Auto Routing (Legacy) is very dangerous. It is easy to create vulnerable apps
// where controller filters or CSRF protection are bypassed.
// If you don't want to define all routes, please use the Auto Routing (Improved).
// Set `$autoRoutesImproved` to true in `app/Config/Feature.php` and set the following to true.
// $routes->setAutoRoute(false);

/*
 * --------------------------------------------------------------------
 * Route Definitions
 * --------------------------------------------------------------------
 */

// We get a performance increase by specifying the default
// route since we don't have to scan directories.
$routes->get('/', 'Home::index');

/*
 * --------------------------------------------------------------------
 * Additional Routing
 * --------------------------------------------------------------------
 *
 * There will often be times that you need additional routing and you
 * need it to be able to override any defaults in this file. Environment
 * based routes is one such time. require() additional route files here
 * to make that happen.
 *
 * You will have access to the $routes object within that file without
 * needing to reload it.
 */
if (is_file(APPPATH . 'Config/' . ENVIRONMENT . '/Routes.php')) {
    require APPPATH . 'Config/' . ENVIRONMENT . '/Routes.php';
}

// Menampilkan halaman utama (Dashboard & Katalog)
$routes->get('/', 'Home::index');

// Rute untuk memproses data dari Frontend ke Database
$routes->post('checkout/proses', 'Checkout::proses');

// Menampilkan halaman deskripsi produk berdasarkan ID
$routes->get('/produk/detail/(:num)', 'Produk::detail/$1');

// Memproses tombol "Beli" dari halaman deskripsi ke halaman form checkout
$routes->post('/checkout', 'Checkout::index');

// Memproses data form checkout, menyimpan ke database, dan mengarahkan ke WhatsApp
$routes->post('/checkout/proses', 'Checkout::proses');

$routes->get('tentang-kami', 'Home::tentangKami');

// --- RUTE HALAMAN ADMIN ---
$routes->get('/admin/login', 'Admin\Auth::index');
$routes->post('/admin/login/proses', 'Admin\Auth::proses');
$routes->get('/admin/logout', 'Admin\Auth::logout');

// Group route yang dilindungi oleh filter 'auth'
// Group route yang dilindungi oleh filter 'auth'
$routes->group('admin', ['filter' => 'auth'], function($routes) {
    // Rute Statis
    $routes->get('dashboard', 'Admin\Dashboard::index');
    $routes->get('profil', 'Admin\Profil::index');
    $routes->post('profil/update', 'Admin\Profil::update');

    // Rute Kelola Pesanan di Admin
    $routes->get('pesanan', 'Admin\Pesanan::index');
    $routes->post('pesanan/status/(:num)', 'Admin\Pesanan::updateStatus/$1');
    $routes->get('pesanan/hapus/(:num)', 'Admin\Pesanan::hapus/$1');

    // Rute Kelola Pesanan di Admin
   $routes->get('pesanan', 'Admin\Pesanan::index');
   $routes->post('pesanan/status/(:num)', 'Admin\Pesanan::updateStatus/$1');
   $routes->get('pesanan/hapus/(:num)', 'Admin\Pesanan::hapus/$1');

   // Rute Kelola Pelanggan di Admin
   $routes->get('pelanggan', 'Admin\Pelanggan::index');
   $routes->get('pelanggan/edit/(:num)', 'Admin\Pelanggan::edit/$1');
   $routes->post('pelanggan/update/(:num)', 'Admin\Pelanggan::update/$1');
   $routes->get('pelanggan/delete/(:num)', 'Admin\Pelanggan::delete/$1');
    
    // --- JURUS LOOPING ROUTE CRUD ---
    // Mengatur rute Index, Create, Store, Edit, Update, dan Delete untuk semua entitas otomatis!
   $modules = ['kategori', 'produk', 'pengiriman', 'pembayaran', 'banner', 'kontak', 'keunggulan'];
    
    foreach ($modules as $mod) {
        $routes->get($mod, 'Admin\\' . ucfirst($mod) . '::index');
        $routes->get($mod . '/create', 'Admin\\' . ucfirst($mod) . '::create');
        $routes->post($mod . '/store', 'Admin\\' . ucfirst($mod) . '::store');
        $routes->get($mod . '/edit/(:num)', 'Admin\\' . ucfirst($mod) . '::edit/$1');
        $routes->post($mod . '/update/(:num)', 'Admin\\' . ucfirst($mod) . '::update/$1');
        $routes->get($mod . '/delete/(:num)', 'Admin\\' . ucfirst($mod) . '::delete/$1');
    }
});