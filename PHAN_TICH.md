# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng                                          | Dữ liệu nhập (kiểu)           | Kết quả in ra khi hợp lệ                                                                                                                                                                                  | Thông báo trong các bẫy                                                                                                    |
| ---------------------------------------------------- | --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| **Chức năng 1 — Xem lịch theo tiêu chí** | Không có                        | +) Nếu chọn 1 — giờ tăng, cùng giờ phòng tăng<br />+) Nếu chọn 2 — ghế trống giảm, cùng ghế giờ tăng rồi phòng tăng;<br />+) Nếu chọn ; 3 — tên phim A-Z, cùng phim giờ tăng. | 1 Nếu chọn sai ko chọn 1,2,3 thông báo: `Tiêu chí phải là 1, 2 hoặc 3`<br />2. **Không sửa lịch gốc.** |
| **Chức năng 2 — Đặt vé**                 | Mã suất (str)<br />Số vé(int) | In ra:Đã đặt vé suất ..., còn ...ghế                                                                                                                                                                  | Nếu hết vé : Thông báo Suất 0 ghế báo hết vé;<br />Đặt quá số ghế trống bị từ chối;                        |
| **Chức năng 3 — Xem suất còn vé**        | Không có                        | Hiển thị : Mã suất và số vé                                                                                                                                                                            | Nếu **Cùng ghế trống.**: In ra đảo giờ                                                                          |
| **Chức năng 4 — Thoát.**                   | không có                        | In : Tạm biệt và hẹn gặp lại                                                                                                                                                                            | Chọn ngoài 1,2,3,4 : Thông báo chỉ chọn 1,2,3,4                                                                          |

## 2. Luồng chương trình

* Khởi tạo danh sách `shows` từ hàm `make_shows()`.
* Dùng vòng lặp `while True` để in menu chính (4 chức năng) và nhận lựa chọn từ người dùng.
* Rẽ nhánh theo lựa chọn:
  * **Chọn 1 (Xem lịch theo tiêu chí):** Hiện menu phụ (1–3). Nếu nhập sai thì in lỗi `Tiêu chí phải là 1, 2 hoặc 3`. Nếu hợp lệ thì gọi `sort_shows()` để lấy danh sách đã sắp xếp (không sửa list gốc) rồi in ra màn hình.
  * **Chọn 2 (Đặt vé):** Nhập mã suất (không phân biệt hoa/thường). Tìm suất chiếu, nếu không thấy thì báo `Không có suất <mã>`. Nếu ghế trống bằng 0 thì báo `Suất <mã> đã hết vé`. Nếu còn vé thì nhập số vé, kiểm tra từ `1` đến `ghế trống` (sai thì báo lỗi), hợp lệ thì trừ số ghế và in thông báo thành công.
  * **Chọn 3 (Xem suất còn vé):** Lọc ra các suất có `ghế trống > 0`, sắp xếp theo tiêu chí 1 (giờ tăng, phòng tăng) rồi in ra.
  * **Chọn 4 (Thoát):** In lời chào và dùng `break` để kết thúc vòng lặp.
  * **Nhập khác 1–4:** Báo lỗi và quay lại menu chính (không làm dừng chương trình).

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2



Với mỗi suất chiếu `s = [mã, phim, giờ, phòng, ghế_trống]`:

* **Tiêu chí 1 (Theo giờ chiếu):** `(s[2], s[3])` — giờ tăng dần, cùng giờ thì phòng tăng dần.
* **Tiêu chí 2 (Nhiều ghế trống nhất):** `(-s[4], s[2], s[3])` — thêm dấu trừ `-` để ghế trống giảm dần, cùng ghế thì giờ tăng, cùng giờ thì phòng tăng.
* **Tiêu chí 3 (Theo tên phim):** `(s[1], s[2])` — tên phim tăng dần (A–Z), cùng phim thì giờ tăng dần.

**Cách Python so sánh 2 tuple:** Python so sánh lần lượt từ phần tử đầu tiên (trái sang phải). Nếu phần tử ở vị trí đó khác nhau thì quyết định luôn thứ tự; nếu bằng nhau thì mới xét tiếp sang phần tử kế tiếp.

**Chạy tay tiêu chí 2 trên 6 suất mẫu:**

* `S02` (120 ghế, 09:15, P1) -> khóa `(-120, '09:15', 'P1')`
* `S03` (42 ghế, 09:15, P2) -> khóa `(-42, '09:15', 'P2')`
* `S05` (80 ghế, 14:00, P2) -> khóa `(-80, '14:00', 'P2')`
* `S06` (42 ghế, 19:30, P1) -> khóa `(-42, '19:30', 'P1')`
* `S01` (42 ghế, 19:30, P3) -> khóa `(-42, '19:30', 'P3')`
* `S04` (0 ghế, 21:50, P1) -> khóa `(0, '21:50', 'P1')`

**Thứ tự kết quả sau khi sắp xếp tăng dần theo khóa:**

1. `S02` — `(-120, '09:15', 'P1')`
2. `S05` — `(-80, '14:00', 'P2')`
3. `S03` — `(-42, '09:15', 'P2')`
4. `S06` — `(-42, '19:30', 'P1')`
5. `S01` — `(-42, '19:30', 'P3')`
6. `S04` — `(0, '21:50', 'P1')`

## 4. Vì sao reverse=True sai

Khi dùng khóa `(ghế trống, giờ, phòng)` kèm `reverse=True`, Python sẽ **đảo ngược toàn bộ** mọi phần tử trong tuple (cả ghế trống, giờ lẫn phòng), thay vì chỉ giảm dần số ghế.

Ở nhóm 3 suất cùng 42 ghế (`S03`, `S06`, `S01`), kết quả bị ngược thành:

1. `S01` | 19:30 | P3 | 42 ghế *(sai: giờ muộn và phòng lớn nhất lại lên đầu)*
2. `S06` | 19:30 | P1 | 42 ghế
3. `S03` | 09:15 | P2 | 42 ghế *(sai: giờ sớm nhất lại xuống cuối)*

## 5. Big-O, sorted và list.sort()

* **Big-O của `sort_shows`:** **$O(n \log n)$** (sử dụng thuật toán Timsort có sẵn của Python, chỉ gọi `sorted()` đúng 1 lần nên chạy rất nhanh với 20.000 suất).
* **`sorted()` trả về list mới:** Vì nó tạo ra một bản sao đã sắp xếp và giữ nguyên danh sách gốc không bị thay đổi (đúng yêu cầu bài toán).
* **`list.sort()` trả về `None`:** Vì nó sắp xếp trực tiếp trên list gốc (in-place) để tiết kiệm bộ nhớ, Python quy ước các hàm làm thay đổi trực tiếp dữ liệu gốc sẽ trả về `None`.
