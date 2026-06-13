<?php

namespace App\Controllers;
use App\Models\ProdukModel;

class Produk extends BaseController
{
    public function detail($id_produk)
    {
        $produkModel = new ProdukModel();
        
        $data = [
            'title'  => 'Detail Produk | TokoMadu',
            'produk' => $produkModel->find($id_produk) // Mengambil 1 baris data produk
        ];
        
        echo view('layout/header', $data);
        echo view('produk/detail', $data);
        echo view('layout/footer');
    }
}