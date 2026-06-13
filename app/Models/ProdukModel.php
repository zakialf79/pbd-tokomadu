<?php

namespace App\Models;
use CodeIgniter\Model;

class ProdukModel extends Model
{
    protected $table            = 'Produk';
    protected $primaryKey       = 'id_produk';
    protected $returnType       = 'array';
    protected $allowedFields    = ['id_kategori', 'nama_produk', 'gambar', 'harga', 'berat', 'deskripsi'];

    // Method join dengan tabel Kategori untuk memanggil produk spesifik
    public function getProdukWithKategori()
    {
        return $this->select('Produk.*, Kategori.jenis_kategori')
                    ->join('Kategori', 'Kategori.id_kategori = Produk.id_kategori')
                    ->findAll();
    }
}