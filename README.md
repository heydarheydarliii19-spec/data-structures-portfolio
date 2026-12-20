Verilənlərin strukturu və alqoritmlər portfoliosu
01 — Xətti verilənlər strukturları: Singly Linked List

Qarabağ Universitetinin Verilənlərin Strukturu və Alqoritmlər fənni üzrə laboratoriya işinə əsaslanan biristiqamətli əlaqəli siyahının Python dilində reallaşdırılması.

Məqsədlər:
- Düyün (Node), istinad və baş düyün (head) anlayışlarını öyrənmək.
- Element əlavə etmə, silmə, axtarış və siyahıda hərəkət əməliyyatlarını reallaşdırmaq.
- Siyahının uzunluğunu, maksimum və minimum elementlərini müəyyən etmək.
- Düyünlərin istinadlarını dəyişdirərək siyahını yerində tərsinə çevirmək.
- Biristiqamətli, ikiistiqamətli əlaqəli siyahıları və massivləri müqayisə etmək.
  
İş prinsipi:
Hər düyün bir dəyər (data / value) və növbəti düyünə istinad (next) saxlayır. head birinci düyünü göstərir. Sonuncu düyünün next dəyəri None olur.
head -> [10] -> [20] -> [30] -> [40] -> None

Reallaşdırılmış əməliyyatlar:
Laboratoriya tapşırığı
Metod: Ən pis halda zaman mürəkkəbliyi
1. Düyün yaratmaq	Node(data)	O(1)
2. Sona element əlavə etmək	append(value)	O(n)
3. Əvvələ element əlavə etmək	prepend(value)	O(1)
4. Verilmiş elementdən sonra əlavə etmək	insert_after(target, value)	O(n)
5. Element silmək	delete(value)	O(n)
6. Element axtarmaq	search(value)	O(n)
7. Düyünləri saymaq	length()	O(n)
8. Maksimum və minimumu tapmaq	max_min()	O(n)
9. Siyahını tərsinə çevirmək	reverse()	O(n)
10. Siyahını ekrana çıxarmaq	display()	O(n)
11. İlk uyğun indeksin tapılması	find(value)	O(n)
12. Python siyahısına çevirmək	to_list()	O(n)
13. Saxlanılan uzunluğu oxumaq	len(items)	O(1)
    
Verilmiş elementdən sonra əlavə etmə və silmə əməliyyatları ilk uyğun düyün üzərində aparılır və nəticə olaraq məntiqi dəyər qaytarılır. Axtarış True və ya False, find() isə ilk uyğun indeks və ya element tapılmadıqda -1 qaytarır. Boş siyahıda max_min() metodu (None, None) qaytarır. Maksimum və minimumun hesablanması üçün dəyərlər bir-biri ilə müqayisə edilə bilməlidir.

İstifadə nümunəsi:
from linked_list import SinglyLinkedList

items = SinglyLinkedList([20, 40])
items.prepend(10)
items.insert_after(20, 30)
items.append(50)
items.display()

items.delete(30)
print("Axtarış:", items.search(40))
print("Uzunluq:", items.length())
print("Maksimum, minimum:", items.max_min())

items.reverse()
items.display()
Gözlənilən nəticə:
10 -> 20 -> 30 -> 40 -> 50 -> None
Axtarış: True
Uzunluq: 4
Maksimum, minimum: (50, 10)
50 -> 40 -> 20 -> 10 -> None

Laboratoriya test nümunələri:
Tapşırıq	Giriş verilənləri / əməliyyat	Gözlənilən nəticə

Node	15	data = 15, next = None
Append	10, 20, 30, 40	[10, 20, 30, 40]
Prepend	[20, 30, 40], 10 əlavə et	[10, 20, 30, 40]
Insert after	[10, 20, 40], 20-dən sonra 30 əlavə et	[10, 20, 30, 40]
Delete	[10, 20, 30, 40, 50], 30-u sil	[10, 20, 40, 50]
Search	[10, 20, 30, 40] siyahısında 30 və 99	True, False
Length	[11, 22, 33, 44, 55]	5
Maksimum / minimum	[23, 8, 91, 15, 42]	91, 8
Reverse	[10, 20, 30, 40, 50]	[50, 40, 30, 20, 10]

Biristiqamətli və ikiistiqamətli əlaqəli siyahıların dinamik massivlə müqayisəsi:
Xüsusiyyət - Singly Linked List	Doubly Linked List	Dinamik massiv (Python list)
Hərəkət istiqaməti - İrəli	İrəli və geri	İndeks vasitəsilə giriş
İndeksə görə giriş -	O(n)	O(n)	O(1)
Əvvələ əlavə etmə	- O(1)	O(1)	O(n)
Verilmiş düyünü silmək 	Əvvəlki düyünü tapmaq üçün ən pis halda O(n)	Düyün məlumdursa O(1)	Ən pis halda O(n)
Yaddaş	Hər düyündə bir istinad	Hər düyündə iki istinad	Ardıcıl yerləşən istinadlar massivi

Fayllar:
- [linked_list.py](linked_list.py) — Əlaqəli siyahının Python dilində reallaşdırılması.
- [test_linked_list.py](test_linked_list.py) — Avtomatik testlər.
Öyrənmə planı:
- 01 — Xətti verilənlər strukturları: əlaqəli siyahılar
- 02 — Çeşidləmə və rekursiya
- 03 — Heşləmə və axtarış
- 04 — Qeyri-xətti verilənlər strukturları
- 05 — Kiçik praktiki layihə
Əlavə tapşırıq (Challenge)
Laboratoriya hesabatında əlavə tapşırıq qeyd olunsa da, tələbləri konkret göstərilməyib. Müstəqil məşq kimi yavaş və sürətli göstəricilərdən istifadə edərək siyahının orta düyününü tapmaq təklif olunur. Bu tapşırıq hazır test toplusuna daxil deyil.
