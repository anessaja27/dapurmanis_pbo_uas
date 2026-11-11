# ==============================================================================
# File: gui/armada_view.py
# Deskripsi: Tampilan Manajemen Armada Kampus (Kendaraan Listrik, Sepeda, Truk).
# Mendemonstrasikan Encapsulation (Getter/Setter/Validasi) & Hirarki Inheritance.
# ==============================================================================

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional

from services.logistics_manager import LogisticsManager
from models.armada_listrik import KendaraanListrik
from models.armada_sepeda import SepedaKargo
from models.armada_truk import TrukDaurUlang
from gui import theme


class ArmadaView(tk.Frame):
    """
    Panel Antarmuka Pengelolaan Armada Logistik Hijau.
    """

    def __init__(self, parent: tk.Widget, manager: LogisticsManager):
        super().__init__(parent, bg=theme.BG_MAIN)
        self.manager = manager

        self._bangun_tampilan()
        self.perbarui_tabel()

    def _bangun_tampilan(self) -> None:
        # Header View
        header_frame = tk.Frame(self, bg=theme.BG_CARD, padx=20, pady=16, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        header_frame.pack(fill=tk.X, padx=20, pady=(20, 15))

        tk.Label(
            header_frame,
            text="🚚 Manajemen Armada Ramah Lingkungan",
            font=(theme.FONT_FAMILY, 14, "bold"),
            bg=theme.BG_CARD,
            fg=theme.TEXT_DARK
        ).pack(anchor="w")

        tk.Label(
            header_frame,
            text="Implementasi OOP Encapsulation & Inheritance: Kendaraan Listrik (EV), Sepeda Kargo, dan Truk B35",
            font=(theme.FONT_FAMILY, 9),
            bg=theme.BG_CARD,
            fg=theme.TEXT_MUTED
        ).pack(anchor="w", pady=(3, 0))

        # Action Toolbar
        toolbar = tk.Frame(self, bg=theme.BG_MAIN)
        toolbar.pack(fill=tk.X, padx=20, pady=(0, 12))

        btn_tambah = tk.Button(
            toolbar, text="➕ Daftarkan Armada Baru", bg=theme.PRIMARY, fg="white",
            font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=12, pady=6,
            command=self._buka_dialog_tambah_armada
        )
        btn_tambah.pack(side=tk.LEFT, padx=(0, 8))

        btn_isi_daya = tk.Button(
            toolbar, text="⚡ Isi Daya Baterai EV", bg=theme.ACCENT_BLUE, fg="white",
            font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=12, pady=6,
            command=self._aksi_isi_daya
        )
        btn_isi_daya.pack(side=tk.LEFT, padx=(0, 8))

        btn_toggle_status = tk.Button(
            toolbar, text="🔄 Alihkan Status (Tersedia / Servis)", bg="#e2e8f0", fg=theme.TEXT_DARK,
            font=(theme.FONT_FAMILY, 9), relief="flat", padx=10, pady=6,
            command=self._aksi_toggle_status
        )
        btn_toggle_status.pack(side=tk.LEFT, padx=(0, 8))

        btn_hapus = tk.Button(
            toolbar, text="🗑️ Hapus Armada", bg=theme.ACCENT_RED, fg="white",
            font=(theme.FONT_FAMILY, 9), relief="flat", padx=10, pady=6,
            command=self._aksi_hapus_armada
        )
        btn_hapus.pack(side=tk.RIGHT)

        # Tabel Armada
        table_frame = tk.Frame(self, bg=theme.BG_CARD, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        kolom = ("id", "nama", "tipe", "lokasi", "status", "kapasitas", "biaya_km", "jarak_total", "spesifikasi")
        self.tree = ttk.Treeview(table_frame, columns=kolom, show="headings", height=10)

        self.tree.heading("id", text="ID")
        self.tree.heading("nama", text="Nama Kendaraan")
        self.tree.heading("tipe", text="Tipe Armada")
        self.tree.heading("lokasi", text="Lokasi Terkini")
        self.tree.heading("status", text="Status")
        self.tree.heading("kapasitas", text="Kapasitas (kg)")
        self.tree.heading("biaya_km", text="Biaya/km (Rp)")
        self.tree.heading("jarak_total", text="Total Jarak (km)")
        self.tree.heading("spesifikasi", text="Spesifikasi Khusus (Encapsulation Data)")

        self.tree.column("id", width=65, anchor="center")
        self.tree.column("nama", width=140, anchor="w")
        self.tree.column("tipe", width=140, anchor="w")
        self.tree.column("lokasi", width=160, anchor="w")
        self.tree.column("status", width=95, anchor="center")
        self.tree.column("kapasitas", width=95, anchor="center")
        self.tree.column("biaya_km", width=100, anchor="center")
        self.tree.column("jarak_total", width=105, anchor="center")
        self.tree.column("spesifikasi", width=260, anchor="w")

        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def perbarui_tabel(self) -> None:
        for item in self.tree.get_children():
            self.tree.delete(item)

        for arm in self.manager.daftar_armada:
            self.tree.insert("", tk.END, values=(
                arm.id_armada,
                arm.nama_kendaraan,
                arm.get_tipe_armada(),
                arm.lokasi_saat_ini,
                arm.status_operasional,
                f"{arm.kapasitas_maksimal_kg:.0f} kg",
                f"Rp {arm.biaya_dasar_km:,.0f}",
                f"{arm.total_jarak_km:.2f} km",
                arm.get_spesifikasi_ringkas()
            ))

    def _get_armada_terpilih(self) -> Optional[str]:
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Pilih Data", "Silakan klik salah satu baris armada terlebih dahulu.")
            return None
        values = self.tree.item(selected[0], "values")
        return values[0]

    def _aksi_isi_daya(self) -> None:
        armada_id = self._get_armada_terpilih()
        if not armada_id:
            return

        arm = self.manager.cari_armada_by_id(armada_id)
        if not isinstance(arm, KendaraanListrik):
            messagebox.showinfo("Bukan EV", f"Armada {arm.nama_kendaraan} bukan Kendaraan Listrik.")
            return

        arm.isi_daya(100.0)
        self.manager.simpan_data_ke_file()
        self.perbarui_tabel()
        messagebox.showinfo("Baterai Terisi Penuh", f"Daya baterai {arm.nama_kendaraan} berhasil diisi hingga 100%!")

    def _aksi_toggle_status(self) -> None:
        armada_id = self._get_armada_terpilih()
        if not armada_id:
            return

        arm = self.manager.cari_armada_by_id(armada_id)
        status_skrg = arm.status_operasional
        status_baru = "Pemeliharaan" if status_skrg == "Tersedia" else "Tersedia"
        arm.set_status_operasional(status_baru)
        self.manager.simpan_data_ke_file()
        self.perbarui_tabel()

    def _aksi_hapus_armada(self) -> None:
        armada_id = self._get_armada_terpilih()
        if not armada_id:
            return

        konfirmasi = messagebox.askyesno("Konfirmasi Hapus", f"Apakah Anda yakin ingin menghapus armada '{armada_id}'?")
        if konfirmasi:
            self.manager.hapus_armada(armada_id)
            self.perbarui_tabel()
            messagebox.showinfo("Berhasil", f"Armada {armada_id} telah dihapus.")

    def _buka_dialog_tambah_armada(self) -> None:
        """Membuka pop-up dialog modal untuk mendaftarkan armada baru dengan validasi Encapsulation."""
        dialog = tk.Toplevel(self)
        dialog.title("Tambah Armada Baru - EcoLogix UNESA")
        dialog.geometry("450x420")
        dialog.configure(bg=theme.BG_CARD)
        dialog.resizable(False, False)
        dialog.grab_set()

        # Header Dialog
        tk.Label(dialog, text="Pendaftaran Armada Ramah Lingkungan", font=(theme.FONT_FAMILY, 11, "bold"),
                 bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(pady=(15, 10))

        form = tk.Frame(dialog, bg=theme.BG_CARD, padx=20)
        form.pack(fill=tk.BOTH, expand=True)

        # 1. Tipe Armada
        tk.Label(form, text="Jenis Armada (Inheritance):", font=(theme.FONT_FAMILY, 9), bg=theme.BG_CARD).grid(row=0, column=0, sticky="w", pady=4)
        tipe_var = tk.StringVar(value="Kendaraan Listrik (EV)")
        cb_tipe = ttk.Combobox(form, textvariable=tipe_var, values=["Kendaraan Listrik (EV)", "Sepeda Kargo Kampus", "Truk Daur Ulang"], state="readonly")
        cb_tipe.grid(row=0, column=1, sticky="ew", pady=4)

        # 2. ID Armada
        tk.Label(form, text="ID Armada (Protected):", font=(theme.FONT_FAMILY, 9), bg=theme.BG_CARD).grid(row=1, column=0, sticky="w", pady=4)
        ent_id = ttk.Entry(form)
        ent_id.insert(0, f"ARM-{len(self.manager.daftar_armada) + 1:02d}")
        ent_id.grid(row=1, column=1, sticky="ew", pady=4)

        # 3. Nama Kendaraan
        tk.Label(form, text="Nama Kendaraan:", font=(theme.FONT_FAMILY, 9), bg=theme.BG_CARD).grid(row=2, column=0, sticky="w", pady=4)
        ent_nama = ttk.Entry(form)
        ent_nama.insert(0, "UNESA Eco-Carrier")
        ent_nama.grid(row=2, column=1, sticky="ew", pady=4)

        # 4. Kapasitas Maksimal
        tk.Label(form, text="Kapasitas Muatan (kg):", font=(theme.FONT_FAMILY, 9), bg=theme.BG_CARD).grid(row=3, column=0, sticky="w", pady=4)
        ent_kapasitas = ttk.Entry(form)
        ent_kapasitas.insert(0, "200")
        ent_kapasitas.grid(row=3, column=1, sticky="ew", pady=4)

        # 5. Biaya Dasar per km
        tk.Label(form, text="Biaya Dasar/km (Rp):", font=(theme.FONT_FAMILY, 9), bg=theme.BG_CARD).grid(row=4, column=0, sticky="w", pady=4)
        ent_biaya = ttk.Entry(form)
        ent_biaya.insert(0, "2500")
        ent_biaya.grid(row=4, column=1, sticky="ew", pady=4)

        # 6. Lokasi Awal
        tk.Label(form, text="Lokasi Awal Gedung:", font=(theme.FONT_FAMILY, 9), bg=theme.BG_CARD).grid(row=5, column=0, sticky="w", pady=4)
        lokasi_var = tk.StringVar(value="Gedung K10 Vokasi (D4 MI)")
        cb_lokasi = ttk.Combobox(form, textvariable=lokasi_var, values=self.manager.graph.get_semua_lokasi(), state="readonly")
        cb_lokasi.grid(row=5, column=1, sticky="ew", pady=4)

        def simpan():
            try:
                id_arm = ent_id.get().strip()
                nama_arm = ent_nama.get().strip()
                kap_val = float(ent_kapasitas.get())
                biaya_val = float(ent_biaya.get())
                lok_val = lokasi_var.get()
                pilihan_tipe = tipe_var.get()

                # Demonstrasi Polimorfisme Konstruksi Objek
                if "Listrik" in pilihan_tipe:
                    obj = KendaraanListrik(id_arm, nama_arm, kap_val, biaya_val, lok_val, 40.0, 100.0)
                elif "Sepeda" in pilihan_tipe:
                    obj = SepedaKargo(id_arm, nama_arm, kap_val, biaya_val, lok_val, True, 2000.0)
                else:
                    obj = TrukDaurUlang(id_arm, nama_arm, kap_val, biaya_val, lok_val, 0.22, True)

                self.manager.tambah_armada(obj)
                self.perbarui_tabel()
                dialog.destroy()
                messagebox.showinfo("Sukses", f"Armada {nama_arm} [{id_arm}] berhasil didaftarkan!")
            except ValueError as ve:
                messagebox.showerror("Validasi Encapsulation Gagal", f"Data masukan tidak valid:\n{str(ve)}")
            except Exception as ex:
                messagebox.showerror("Error", f"Terjadi kesalahan: {str(ex)}")

        btn_simpan = tk.Button(dialog, text="Simpan Armada", bg=theme.PRIMARY, fg="white",
                               font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=16, pady=8, command=simpan)
        btn_simpan.pack(pady=15)

