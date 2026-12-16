-- ============================================================================
-- UJIAN SUB SUMATIF (UTS) BASIS DATA LANJUT - SEMESTER GASAL 2026/2027
-- Prodi: D4 Manajemen Informatika - Universitas Negeri Surabaya
-- Studi Kasus: E-Commerce Bakery & Patisserie "Dapur Manis" (db_dapurmanis)
-- Anggota Kelompok:
-- 1. Dilla Angelina Damiri (25091397095)
-- 2. Rafael Maulana        (25091397111)
-- 3. Andrasena Nugraha     (25091397129)
-- ============================================================================

SET FOREIGN_KEY_CHECKS = 0;
CREATE DATABASE IF NOT EXISTS db_dapurmanis;
USE db_dapurmanis;

-- ============================================================================
-- BAGIAN 1: DDL (MEMBUAT 8 TABEL SALING BERELASI) - SOAL 1
-- ============================================================================

-- 1. Tabel Kategori
CREATE TABLE kategori (
    id_kategori INT AUTO_INCREMENT PRIMARY KEY,
    kode_kategori VARCHAR(20) NOT NULL UNIQUE,
    nama_kategori VARCHAR(50) NOT NULL,
    deskripsi_kategori VARCHAR(255) NOT NULL DEFAULT '-'
) ENGINE=InnoDB;

-- 2. Tabel Produk (20 Menu Kue Utama Dapur Manis)
CREATE TABLE produk (
    id_produk INT AUTO_INCREMENT PRIMARY KEY,
    id_kategori INT NOT NULL,
    nama_produk VARCHAR(100) NOT NULL,
    deskripsi TEXT NOT NULL,
    gambar VARCHAR(150) NOT NULL DEFAULT 'images/default.jpg',
    status_aktif ENUM('Aktif', 'Nonaktif') NOT NULL DEFAULT 'Aktif',
    CONSTRAINT fk_produk_kategori FOREIGN KEY (id_kategori) 
        REFERENCES kategori(id_kategori) ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- 3. Tabel Varian Porsi (60 Baris SKU: Slice, Half, Whole)
CREATE TABLE varian_porsi (
    id_varian INT AUTO_INCREMENT PRIMARY KEY,
    id_produk INT NOT NULL,
    kode_porsi VARCHAR(20) NOT NULL DEFAULT 'slice',
    nama_porsi VARCHAR(100) NOT NULL,
    keterangan_porsi VARCHAR(150) NOT NULL DEFAULT '-',
    icon_porsi VARCHAR(10) NOT NULL DEFAULT '🍰',
    harga_modal DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    harga_jual DECIMAL(10,2) NOT NULL,
    stok INT NOT NULL DEFAULT 25,
    CONSTRAINT fk_varian_produk FOREIGN KEY (id_produk) 
        REFERENCES produk(id_produk) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB;

-- 4. Tabel Add-on Kue (Lilin, Topper, Kartu Ucapan, Box Hampers)
CREATE TABLE addon_kue (
    id_addon INT AUTO_INCREMENT PRIMARY KEY,
    kode_addon VARCHAR(30) NOT NULL UNIQUE,
    nama_addon VARCHAR(100) NOT NULL,
    icon_addon VARCHAR(10) NOT NULL DEFAULT '🕯️',
    harga_addon DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    is_gratis TINYINT(1) NOT NULL DEFAULT 0,
    stok_addon INT NOT NULL DEFAULT 100
) ENGINE=InnoDB;

-- 5. Tabel Voucher Promo
CREATE TABLE voucher_promo (
    id_voucher INT AUTO_INCREMENT PRIMARY KEY,
    kode_voucher VARCHAR(30) NOT NULL UNIQUE,
    judul_promo VARCHAR(100) NOT NULL,
    badge_teks VARCHAR(30) NOT NULL,
    badge_class VARCHAR(30) NOT NULL DEFAULT 'badge-diskon',
    icon_promo VARCHAR(10) NOT NULL DEFAULT '🎁',
    deskripsi_promo VARCHAR(255) NOT NULL,
    tipe_potongan ENUM('persen', 'potongan', 'ongkir') NOT NULL,
    nilai_potongan DECIMAL(10,2) NOT NULL,
    min_belanja DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    kuota INT NOT NULL DEFAULT 50,
    status_voucher ENUM('Aktif', 'Nonaktif') NOT NULL DEFAULT 'Aktif'
) ENGINE=InnoDB;

-- 6. Tabel Pelanggan
CREATE TABLE pelanggan (
    id_pelanggan INT AUTO_INCREMENT PRIMARY KEY,
    nama_pelanggan VARCHAR(100) NOT NULL,
    no_telepon VARCHAR(20) NOT NULL,
    alamat VARCHAR(255) NOT NULL DEFAULT '-',
    kota VARCHAR(50) NOT NULL DEFAULT 'Surabaya',
    tanggal_daftar DATE NOT NULL,
    poin_loyalitas INT NOT NULL DEFAULT 0
) ENGINE=InnoDB;

-- 7. Tabel Pesanan / Transaksi Utama (55 Baris Data)
CREATE TABLE pesanan (
    id_pesanan INT AUTO_INCREMENT PRIMARY KEY,
    no_order VARCHAR(30) NOT NULL UNIQUE,
    id_pelanggan INT DEFAULT NULL,
    id_voucher INT DEFAULT NULL,
    tanggal_pesanan DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    tanggal_kirim DATE NOT NULL,
    waktu_kirim VARCHAR(30) NOT NULL DEFAULT '10:00 - 12:00',
    opsi_pengiriman ENUM('delivery', 'pickup') NOT NULL DEFAULT 'delivery',
    alamat_tujuan VARCHAR(255) NOT NULL,
    latitude_tujuan DECIMAL(10,7) DEFAULT NULL,
    longitude_tujuan DECIMAL(10,7) DEFAULT NULL,
    jarak_km DECIMAL(6,2) DEFAULT NULL,
    catatan_pesanan VARCHAR(255) NOT NULL DEFAULT 'Tidak ada catatan',
    metode_bayar VARCHAR(50) NOT NULL DEFAULT 'QRIS',
    subtotal_produk DECIMAL(10,2) NOT NULL,
    diskon_voucher DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    ongkos_kirim DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    total_bayar DECIMAL(10,2) NOT NULL,
    status_pesanan ENUM('Menunggu Konfirmasi', 'Diproses Dapur', 'Siap Dikirim/Diambil', 'Selesai', 'Dibatalkan') NOT NULL DEFAULT 'Menunggu Konfirmasi',
    CONSTRAINT fk_pesanan_pelanggan FOREIGN KEY (id_pelanggan) 
        REFERENCES pelanggan(id_pelanggan) ON UPDATE CASCADE ON DELETE SET NULL,
    CONSTRAINT fk_pesanan_voucher FOREIGN KEY (id_voucher) 
        REFERENCES voucher_promo(id_voucher) ON UPDATE CASCADE ON DELETE SET NULL
) ENGINE=InnoDB;

-- 9. Tabel Pengaturan Lokasi Toko & Tarif Ongkir Berbasis Jarak
CREATE TABLE pengaturan_toko (
    id_toko INT PRIMARY KEY DEFAULT 1,
    nama_toko VARCHAR(100) NOT NULL DEFAULT 'Dapur Manis Bakery & Patisserie',
    alamat_toko VARCHAR(255) NOT NULL DEFAULT 'Jl. Cempaka Manis No. 45, Surabaya',
    latitude DECIMAL(10,7) NOT NULL DEFAULT -7.3114000,
    longitude DECIMAL(10,7) NOT NULL DEFAULT 112.7289000,
    ongkir_dasar DECIMAL(10,2) NOT NULL DEFAULT 5000.00,
    jarak_dasar_km DECIMAL(5,2) NOT NULL DEFAULT 2.00,
    tarif_per_km DECIMAL(10,2) NOT NULL DEFAULT 2500.00
) ENGINE=InnoDB;

INSERT INTO pengaturan_toko (id_toko, nama_toko, alamat_toko, latitude, longitude, ongkir_dasar, jarak_dasar_km, tarif_per_km) VALUES
(1, 'Dapur Manis Bakery & Patisserie', 'Jl. Cempaka Manis No. 45, Surabaya', -7.3114000, 112.7289000, 5000.00, 2.00, 2500.00);

-- 8. Tabel Detail Pesanan (75 Baris Data Item Keranjang)
CREATE TABLE detail_pesanan (
    id_detail INT AUTO_INCREMENT PRIMARY KEY,
    id_pesanan INT NOT NULL,
    id_varian INT NOT NULL,
    id_addon INT DEFAULT NULL,
    tulisan_kue VARCHAR(150) DEFAULT NULL,
    qty INT NOT NULL DEFAULT 1,
    harga_satuan DECIMAL(10,2) NOT NULL,
    subtotal_item DECIMAL(10,2) NOT NULL,
    CONSTRAINT fk_detail_pesanan FOREIGN KEY (id_pesanan) 
        REFERENCES pesanan(id_pesanan) ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_detail_varian FOREIGN KEY (id_varian) 
        REFERENCES varian_porsi(id_varian) ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_detail_addon FOREIGN KEY (id_addon) 
        REFERENCES addon_kue(id_addon) ON UPDATE CASCADE ON DELETE SET NULL
) ENGINE=InnoDB;

SET FOREIGN_KEY_CHECKS = 1;

-- ============================================================================
-- BAGIAN 2: INSERT DATA (DML)
-- ============================================================================

-- 2.1 Insert Data Kategori (5 Kategori, 1 Kategori 'hampers' belum ada transaksi untuk uji LEFT JOIN)
INSERT INTO kategori (id_kategori, kode_kategori, nama_kategori, deskripsi_kategori) VALUES
(1, 'cake', 'Cake & Tart', 'Aneka kue tart ulang tahun, shortcake, cheesecake, dan bolu premium'),
(2, 'pastry', 'Artisan Pastry', 'Croissant, danish, eclair, pie, dan puff pastry renyah khas Prancis'),
(3, 'donat', 'Donat Empuk', 'Donat kentang dan artisan ring donut dengan topping glaze lumer'),
(4, 'cookies', 'Cookies & Macaron', 'Soft cookies panggang dan macaron almond manis'),
(5, 'hampers', 'Hampers Spesial', 'Paket parsel hari raya dan gift box eksklusif musiman');

-- 2.2 Insert Data Produk (20 Produk dari script.js)
INSERT INTO produk (id_produk, id_kategori, nama_produk, deskripsi, gambar, status_aktif) VALUES
(1, 1, 'Strawberry Shortcake', 'Kue bolu lembut dengan lapisan whipped cream manis dan irisan buah stroberi segar.', 'images/shortcake.jpg', 'Aktif'),
(2, 1, 'Fudgy Chocolate Brownie', 'Brownies panggang tekstur fudgy pekat cokelat Belgia dengan taburan almond renyah.', 'images/brownie.jpg', 'Aktif'),
(3, 1, 'Sweet Berry Cupcake', 'Cupcake vanila lembut bertabur buttercream stroberi manis dan hiasan sprinkle lucu.', 'images/cupcake_berry.jpg', 'Aktif'),
(4, 1, 'New York Cheesecake', 'Kue keju panggang autentik khas New York dengan crust biskuit gurih dan tekstur lumer.', 'images/cheesecake_ny.jpg', 'Aktif'),
(5, 3, 'Pastel Glazed Donuts', 'Donat empuk bertekstur fluffy dengan lelehan gula glaze aneka warna pastel yang menggemaskan.', 'images/donat_pastel.jpg', 'Aktif'),
(6, 1, 'Matcha Roll Cake', 'Bolu gulung aroma matcha Jepang asli dengan isian fresh cream dingin yang lembut.', 'images/matcha_roll.jpg', 'Aktif'),
(7, 2, 'Golden Butter Croissant', 'Croissant berlapis renyah di luar, empuk beraroma butter Prancis premium di dalam.', 'images/croissant.jpg', 'Aktif'),
(8, 1, 'Velvet Bloom Tart', 'Tart red velvet cantik dengan filling cream cheese frosting creamy dan wangi cokelat khas.', 'images/red_velvet.jpg', 'Aktif'),
(9, 2, 'Parisian Chocolate Eclair', 'Choux pastry panjang dengan isian custard vanila lezat dan topping cokelat ganache mengkilap.', 'images/eclair.jpg', 'Aktif'),
(10, 3, 'Cinnamon Sugar Ring Donut', 'Donat kentang tradisional empuk berbalut gula pasir halus dan bubuk kayu manis wangi.', 'images/donat_cinnamon.jpg', 'Aktif'),
(11, 2, 'Blueberry Crumble Muffin', 'Muffin lembut berisi selai dan buah blueberry segar dengan topping crumble renyah gurih.', 'images/muffin.jpg', 'Aktif'),
(12, 1, 'Classic Italian Tiramisu', 'Perpaduan ladyfinger berlumur espresso kopi harum, mascarpone lembut, dan bubuk kakao.', 'images/tiramisu.jpg', 'Aktif'),
(13, 1, 'Choco Lava Molten Cake', 'Kue cokelat hangat dengan lelehan cokelat meleleh melimpah ketika dipotong.', 'images/choco_lava.jpg', 'Aktif'),
(14, 2, 'Peach Fruit Danish Pastry', 'Pastry renyah khas Denmark dengan cream custard manis dan irisan buah peach segar.', 'images/peach_danish.jpg', 'Aktif'),
(15, 4, 'Choco Chip Soft Cookies', 'Kukis panggang bertekstur chewy renyah dengan lelehan cokelat chips melimpah di setiap gigitan.', 'images/cookies.jpg', 'Aktif'),
(16, 4, 'Rainbow Pastel Macarons', 'Satu set biskuit meringue almond khas Prancis dengan aneka rasa dan warna pastel imut.', 'images/macaron.jpg', 'Aktif'),
(17, 1, 'Lotus Biscoff Cheesecake', 'Cheesecake creamy dingin dengan selai karamel Lotus Biscoff dan remahan biskuit renyah.', 'images/biscoff_cheesecake.jpg', 'Aktif'),
(18, 2, 'Warm Apple Cinnamon Pie', 'Pie panggang kulit renyah berisi potongan apel manis berbumbu kayu manis hangat aromatik.', 'images/apple_pie.jpg', 'Aktif'),
(19, 1, 'Matcha Chiffon Layer Cake', 'Kue sifon hijau lembut bertingkat dengan krim matcha dan taburan bubuk teh hijau premium.', 'images/matcha_layer.jpg', 'Aktif'),
(20, 3, 'Boston Cream Donut', 'Donat bulat tanpa lubang berisikan vla custard vanila dingin dengan balutan cokelat pekat.', 'images/donat_boston.jpg', 'Aktif');

-- 2.3 Insert Data Varian Porsi (60 Baris Data dari script.js)
INSERT INTO varian_porsi (id_varian, id_produk, kode_porsi, nama_porsi, keterangan_porsi, icon_porsi, harga_modal, harga_jual, stok) VALUES
(1, 1, 'slice', 'Per Slice / Potong', 'Camilan santai (1 porsi)', '🍰', 18000, 28000, 35),
(2, 1, 'half', '1/2 Porsi / Half Tart (12 cm)', 'Cocok untuk 2-3 orang', '🎂', 45000, 68000, 20),
(3, 1, 'whole', '1 Porsi Utuh / 1 Kotak Tart (20 cm)', 'Tart utuh spesial perayaan', '🎂', 85000, 130000, 15),
(4, 2, 'slice', 'Per Slice / Potong', 'Potongan tebal brownies fudgy', '🍫', 12000, 20000, 40),
(5, 2, 'half', '1/2 Loyang (Box 6 pcs)', 'Porsi sedang keluarga', '📦', 30000, 48000, 25),
(6, 2, 'whole', '1 Porsi Utuh / 1 Kotak Tart (12 pcs)', 'Loyang penuh lengkap kotak tart', '🎂', 58000, 90000, 15),
(7, 3, 'slice', '1 Pcs Satuan', 'Cupcake personal manis', '🧁', 15000, 25000, 40),
(8, 3, 'half', '1/2 Porsi (Box 6 pcs)', 'Paket box isi 6 cupcake', '📦', 42000, 65000, 20),
(9, 3, 'whole', '1 Porsi Utuh / 1 Kotak Tart (12 pcs)', 'Kotak hampers tart isi 12 pcs', '🎂', 78000, 120000, 12),
(10, 4, 'slice', 'Per Slice / Potong', '1 potong cheesecake lembut', '🍰', 21000, 32000, 30),
(11, 4, 'half', '1/2 Porsi / Half Tart (12 cm)', 'Cocok untuk 2-3 orang', '🎂', 50000, 78000, 18),
(12, 4, 'whole', '1 Porsi Utuh / 1 Kotak Tart (20 cm)', 'Cheesecake bulat utuh 1 kotak', '🎂', 95000, 145000, 10),
(13, 5, 'slice', '1 Pcs Satuan', 'Donat glaze pastel personal', '🍩', 9000, 15000, 50),
(14, 5, 'half', '1/2 Porsi / 1/2 Lusin (Box 6 pcs)', 'Pilihan 6 rasa donat pastel', '📦', 26000, 42000, 30),
(15, 5, 'whole', '1 Porsi Utuh / 1 Lusin (1 Kotak Box Tart)', '12 pcs lengkap box tart perayaan', '🎁', 48000, 78000, 20),
(16, 6, 'slice', 'Per Slice / Potong', '1 slice bolu gulung matcha', '🍰', 14000, 22000, 35),
(17, 6, 'half', '1/2 Roll (Bolu 1/2 Porsi)', 'Cocok untuk santap berdua', '🎂', 34000, 52000, 22),
(18, 6, 'whole', '1 Roll Utuh / 1 Kotak Tart Panjang', 'Roll cake utuh 1 kotak tart', '🎂', 64000, 98000, 14),
(19, 7, 'slice', '1 Pcs Satuan', 'Croissant renyah personal', '🥐', 18000, 28000, 45),
(20, 7, 'half', '1/2 Porsi (Pack Isi 3 Pcs)', 'Pas untuk sarapan keluarga', '📦', 48000, 75000, 25),
(21, 7, 'whole', '1 Porsi Utuh / 1 Kotak Hampers (6 Pcs)', 'Box hampers tart croissant', '🎁', 90000, 140000, 15),
(22, 8, 'slice', 'Per Slice / Potong', '1 iris tart red velvet mewah', '🍰', 22000, 35000, 30),
(23, 8, 'half', '1/2 Porsi / Half Tart (12 cm)', 'Cocok untuk 2-3 orang', '🎂', 55000, 85000, 18),
(24, 8, 'whole', '1 Porsi Utuh / 1 Kotak Tart (20 cm)', 'Tart utuh spesial perayaan megah', '🎂', 105000, 160000, 10),
(25, 9, 'slice', '1 Pcs Satuan', 'Eclair cokelat ganache personal', '🥖', 20000, 32000, 35),
(26, 9, 'half', '1/2 Porsi (Pack Isi 3 Pcs)', 'Paket bertiga santai', '📦', 56000, 88000, 20),
(27, 9, 'whole', '1 Porsi Utuh / 1 Kotak Hampers (6 Pcs)', 'Kotak hampers tart eclair', '🎁', 108000, 165000, 12),
(28, 10, 'slice', '1 Pcs Satuan', 'Donat kayu manis personal', '🍩', 8000, 14000, 55),
(29, 10, 'half', '1/2 Porsi / 1/2 Lusin (Box 6 pcs)', 'Paket box isi 6 donat', '📦', 24000, 39000, 30),
(30, 10, 'whole', '1 Porsi Utuh / 1 Lusin (1 Kotak Box Tart)', '12 pcs dalam box tart pesta', '🎁', 45000, 72000, 20),
(31, 11, 'slice', '1 Pcs Satuan', 'Muffin crumble blueberry hangat', '🧁', 16000, 26000, 40),
(32, 11, 'half', '1/2 Porsi (Pack Isi 3 Pcs)', 'Paket bertiga lezat', '📦', 46000, 72000, 22),
(33, 11, 'whole', '1 Porsi Utuh / 1 Kotak Hampers (6 Pcs)', 'Kotak hampers tart muffin', '🎁', 88000, 138000, 14),
(34, 12, 'slice', 'Per Slice / Cup', '1 cup/slice tiramisu autentik', '🍰', 19000, 30000, 35),
(35, 12, 'half', '1/2 Porsi / Box Sedang', 'Porsi share berdua/bertiga', '🎂', 38000, 60000, 20),
(36, 12, 'whole', '1 Porsi Utuh / 1 Kotak Tart (20 cm)', 'Tiramisu utuh 1 kotak tart ultah', '🎂', 75000, 115000, 12),
(37, 13, 'slice', '1 Pcs Satuan', 'Kue molten lava hangat', '🍫', 15000, 25000, 40),
(38, 13, 'half', '1/2 Porsi (Box Isi 3 Pcs)', 'Paket bertiga sensasi leleh', '📦', 43000, 68000, 22),
(39, 13, 'whole', '1 Porsi Utuh / 1 Kotak Tart Party (6 Pcs)', 'Box hampers tart lava cake', '🎂', 82000, 128000, 15),
(40, 14, 'slice', '1 Pcs Satuan', 'Danish peach renyah segar', '🥐', 19000, 30000, 35),
(41, 14, 'half', '1/2 Porsi (Pack Isi 3 Pcs)', 'Paket bertiga nikmat', '📦', 52000, 82000, 20),
(42, 14, 'whole', '1 Porsi Utuh / 1 Kotak Hampers (6 Pcs)', 'Kotak hampers pastry elegan', '🎁', 98000, 155000, 12),
(43, 15, 'slice', 'Pack Mini (3 Pcs)', 'Camilan kukis renyah', '🍪', 13000, 22000, 45),
(44, 15, 'half', '1/2 Porsi (Toples Sedang 8 Pcs)', 'Toples cemilan meja', '📦', 35000, 55000, 25),
(45, 15, 'whole', '1 Porsi Utuh / 1 Kotak Gift Box (16 Pcs)', 'Gift box tart hampers cookies', '🎁', 68000, 105000, 15),
(46, 16, 'slice', 'Box Mini (4 Pcs)', 'Macaron aneka rasa cantik', '🍬', 22000, 35000, 30),
(47, 16, 'half', '1/2 Porsi (Box Sedang 8 Pcs)', 'Pilihan 8 warna pastel', '📦', 42000, 65000, 20),
(48, 16, 'whole', '1 Porsi Utuh / 1 Kotak Tart Gift (16 Pcs)', 'Kotak gift box mewah hampers', '🎁', 80000, 125000, 10),
(49, 17, 'slice', 'Per Slice / Potong', '1 iris lotus cheesecake', '🍰', 20000, 32000, 35),
(50, 17, 'half', '1/2 Porsi / Half Tart (12 cm)', 'Cocok untuk 2-3 orang', '🎂', 48000, 75000, 18),
(51, 17, 'whole', '1 Porsi Utuh / 1 Kotak Tart (20 cm)', 'Cheesecake utuh 1 kotak tart', '🎂', 90000, 140000, 12),
(52, 18, 'slice', 'Per Slice / Potong', '1 slice pie apel wangi', '🥧', 15000, 25000, 35),
(53, 18, 'half', '1/2 Pie (15 cm)', 'Setengah loyang pie apel', '🥧', 36000, 58000, 20),
(54, 18, 'whole', '1 Porsi Utuh / 1 Kotak Tart Pie (22 cm)', '1 loyang pie utuh kotak tart', '🥧', 70000, 110000, 12),
(55, 19, 'slice', 'Per Slice / Potong', '1 slice bolu sifon matcha lembut', '🍰', 18000, 28000, 35),
(56, 19, 'half', '1/2 Porsi / Half Tart (12 cm)', 'Cocok untuk 2-3 orang', '🎂', 45000, 70000, 20),
(57, 19, 'whole', '1 Porsi Utuh / 1 Kotak Tart (20 cm)', 'Kue bolu lapis utuh 1 kotak tart', '🎂', 86000, 135000, 12),
(58, 20, 'slice', '1 Pcs Satuan', 'Donat isi vla custard personal', '🍩', 11000, 18000, 50),
(59, 20, 'half', '1/2 Porsi / 1/2 Lusin (Box 6 pcs)', 'Paket box isi 6 donat', '📦', 30000, 49000, 28),
(60, 20, 'whole', '1 Porsi Utuh / 1 Lusin (1 Kotak Box Tart)', '12 pcs dalam box tart pesta', '🎁', 58000, 92000, 18);

-- 2.4 Insert Data Add-on Kue (8 Baris dari daftarAddonCake di script.js)
INSERT INTO addon_kue (id_addon, kode_addon, nama_addon, icon_addon, harga_addon, is_gratis, stok_addon) VALUES
(1, 'lilin-std', 'Lilin Standard (2 Batang)', '🕯️', 0.00, 1, 200),
(2, 'lilin-spiral', 'Lilin Spiral Metalik Mewah', '🕯️', 5000.00, 0, 120),
(3, 'lilin-angka', 'Lilin Angka Gold / Rose Gold', '🕯️', 8000.00, 0, 150),
(4, 'lilin-sparkler', 'Lilin Magic Sparkler (Kembang Api Tart)', '✨', 12000.00, 0, 80),
(5, 'topper-hbd', 'Topper Akrilik "Happy Birthday"', '🎂', 10000.00, 0, 90),
(6, 'kartu-ucapan', 'Kartu Ucapan Custom (Greeting Card)', '💌', 5000.00, 0, 250),
(7, 'set-pisau-piring', 'Pisau Tart Segitiga & Piring Set (5 pcs)', '🍴', 7000.00, 0, 110),
(8, 'box-pita-mewah', 'Pita Satin & Box Hampers Eksklusif', '🎀', 15000.00, 0, 75);

-- 2.5 Insert Data Voucher Promo (5 dari script.js + 1 Voucher belum pernah dipakai)
INSERT INTO voucher_promo (id_voucher, kode_voucher, judul_promo, badge_teks, badge_class, icon_promo, deskripsi_promo, tipe_potongan, nilai_potongan, min_belanja, kuota, status_voucher) VALUES
(1, 'MANISBARU', 'Voucher Pelanggan Baru', 'Diskon 15%', 'badge-diskon', '🎁', 'Potongan langsung 15% untuk pembelian pertama tanpa minimum belanja.', 'persen', 15.00, 0.00, 100, 'Aktif'),
(2, 'PAGIMANIS', 'Morning Pastry Treat', 'Buy 2 Get 1', 'badge-free', '🥐', 'Potongan Rp 15.000 khusus pembelian minimal 2 varian menu Pastry / Croissant.', 'potongan', 15000.00, 50000.00, 80, 'Aktif'),
(3, 'ULTAHMANIS', 'Sweet Birthday Cake', 'Diskon 25%', 'badge-diskon', '🎂', 'Diskon 25% untuk pemesanan kue tart & birthday cake H-3 sebelum acara.', 'persen', 25.00, 100000.00, 60, 'Aktif'),
(4, 'DONUT75', 'Weekend Donut Party', 'Paket Hemat', 'badge-hemat', '🍩', 'Hemat Rp 15.000 khusus untuk pembelian varian menu Donat empuk.', 'potongan', 15000.00, 40000.00, 90, 'Aktif'),
(5, 'FREEONGKIR', 'Free Delivery Friday', 'Gratis Ongkir', 'badge-ongkir', '🚚', 'Gratis ongkos kirim seluruh area kota setiap Jumat minimal belanja Rp 80.000.', 'ongkir', 10000.00, 80000.00, 150, 'Aktif'),
(6, 'HAMPERSRAYA', 'Spesial Parsel Lebaran', 'Diskon 20%', 'badge-diskon', '🕌', 'Diskon 20% khusus pembelian paket Hampers Spesial minimal Rp 200.000.', 'persen', 20.00, 200000.00, 40, 'Nonaktif');

-- 2.6 Insert Data Pelanggan (30 Pelanggan; ID 26-30 belum pernah bertransaksi untuk uji LEFT JOIN)
INSERT INTO pelanggan (id_pelanggan, nama_pelanggan, no_telepon, alamat, kota, tanggal_daftar, poin_loyalitas) VALUES
(1, 'Alya Putri Maharani', '081234567801', 'Jl. Ketintang Baru III No. 14', 'Surabaya', '2026-01-05', 120),
(2, 'Bagas Pratama Wijaya', '081234567802', 'Jl. Raya Darmo Permai II No. 8', 'Surabaya', '2026-01-10', 85),
(3, 'Citra Kirana Dewi', '081234567803', 'Jl. Gubeng Kertajaya V No. 21', 'Surabaya', '2026-01-12', 210),
(4, 'Dimas Anggara Putra', '081234567804', 'Jl. Rungkut Asri Tengah No. 19', 'Surabaya', '2026-01-18', 60),
(5, 'Eka Septiani Rahayu', '081234567805', 'Jl. Manyar Kertoarjo IV No. 33', 'Surabaya', '2026-01-22', 150),
(6, 'Fajar Nugroho Santoso', '081234567806', 'Jl. Wiyung Indah Blok B-12', 'Surabaya', '2026-02-01', 45),
(7, 'Gita Savitri Permata', '081234567807', 'Jl. Mulyosari Timur No. 45', 'Surabaya', '2026-02-04', 190),
(8, 'Hendra Kusuma Wardhana', '081234567808', 'Jl. Gayungsari Barat III No. 7', 'Surabaya', '2026-02-09', 110),
(9, 'Indah Permatasari', '081234567809', 'Jl. Pondok Chandra Indah No. 52', 'Sidoarjo', '2026-02-14', 95),
(10, 'Joko Susilo Wibowo', '081234567810', 'Jl. Taman Pinang Indah Blok F-8', 'Sidoarjo', '2026-02-19', 70),
(11, 'Kartika Sari Devi', '081234567811', 'Jl. Ngagel Jaya Selatan No. 64', 'Surabaya', '2026-02-25', 160),
(12, 'Lukman Hakim Arifin', '081234567812', 'Jl. Jemursari Regency Blok A-3', 'Surabaya', '2026-03-02', 50),
(13, 'Maya Estianty Putri', '081234567813', 'Jl. Kertajaya Indah Timur No. 11', 'Surabaya', '2026-03-06', 230),
(14, 'Nanda Arsyinta Bella', '081234567814', 'Jl. Wonokromo Tangkis No. 28', 'Surabaya', '2026-03-10', 80),
(15, 'Oki Setiawan Pratama', '081234567815', 'Jl. Waru Permai No. 15', 'Sidoarjo', '2026-03-15', 40),
(16, 'Putri Ayu Lestari', '081234567816', 'Jl.Kebonsari Elveka III No. 9', 'Surabaya', '2026-03-20', 140),
(17, 'Qori Sandioriva', '081234567817', 'Jl. Citraland Emerald Blok D-5', 'Surabaya', '2026-03-24', 175),
(18, 'Rizky Febian Kurniawan', '081234567818', 'Jl. Perak Timur No. 88', 'Surabaya', '2026-03-28', 65),
(19, 'Siti Nurhaliza Zahra', '081234567819', 'Jl. Dr. Wahidin Sudirohusodo No. 31', 'Gresik', '2026-04-02', 90),
(20, 'Taufik Hidayatullah', '081234567820', 'Jl. Kartini Raya No. 17', 'Gresik', '2026-04-06', 55),
(21, 'Ulfa Dwiyanti Rahma', '081234567821', 'Jl. Lidah Wetan V No. 12', 'Surabaya', '2026-04-11', 105),
(22, 'Vino Bastian Saputra', '081234567822', 'Jl. Margorejo Indah No. 40', 'Surabaya', '2026-04-15', 130),
(23, 'Wulan Guritno Sari', '081234567823', 'Jl. Pakuwon City Laguna Blok K-2', 'Surabaya', '2026-04-20', 250),
(24, 'Yoga Aditya Nugraha', '081234567824', 'Jl. Kenjeran Baru No. 73', 'Surabaya', '2026-04-25', 45),
(25, 'Zahra Amalia Putri', '081234567825', 'Jl. Pagesangan Asri II No. 16', 'Surabaya', '2026-05-01', 115),
(26, 'Bima Arya Ramadhan', '081234567826', 'Jl. Menur Pumpungan No. 50', 'Surabaya', '2026-05-10', 0),
(27, 'Cantika Abigail', '081234567827', 'Jl. Keputih Tegal No. 22', 'Surabaya', '2026-05-12', 0),
(28, 'Dewa Budjana', '081234567828', 'Jl. Gebang Putih No. 14', 'Surabaya', '2026-05-15', 0),
(29, 'Farah Quinn Larasati', '081234567829', 'Jl. Semolowaru Elok Blok C-9', 'Surabaya', '2026-05-18', 0),
(30, 'Gilang Dirga Saputra', '081234567830', 'Jl. Medokan Ayu Utara No. 3', 'Surabaya', '2026-05-20', 0);

-- 2.7 Insert Data Pesanan / Transaksi Utama (55 Baris Data: Memenuhi Syarat >= 50 Baris Tabel Utama)
-- Catatan: Pesanan ID 51 s.d. 55 memiliki id_pelanggan = NULL (Pembeli Walk-in / Non-Member)
INSERT INTO pesanan (id_pesanan, no_order, id_pelanggan, id_voucher, tanggal_pesanan, tanggal_kirim, waktu_kirim, opsi_pengiriman, alamat_tujuan, catatan_pesanan, metode_bayar, subtotal_produk, diskon_voucher, ongkos_kirim, total_bayar, status_pesanan) VALUES
(1, 'DM-20260601-1001', 1, 1, '2026-06-01 09:15:00', '2026-06-02', '10:00 - 12:00', 'delivery', 'Jl. Ketintang Baru III No. 14', 'Tolong kirim tepat waktu', 'QRIS', 140000, 21000, 10000, 129000, 'Selesai'),
(2, 'DM-20260602-1002', 2, NULL, '2026-06-02 10:30:00', '2026-06-03', '13:00 - 15:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Jl. Cempaka Manis No. 45)', 'Tidak ada catatan', 'Transfer Bank BCA', 75000, 0, 0, 75000, 'Selesai'),
(3, 'DM-20260603-1003', 3, 3, '2026-06-03 14:20:00', '2026-06-06', '15:00 - 17:00', 'delivery', 'Jl. Gubeng Kertajaya V No. 21', 'Acara ulang tahun jam 4 sore', 'Transfer Bank Mandiri', 168000, 42000, 10000, 136000, 'Selesai'),
(4, 'DM-20260604-1004', 4, 4, '2026-06-04 11:05:00', '2026-06-05', '10:00 - 12:00', 'delivery', 'Jl. Rungkut Asri Tengah No. 19', 'Tidak ada catatan', 'COD (Bayar di Tempat)', 78000, 15000, 10000, 73000, 'Selesai'),
(5, 'DM-20260605-1005', 5, 5, '2026-06-05 16:40:00', '2026-06-06', '10:00 - 12:00', 'delivery', 'Jl. Manyar Kertoarjo IV No. 33', 'Titip di satpam jika rumah kosong', 'QRIS', 98000, 10000, 0, 98000, 'Selesai'),
(6, 'DM-20260606-1006', 6, NULL, '2026-06-06 08:50:00', '2026-06-07', '09:00 - 11:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Jl. Cempaka Manis No. 45)', 'Tidak ada catatan', 'QRIS', 56000, 0, 0, 56000, 'Selesai'),
(7, 'DM-20260607-1007', 7, 3, '2026-06-07 13:10:00', '2026-06-10', '13:00 - 15:00', 'delivery', 'Jl. Mulyosari Timur No. 45', 'Jangan sampai miring kuenya', 'Transfer Bank BCA', 155000, 38750, 10000, 126250, 'Selesai'),
(8, 'DM-20260608-1008', 8, 2, '2026-06-08 15:25:00', '2026-06-09', '08:00 - 10:00', 'delivery', 'Jl. Gayungsari Barat III No. 7', 'Untuk rapat pagi', 'Transfer Bank BRI', 88000, 15000, 10000, 83000, 'Selesai'),
(9, 'DM-20260609-1009', 9, NULL, '2026-06-09 17:00:00', '2026-06-10', '15:00 - 17:00', 'delivery', 'Jl. Pondok Chandra Indah No. 52', 'Tidak ada catatan', 'COD (Bayar di Tempat)', 65000, 0, 10000, 75000, 'Selesai'),
(10, 'DM-20260610-1010', 10, 5, '2026-06-10 12:00:00', '2026-06-11', '13:00 - 15:00', 'delivery', 'Jl. Taman Pinang Indah Blok F-8', 'Tidak ada catatan', 'Transfer Bank BNI', 120000, 10000, 0, 120000, 'Selesai'),
(11, 'DM-20260612-1011', 11, 1, '2026-06-12 09:30:00', '2026-06-13', '10:00 - 12:00', 'delivery', 'Jl. Ngagel Jaya Selatan No. 64', 'Pita warna pink ya kak', 'QRIS', 140000, 21000, 10000, 129000, 'Selesai'),
(12, 'DM-20260614-1012', 12, NULL, '2026-06-14 14:45:00', '2026-06-15', '15:00 - 17:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Jl. Cempaka Manis No. 45)', 'Tidak ada catatan', 'QRIS', 48000, 0, 0, 48000, 'Selesai'),
(13, 'DM-20260615-1013', 13, 3, '2026-06-15 11:20:00', '2026-06-18', '10:00 - 12:00', 'delivery', 'Jl. Kertajaya Indah Timur No. 11', 'Kejutan ulang tahun ibu', 'Transfer Bank BCA', 150000, 37500, 10000, 122500, 'Selesai'),
(14, 'DM-20260616-1014', 14, 4, '2026-06-16 16:10:00', '2026-06-17', '13:00 - 15:00', 'delivery', 'Jl. Wonokromo Tangkis No. 28', 'Tidak ada catatan', 'SeaBank', 72000, 15000, 10000, 67000, 'Selesai'),
(15, 'DM-20260618-1015', 15, NULL, '2026-06-18 10:05:00', '2026-06-19', '10:00 - 12:00', 'delivery', 'Jl. Waru Permai No. 15', 'Tidak ada catatan', 'COD (Bayar di Tempat)', 52000, 0, 10000, 62000, 'Selesai'),
(16, 'DM-20260620-1016', 16, 5, '2026-06-20 13:50:00', '2026-06-21', '15:00 - 17:00', 'delivery', 'Jl. Kebonsari Elveka III No. 9', 'Hubungi WA saat kurir sampai', 'Transfer Bank BSI', 115000, 10000, 0, 115000, 'Selesai'),
(17, 'DM-20260622-1017', 17, 2, '2026-06-22 08:40:00', '2026-06-23', '09:00 - 11:00', 'delivery', 'Jl. Citraland Emerald Blok D-5', 'Sajikan hangat', 'QRIS', 155000, 15000, 10000, 150000, 'Selesai'),
(18, 'DM-20260624-1018', 18, NULL, '2026-06-24 15:15:00', '2026-06-25', '13:00 - 15:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Jl. Cempaka Manis No. 45)', 'Tidak ada catatan', 'QRIS', 55000, 0, 0, 55000, 'Selesai'),
(19, 'DM-20260625-1019', 19, 1, '2026-06-25 18:00:00', '2026-06-26', '10:00 - 12:00', 'delivery', 'Jl. Dr. Wahidin Sudirohusodo No. 31', 'Tidak ada catatan', 'Transfer Bank Mandiri', 125000, 18750, 10000, 116250, 'Selesai'),
(20, 'DM-20260627-1020', 20, NULL, '2026-06-27 11:30:00', '2026-06-28', '13:00 - 15:00', 'delivery', 'Jl. Kartini Raya No. 17', 'Tidak ada catatan', 'COD (Bayar di Tempat)', 68000, 0, 10000, 78000, 'Selesai'),
(21, 'DM-20260701-1021', 21, 5, '2026-07-01 09:20:00', '2026-07-02', '10:00 - 12:00', 'delivery', 'Jl. Lidah Wetan V No. 12', 'Tidak ada catatan', 'QRIS', 105000, 10000, 0, 105000, 'Selesai'),
(22, 'DM-20260703-1022', 22, 3, '2026-07-03 14:10:00', '2026-07-06', '15:00 - 17:00', 'delivery', 'Jl. Margorejo Indah No. 40', 'Tart ultah anak', 'Transfer Bank BCA', 148000, 37000, 10000, 121000, 'Selesai'),
(23, 'DM-20260705-1023', 23, 3, '2026-07-05 16:45:00', '2026-07-08', '10:00 - 12:00', 'delivery', 'Jl. Pakuwon City Laguna Blok K-2', 'Kemasan hampers eksklusif', 'Transfer Bank BCA', 155000, 38750, 10000, 126250, 'Selesai'),
(24, 'DM-20260707-1024', 24, NULL, '2026-07-07 10:00:00', '2026-07-08', '13:00 - 15:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Jl. Cempaka Manis No. 45)', 'Tidak ada catatan', 'QRIS', 44000, 0, 0, 44000, 'Selesai'),
(25, 'DM-20260709-1025', 25, 4, '2026-07-09 12:30:00', '2026-07-10', '15:00 - 17:00', 'delivery', 'Jl. Pagesangan Asri II No. 16', 'Tidak ada catatan', 'QRIS', 92000, 15000, 10000, 87000, 'Selesai'),
(26, 'DM-20260711-1026', 1, 2, '2026-07-11 08:15:00', '2026-07-12', '09:00 - 11:00', 'delivery', 'Jl. Ketintang Baru III No. 14', 'Sarapan akhir pekan', 'QRIS', 138000, 15000, 10000, 133000, 'Selesai'),
(27, 'DM-20260713-1027', 3, 5, '2026-07-13 15:40:00', '2026-07-14', '13:00 - 15:00', 'delivery', 'Jl. Gubeng Kertajaya V No. 21', 'Tidak ada catatan', 'Transfer Bank Mandiri', 110000, 10000, 0, 110000, 'Selesai'),
(28, 'DM-20260715-1028', 5, NULL, '2026-07-15 11:10:00', '2026-07-16', '10:00 - 12:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Jl. Cempaka Manis No. 45)', 'Tidak ada catatan', 'QRIS', 64000, 0, 0, 64000, 'Selesai'),
(29, 'DM-20260717-1029', 7, 3, '2026-07-17 17:20:00', '2026-07-20', '15:00 - 17:00', 'delivery', 'Jl. Mulyosari Timur No. 45', 'Tambahkan lilin sparkler', 'Transfer Bank BCA', 147000, 36750, 10000, 120250, 'Selesai'),
(30, 'DM-20260719-1030', 8, NULL, '2026-07-19 13:05:00', '2026-07-20', '10:00 - 12:00', 'delivery', 'Jl. Gayungsari Barat III No. 7', 'Tidak ada catatan', 'COD (Bayar di Tempat)', 70000, 0, 10000, 80000, 'Selesai'),
(31, 'DM-20260721-1031', 11, 5, '2026-07-21 09:50:00', '2026-07-22', '13:00 - 15:00', 'delivery', 'Jl. Ngagel Jaya Selatan No. 64', 'Tidak ada catatan', 'SeaBank', 90000, 10000, 0, 90000, 'Selesai'),
(32, 'DM-20260723-1032', 13, 2, '2026-07-23 14:30:00', '2026-07-24', '10:00 - 12:00', 'delivery', 'Jl. Kertajaya Indah Timur No. 11', 'Tidak ada catatan', 'Transfer Bank BCA', 165000, 15000, 10000, 160000, 'Selesai'),
(33, 'DM-20260725-1033', 16, NULL, '2026-07-25 16:00:00', '2026-07-26', '15:00 - 17:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Jl. Cempaka Manis No. 45)', 'Tidak ada catatan', 'QRIS', 58000, 0, 0, 58000, 'Selesai'),
(34, 'DM-20260727-1034', 17, 4, '2026-07-27 10:45:00', '2026-07-28', '13:00 - 15:00', 'delivery', 'Jl. Citraland Emerald Blok D-5', 'Untuk acara arisan', 'QRIS', 84000, 15000, 10000, 79000, 'Selesai'),
(35, 'DM-20260729-1035', 22, 5, '2026-07-29 12:15:00', '2026-07-30', '10:00 - 12:00', 'delivery', 'Jl. Margorejo Indah No. 40', 'Tidak ada catatan', 'Transfer Bank BNI', 85000, 10000, 0, 85000, 'Selesai'),
(36, 'DM-20260801-1036', 23, 3, '2026-08-01 15:30:00', '2026-08-04', '15:00 - 17:00', 'delivery', 'Jl. Pakuwon City Laguna Blok K-2', 'Kue anniversary pernikahan', 'Transfer Bank BCA', 175000, 43750, 10000, 141250, 'Selesai'),
(37, 'DM-20260803-1037', 2, NULL, '2026-08-03 09:10:00', '2026-08-04', '10:00 - 12:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Jl. Cempaka Manis No. 45)', 'Tidak ada catatan', 'QRIS', 60000, 0, 0, 60000, 'Selesai'),
(38, 'DM-20260805-1038', 4, 5, '2026-08-05 11:25:00', '2026-08-06', '13:00 - 15:00', 'delivery', 'Jl. Rungkut Asri Tengah No. 19', 'Tidak ada catatan', 'Transfer Bank BRI', 128000, 10000, 0, 128000, 'Selesai'),
(39, 'DM-20260808-1039', 6, NULL, '2026-08-08 14:50:00', '2026-08-09', '15:00 - 17:00', 'delivery', 'Jl. Wiyung Indah Blok B-12', 'Tidak ada catatan', 'COD (Bayar di Tempat)', 49000, 0, 10000, 59000, 'Selesai'),
(40, 'DM-20260810-1040', 9, 1, '2026-08-10 16:20:00', '2026-08-11', '10:00 - 12:00', 'delivery', 'Jl. Pondok Chandra Indah No. 52', 'Tidak ada catatan', 'QRIS', 140000, 21000, 10000, 129000, 'Selesai'),
(41, 'DM-20260812-1041', 10, 2, '2026-08-12 08:30:00', '2026-08-13', '09:00 - 11:00', 'delivery', 'Jl. Taman Pinang Indah Blok F-8', 'Tidak ada catatan', 'Transfer Bank BSI', 72000, 15000, 10000, 67000, 'Selesai'),
(42, 'DM-20260815-1042', 12, NULL, '2026-08-15 13:40:00', '2026-08-16', '13:00 - 15:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Jl. Cempaka Manis No. 45)', 'Tidak ada catatan', 'QRIS', 78000, 0, 0, 78000, 'Selesai'),
(43, 'DM-20260817-1043', 14, 3, '2026-08-17 10:00:00', '2026-08-20', '10:00 - 12:00', 'delivery', 'Jl. Wonokromo Tangkis No. 28', 'Merayakan HUT RI & Ultah', 'Transfer Bank Mandiri', 135000, 33750, 10000, 111250, 'Selesai'),
(44, 'DM-20260820-1044', 15, NULL, '2026-08-20 15:10:00', '2026-08-21', '15:00 - 17:00', 'delivery', 'Jl. Waru Permai No. 15', 'Tidak ada catatan', 'COD (Bayar di Tempat)', 65000, 0, 10000, 75000, 'Dibatalkan'),
(45, 'DM-20260822-1045', 18, 5, '2026-08-22 11:55:00', '2026-08-23', '13:00 - 15:00', 'delivery', 'Jl. Perak Timur No. 88', 'Tidak ada catatan', 'SeaBank', 98000, 10000, 0, 98000, 'Selesai'),
(46, 'DM-20260901-1046', 19, NULL, '2026-09-01 09:45:00', '2026-09-02', '10:00 - 12:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Jl. Cempaka Manis No. 45)', 'Tidak ada catatan', 'QRIS', 75000, 0, 0, 75000, 'Selesai'),
(47, 'DM-20260905-1047', 21, 4, '2026-09-05 14:15:00', '2026-09-06', '15:00 - 17:00', 'delivery', 'Jl. Lidah Wetan V No. 12', 'Tidak ada catatan', 'QRIS', 78000, 15000, 10000, 73000, 'Siap Dikirim/Diambil'),
(48, 'DM-20260908-1048', 23, 3, '2026-09-08 16:30:00', '2026-09-11', '10:00 - 12:00', 'delivery', 'Jl. Pakuwon City Laguna Blok K-2', 'Lilin angka 20 warna gold', 'Transfer Bank BCA', 168000, 42000, 10000, 136000, 'Diproses Dapur'),
(49, 'DM-20260910-1049', 24, NULL, '2026-09-10 10:20:00', '2026-09-11', '13:00 - 15:00', 'delivery', 'Jl. Kenjeran Baru No. 73', 'Tidak ada catatan', 'COD (Bayar di Tempat)', 68000, 0, 10000, 78000, 'Diproses Dapur'),
(50, 'DM-20260912-1050', 25, 5, '2026-09-12 13:00:00', '2026-09-13', '15:00 - 17:00', 'delivery', 'Jl. Pagesangan Asri II No. 16', 'Mohon dikemas rapi', 'QRIS', 110000, 10000, 0, 110000, 'Menunggu Konfirmasi'),
(51, 'DM-20260914-1051', NULL, NULL, '2026-09-14 09:00:00', '2026-09-14', '10:00 - 12:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Walk-in Guest)', 'Pembeli langsung di kasir', 'QRIS', 56000, 0, 0, 56000, 'Selesai'),
(52, 'DM-20260915-1052', NULL, NULL, '2026-09-15 11:30:00', '2026-09-15', '12:00 - 13:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Walk-in Guest)', 'Pembeli langsung di kasir', 'COD (Bayar di Tempat)', 42000, 0, 0, 42000, 'Selesai'),
(53, 'DM-20260916-1053', NULL, NULL, '2026-09-16 14:15:00', '2026-09-16', '15:00 - 16:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Walk-in Guest)', 'Pembeli langsung di kasir', 'QRIS', 64000, 0, 0, 64000, 'Selesai'),
(54, 'DM-20260917-1054', NULL, NULL, '2026-09-17 16:45:00', '2026-09-18', '10:00 - 12:00', 'delivery', 'Jl. Ketintang Madya No. 80 (Tamu Tanpa Akun)', 'Pesanan ekspres via WA', 'Transfer Bank BCA', 135000, 0, 10000, 145000, 'Diproses Dapur'),
(55, 'DM-20260918-1055', NULL, NULL, '2026-09-18 17:30:00', '2026-09-19', '13:00 - 15:00', 'pickup', 'Ambil Sendiri di Toko Dapur Manis (Walk-in Guest)', 'Pesanan langsung non-member', 'QRIS', 85000, 0, 0, 85000, 'Menunggu Konfirmasi');

-- 2.8 Insert Data Detail Pesanan (75 Baris Data Item Kue)
INSERT INTO detail_pesanan (id_detail, id_pesanan, id_varian, id_addon, tulisan_kue, qty, harga_satuan, subtotal_item) VALUES
(1, 1, 3, 5, 'Happy Birthday Alya!', 1, 140000, 140000),
(2, 2, 20, NULL, NULL, 1, 75000, 75000),
(3, 3, 24, 3, 'HBD Citra ke-20', 1, 168000, 168000),
(4, 4, 15, 1, 'Weekend Sweet!', 1, 78000, 78000),
(5, 5, 18, 1, NULL, 1, 98000, 98000),
(6, 6, 1, NULL, NULL, 2, 28000, 56000),
(7, 7, 12, 5, 'Happy Graduation Gita', 1, 155000, 155000),
(8, 8, 26, NULL, NULL, 1, 88000, 88000),
(9, 9, 8, 1, NULL, 1, 65000, 65000),
(10, 10, 9, 1, 'Congrats Team!', 1, 120000, 120000),
(11, 11, 21, 1, 'Selamat Pagi Keluarga', 1, 140000, 140000),
(12, 12, 5, NULL, NULL, 1, 48000, 48000),
(13, 13, 12, 2, 'Selamat Ulang Tahun Ibu Tercinta', 1, 150000, 150000),
(14, 14, 30, NULL, NULL, 1, 72000, 72000),
(15, 15, 17, NULL, NULL, 1, 52000, 52000),
(16, 16, 36, 1, 'Best Wishes Putri', 1, 115000, 115000),
(17, 17, 42, 1, NULL, 1, 155000, 155000),
(18, 18, 44, NULL, NULL, 1, 55000, 55000),
(19, 19, 48, 1, 'Sweet Gift for Siti', 1, 125000, 125000),
(20, 20, 2, 1, NULL, 1, 68000, 68000),
(21, 21, 45, 1, NULL, 1, 105000, 105000),
(22, 22, 51, 3, 'HBD Jagoan Kecil 5 Tahun', 1, 148000, 148000),
(23, 23, 51, 8, 'Happy Anniversary Wulan & Suami', 1, 155000, 155000),
(24, 24, 16, NULL, NULL, 2, 22000, 44000),
(25, 25, 60, 1, NULL, 1, 92000, 92000),
(26, 26, 33, 1, NULL, 1, 138000, 138000),
(27, 27, 54, 1, 'Warm Wishes', 1, 110000, 110000),
(28, 28, 10, NULL, NULL, 2, 32000, 64000),
(29, 29, 57, 4, 'Sparkle Day Gita!', 1, 147000, 147000),
(30, 30, 56, 1, NULL, 1, 70000, 70000),
(31, 31, 6, 1, 'Choco Lovers', 1, 90000, 90000),
(32, 32, 27, 1, NULL, 1, 165000, 165000),
(33, 33, 53, NULL, NULL, 1, 58000, 58000),
(34, 34, 14, NULL, NULL, 2, 42000, 84000),
(35, 35, 23, 1, NULL, 1, 85000, 85000),
(36, 36, 24, 8, 'Happy Anniversary ke-10', 1, 175000, 175000),
(37, 37, 35, NULL, NULL, 1, 60000, 60000),
(38, 38, 39, 1, 'Party Time!', 1, 128000, 128000),
(39, 39, 59, NULL, NULL, 1, 49000, 49000),
(40, 40, 3, 5, 'HBD Indah Sayang', 1, 140000, 140000),
(41, 41, 32, NULL, NULL, 1, 72000, 72000),
(42, 42, 11, 1, NULL, 1, 78000, 78000),
(43, 43, 3, 2, 'Dirgahayu & HBD Nanda', 1, 135000, 135000),
(44, 44, 47, NULL, NULL, 1, 65000, 65000),
(45, 45, 18, 1, NULL, 1, 98000, 98000),
(46, 46, 50, 1, NULL, 1, 75000, 75000),
(47, 47, 15, 1, NULL, 1, 78000, 78000),
(48, 48, 24, 3, 'Happy 20th Birthday!', 1, 168000, 168000),
(49, 49, 38, NULL, NULL, 1, 68000, 68000),
(50, 50, 54, 1, 'Untuk Acara Keluarga', 1, 110000, 110000),
(51, 51, 19, NULL, NULL, 2, 28000, 56000),
(52, 52, 14, NULL, NULL, 1, 42000, 42000),
(53, 53, 49, NULL, NULL, 2, 32000, 64000),
(54, 54, 3, 6, 'Selamat Sukses Selalu', 1, 135000, 135000),
(55, 55, 23, 1, NULL, 1, 85000, 85000),
(56, 1, 4, NULL, NULL, 1, 20000, 20000),
(57, 2, 13, NULL, NULL, 2, 15000, 30000),
(58, 3, 7, NULL, NULL, 2, 25000, 50000),
(59, 4, 28, NULL, NULL, 2, 14000, 28000),
(60, 5, 43, NULL, NULL, 1, 22000, 22000),
(61, 7, 22, NULL, NULL, 1, 35000, 35000),
(62, 8, 19, NULL, NULL, 1, 28000, 28000),
(63, 10, 37, NULL, NULL, 2, 25000, 50000),
(64, 11, 31, NULL, NULL, 1, 26000, 26000),
(65, 13, 34, NULL, NULL, 1, 30000, 30000),
(66, 16, 40, NULL, NULL, 1, 30000, 30000),
(67, 17, 25, NULL, NULL, 1, 32000, 32000),
(68, 19, 46, NULL, NULL, 1, 35000, 35000),
(69, 21, 52, NULL, NULL, 1, 25000, 25000),
(70, 22, 58, NULL, NULL, 2, 18000, 36000),
(71, 23, 55, NULL, NULL, 1, 28000, 28000),
(72, 26, 41, NULL, NULL, 1, 82000, 82000),
(73, 29, 7, 2, 'Sweet Cupcake', 1, 30000, 30000),
(74, 32, 19, NULL, NULL, 2, 28000, 56000),
(75, 36, 46, 6, 'With Love', 1, 40000, 40000);

-- ============================================================================
-- BAGIAN 3: PEMBUATAN VIEW (BAB 5 - SOAL 6 + POIN BONUS WITH CHECK OPTION)
-- ============================================================================

-- 1) View dari JOIN: Katalog menu lengkap beserta kategori dan margin keuntungan
CREATE OR REPLACE VIEW v_katalog_lengkap AS
SELECT 
    k.nama_kategori,
    p.id_produk,
    p.nama_produk,
    vp.id_varian,
    vp.kode_porsi,
    vp.nama_porsi,
    vp.harga_modal,
    vp.harga_jual,
    (vp.harga_jual - vp.harga_modal) AS margin_keuntungan,
    vp.stok
FROM kategori k
JOIN produk p ON k.id_kategori = p.id_kategori
JOIN varian_porsi vp ON p.id_produk = vp.id_produk;

-- 2) View berisi agregat: Laporan omzet & kuantitas terjual per kategori (LEFT JOIN + COALESCE)
CREATE OR REPLACE VIEW v_omzet_kategori AS
SELECT 
    k.id_kategori,
    k.nama_kategori,
    COUNT(DISTINCT dp.id_pesanan) AS jumlah_pesanan,
    COALESCE(SUM(dp.qty), 0) AS total_item_terjual,
    COALESCE(SUM(dp.subtotal_item), 0) AS total_omzet
FROM kategori k
LEFT JOIN produk p ON k.id_kategori = p.id_kategori
LEFT JOIN varian_porsi vp ON p.id_produk = vp.id_produk
LEFT JOIN detail_pesanan dp ON vp.id_varian = dp.id_varian
GROUP BY k.id_kategori, k.nama_kategori;

-- 3) View pembatas akses staf dapur + klaim bonus WITH CHECK OPTION
CREATE OR REPLACE VIEW v_antrean_dapur AS
SELECT 
    id_pesanan,
    no_order,
    tanggal_kirim,
    waktu_kirim,
    opsi_pengiriman,
    catatan_pesanan,
    status_pesanan
FROM pesanan
WHERE status_pesanan IN ('Menunggu Konfirmasi', 'Diproses Dapur', 'Siap Dikirim/Diambil')
WITH CHECK OPTION;

-- ============================================================================
-- BAGIAN 4: USER & PRIVILEGES (BAB 4 - SOAL 5 + POIN BONUS LEVEL KOLOM)
-- ============================================================================

-- 1) Bersihkan user jika sudah ada dan buat 3 akun dengan hak akses berbeda
DROP USER IF EXISTS 'admin_dapur'@'localhost';
DROP USER IF EXISTS 'kasir_dapur'@'localhost';
DROP USER IF EXISTS 'baker_dapur'@'localhost';

CREATE USER 'admin_dapur'@'localhost' IDENTIFIED BY 'Admin#DM2026';
CREATE USER 'kasir_dapur'@'localhost' IDENTIFIED BY 'Kasir#DM2026';
CREATE USER 'baker_dapur'@'localhost' IDENTIFIED BY 'Baker#DM2026';

-- 2) Beri hak akses sesuai peran (Admin penuh, Kasir di level tabel, Baker level kolom + view)
GRANT ALL PRIVILEGES ON db_dapurmanis.* TO 'admin_dapur'@'localhost';

GRANT SELECT ON db_dapurmanis.kategori TO 'kasir_dapur'@'localhost';
GRANT SELECT ON db_dapurmanis.produk TO 'kasir_dapur'@'localhost';
GRANT SELECT ON db_dapurmanis.varian_porsi TO 'kasir_dapur'@'localhost';
GRANT SELECT ON db_dapurmanis.addon_kue TO 'kasir_dapur'@'localhost';
GRANT SELECT ON db_dapurmanis.voucher_promo TO 'kasir_dapur'@'localhost';
GRANT SELECT, INSERT ON db_dapurmanis.pelanggan TO 'kasir_dapur'@'localhost';
GRANT SELECT, INSERT ON db_dapurmanis.pesanan TO 'kasir_dapur'@'localhost';
GRANT SELECT, INSERT ON db_dapurmanis.detail_pesanan TO 'kasir_dapur'@'localhost';
GRANT SELECT ON db_dapurmanis.pengaturan_toko TO 'kasir_dapur'@'localhost';

-- Stored Function Basis Data Lanjut: Hitung Jarak (Haversine) & Ongkos Kirim Otomatis
DELIMITER $$
CREATE FUNCTION fn_hitung_jarak_km(
    lat1 DECIMAL(10,7), lon1 DECIMAL(10,7),
    lat2 DECIMAL(10,7), lon2 DECIMAL(10,7)
) RETURNS DECIMAL(6,2)
DETERMINISTIC
BEGIN
    DECLARE r_earth DOUBLE DEFAULT 6371.0;
    DECLARE dlat DOUBLE;
    DECLARE dlon DOUBLE;
    DECLARE a DOUBLE;
    DECLARE c DOUBLE;
    SET dlat = RADIANS(lat2 - lat1);
    SET dlon = RADIANS(lon2 - lon1);
    SET a = SIN(dlat / 2) * SIN(dlat / 2) +
            COS(RADIANS(lat1)) * COS(RADIANS(lat2)) *
            SIN(dlon / 2) * SIN(dlon / 2);
    SET c = 2 * ATAN2(SQRT(a), SQRT(1 - a));
    RETURN ROUND(r_earth * c, 2);
END$$

CREATE FUNCTION fn_hitung_ongkir(jarak DECIMAL(6,2)) RETURNS DECIMAL(10,2)
READS SQL DATA
BEGIN
    DECLARE v_dasar DECIMAL(10,2) DEFAULT 5000.00;
    DECLARE v_jarak_dasar DECIMAL(5,2) DEFAULT 2.00;
    DECLARE v_per_km DECIMAL(10,2) DEFAULT 2500.00;
    DECLARE v_tambahan_km INT DEFAULT 0;

    SELECT ongkir_dasar, jarak_dasar_km, tarif_per_km
    INTO v_dasar, v_jarak_dasar, v_per_km
    FROM pengaturan_toko
    WHERE id_toko = 1
    LIMIT 1;

    IF jarak <= v_jarak_dasar THEN
        RETURN v_dasar;
    END IF;

    SET v_tambahan_km = CEIL(jarak - v_jarak_dasar);
    RETURN v_dasar + (v_tambahan_km * v_per_km);
END$$
DELIMITER ;

GRANT EXECUTE ON FUNCTION db_dapurmanis.fn_hitung_jarak_km TO 'kasir_dapur'@'localhost';
GRANT EXECUTE ON FUNCTION db_dapurmanis.fn_hitung_ongkir TO 'kasir_dapur'@'localhost';

GRANT SELECT, UPDATE (status_pesanan) ON db_dapurmanis.v_antrean_dapur TO 'baker_dapur'@'localhost';
GRANT SELECT (id_varian, id_produk, nama_porsi, stok), UPDATE (stok) 
ON db_dapurmanis.varian_porsi TO 'baker_dapur'@'localhost';

FLUSH PRIVILEGES;