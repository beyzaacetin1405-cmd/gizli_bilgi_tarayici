# Proje Hakkında

## Projenin Amacı

Bu proje, örnek dosyalar üzerinden güvenlik açısından önemli olabilecek bulguları tespit etmek ve bu bulguları belirli önem seviyelerine göre sınıflandırmak amacıyla hazırlanmıştır.

Proje kapsamında dosyalar incelenerek tespit edilen sorunlar analiz edilir. Elde edilen sonuçlar Critical, High ve Medium gibi önem seviyelerine ayrılır. Böylece hangi bulguların daha öncelikli olduğu kolayca görülebilir.

Proje, yazılım güvenliği ve dosya analizi konularını öğrenmek ve uygulamalı olarak incelemek amacıyla geliştirilmiştir.

## Projenin Özellikleri

- Örnek dosyalar üzerinden analiz yapabilme.
- Dosyalarda bulunan belirli güvenlik bulgularını tespit etme.
- Tespit edilen bulguları önem seviyelerine göre ayırma.
- Critical, High ve Medium seviyelerinde sınıflandırma yapma.
- Analiz sonuçlarını çıktı dosyalarına kaydetme.
- Sonuçları daha kolay inceleyebilmek için düzenli bir klasör yapısı kullanma.

## Kullanılan Teknolojiler

Projede Python programlama dili kullanılmıştır. Kodların hazırlanması ve düzenlenmesi aşamasında Visual Studio Code geliştirme ortamından yararlanılmıştır.

Proje hazırlanırken dosya okuma, analiz yapma, sonuçları sınıflandırma ve çıktı oluşturma gibi işlemler üzerinde çalışılmıştır.

## Proje Klasör Yapısı

Proje içerisinde farklı amaçlarla kullanılan klasör ve dosyalar bulunmaktadır.

- `ornek_dosyalar/`: Analiz işlemlerinde kullanılan örnek dosyaları içerir.
- `outputs/`: Analiz sonucunda oluşturulan çıktıların kaydedildiği klasördür.
- `notlar.txt`: Örnek dosyalar içerisinde bulunan metin dosyasıdır.
- `README.md`: Projenin amacı, özellikleri ve kullanım bilgilerini açıklar.
- `NOTLAR.md`: Projeyle ilgili açıklamaları ve önemli notları içerir.

## Projenin Çalışma Mantığı

Proje çalıştırıldığında öncelikle belirlenen örnek dosyalar incelenir. Dosyaların içerisinde bulunan bilgiler kontrol edilir ve belirlenen kurallara uygun olan bulgular tespit edilir.

Tespit edilen bulgular önem derecelerine göre sınıflandırılır. Daha sonra elde edilen sonuçlar outputs klasörüne kaydedilir.

Bu işlem sayesinde analiz sonuçları programın çalıştığı ekrandan takip edilebilir ve daha sonra çıktı klasöründen tekrar incelenebilir.

## Örnek Çalıştırma Sonucu

Yapılan denemelerden birinde toplam 6 adet bulgu tespit edilmiştir.

Sonuçların önem seviyelerine göre dağılımı şu şekildedir:

- Critical: 3 bulgu
- High: 1 bulgu
- Medium: 2 bulgu

Toplam Bulgu Sayısı: 6

Bu sonuçlar programın örnek dosyalar üzerinde yaptığı analizlerden elde edilmiştir.

## Nasıl Çalıştırılır?

1. Proje klasörü Visual Studio Code ile açılır.
2. Gerekli dosyaların proje içerisinde bulunduğu kontrol edilir.
3. VS Code içerisinden Terminal bölümü açılır.
4. Projenin ana Python dosyası çalıştırılır.
5. Analiz işlemi tamamlandıktan sonra ekranda gösterilen sonuçlar incelenir.
6. Oluşturulan çıktı dosyaları outputs klasöründen kontrol edilir.

Çalıştırma sırasında kullanılan dosyaların proje klasörü içerisinde bulunmasına dikkat edilmelidir.

## Projenin Geliştirilme Süreci

Proje hazırlanırken öncelikle dosya yapısı oluşturulmuş, ardından analiz işlemlerinin nasıl gerçekleştirileceği üzerinde çalışılmıştır.

Kodların düzenlenmesi ve test edilmesi aşamasında farklı denemeler yapılmıştır. Programın çalışması kontrol edilmiş ve elde edilen sonuçların çıktı klasörüne kaydedilmesi sağlanmıştır.

Bu proje sayesinde Python ile dosya işlemleri, veri analizi, bulguların sınıflandırılması ve sonuçların raporlanması konularında uygulamalı çalışma yapılmıştır.

## Sonuç

Bu çalışma, temel seviyede dosya analizi ve güvenlik bulgularının sınıflandırılması konularını öğrenmek amacıyla hazırlanmıştır. Proje üzerinde yapılan denemeler sonucunda analiz işlemlerinin gerçekleştirilmesi ve sonuçların düzenli şekilde kaydedilmesi sağlanmıştır.

Proje ilerleyen aşamalarda yeni analiz özellikleri eklenerek geliştirilebilir.