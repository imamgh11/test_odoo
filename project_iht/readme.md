# Tutorial install custom helpdesk

1. Download Module dari odoo_base
2. Update list module (Gunakan Debug)
3. Install Module

# Tutorial penggunaan custom helpdesk

1. Install dependency app
2. Bikin Warehouse untuk gudang LIO dan gudang showroom
3. Update pengaturan di `Setting/Custom Helpdesk Configuration`.
4. Aplikasi akan berjalan sesuai flow.

# Flow aplikasi CS
1. CS membuat draft ticket
2. CS mengisi category 
3. CS mengisi tipe repair
4. CS mengisi invouce/serial number
5. CS mengisi pelanggan
6. CS konfirmasi penggunaan JNE ke customer dan juga konfirmasi biaya pengiriman
7. CS mengisi produk untuk perbaikan dan juga symptompt
8. CS mengisi data kelengkapan produk
9. CS mengkonfirmasi ticket
10. CS menunggu Teknsi dan admin teknisi menerima dan mengecek RO.
11. CS mendapat hasil pengecekan barang dan konfirmasi kembali ke pelanggan mengenai hasil pengecekan.
12. CS membuat quotation berdasarkan hasil konfirmasi.
13. CS mengupload bukti pembayaran ke thread dan submit bukti pembayaran tsb. (Ticket akan di lanjutkan ke cashier)
14. CS akan menerima kembali barang jika customer tidak minta pengiriman melalui JNE dan akan mengembalikan barang ke customer

# Flow aplikasi Admin Teknsi
1. Admin teknisi menerima RO dari CS
2. Admin teknisi melakukan pengecekan kelengkapan barang pada RO dan menekan tombol terima barang ketika sudah selesai mengecek. (barang akan diberikan ke Teknisi)
3. Admin teknisi menunggu pengecekan oleh teknisi dan pembayaran oleh customer.
4. Setelah customer membayar admin teknisi akan menunggu request sparepart dari teknisi.
5. Setelah menerima request, admin teknisi dapat print request tersebut dan menyerahkan sparepart ke teknisi
6. Setelah barang di perbaiki admin teknisi dapat melakukan pengecekan apakah dikirim ke customer atau ke cs

# Flow aplikasi Teknisi
1. Teknisi menerima barang dari admin teknisi
2. Teknisi dapat melakukan pengecekan terhadap barang tsb.
3. Ketika barang sudah selesai di check, hasil dapat di submit untuk melakukan konfirmasi dengan customer.
4. Setelah sparepart di bayar teknisi dapat mengajukan request sparepart ke admin teknisi.
5. Setelah menerima sparepart, teknisi dapat mulai perbaikan.
6. Setelah perbaikan teknisi dapat mengembailkan barang ke admin teknisi