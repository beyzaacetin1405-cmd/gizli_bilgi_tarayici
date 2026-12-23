**Anahtarım GitHub'a sızarsa ne yaparım ? 
1. Anahtarı hemen iptal et: İlgili panelden anahtarı sil veya devre dışı bırak. Repoyu silmek yetmez, anahtar zaten kopyalanmış olabilir.
2. Yeni anahtar üret: Yenisini .env dosyasında tut, .gitignore'a .env ekle, kodda os.getenv kullan.
3. Kullanımı kontrol et: Hesaptaki kullanım ve fatura kayıtlarına bakıp yetkisiz istek var mı incele.
4. Git geçmişini temizle: Anahtar eski commit'lerde de durur. git-filter-repo veya BFG ile geçmişten sil, gerekirse repoyu yeniden oluştur. 
5. Önlem al: Commit öncesi tarama ve GitHub secret scanning kullan. 