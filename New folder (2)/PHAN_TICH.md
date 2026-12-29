# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem suất chiếu** | Lựa chọn menu phụ `sub_choice` (`str`: `"1"` hoặc `"2"`). Nội bộ gọi `sort_shows(shows, mode)` với `mode` là `"gio"` hoặc `"ghe"`. | Danh sách suất chiếu đã xếp trên bản sao, mỗi dòng dạng `<mã> \| <giờ> \| <tên phim> \| <k> ghế trống` (nếu `0` ghế thì in `Hết vé`). Cuối danh sách in `(xếp xong sau <k> lượt)`. Không thay đổi thứ tự lịch gốc. | - Menu phụ không phải `1` hoặc `2`: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`<br>- Bẫy 1 (cùng khóa): `S1` và `S5` cùng `42` ghế trống → xếp theo mã tăng dần (`S1` trước `S5`).<br>- Bẫy 2 (dừng sớm): danh sách đã xếp chạy đúng `1` lượt; lệch 1 cặp kề nhau chạy `2` lượt; list rỗng trả `([], 0)`.<br>- Bẫy 5 (không sửa lịch gốc): sao chép list mới trước khi xếp, không dùng `sort()`/`sorted()`. |
| **2. Thêm suất chiếu** | `code` (`str`), `film` (`str`), `time_text` (`str` dạng `HH:MM`), `seats_text` (`str` số nguyên `0..200`). | Chuẩn hóa mã in hoa (`s6` → `S6`), bỏ khoảng trắng thừa ở mã/tên/giờ/số ghế, thêm `[mã, tên phim, giờ, số ghế]` vào `shows` và in `Đã thêm suất <MÃ>`. | - Mã trống hoặc trùng (không phân biệt hoa thường): `Lỗi: Mã suất trống hoặc đã có: <mã>`<br>- Tên phim trống (sau `strip()`): `Lỗi: Tên phim không được để trống`<br>- Bẫy 3 (giờ sai: `07:59`, `24:00`, `9:15`, `09:60`, `09-15`, chữ, rỗng): `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`<br>- Số ghế không phải số nguyên ASCII trong `[0, 200]` (âm, thập phân, chữ, `201`...): `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| **3. Đặt vé** | `code` (`str`, không phân biệt hoa thường), `qty_text` (`str` số nguyên `1..10`). | Trừ `qty` khỏi số ghế trống của suất tìm được và in `Đặt vé thành công. Còn <k> ghế`. | - Bẫy 4 (mã không tồn tại): `Lỗi: Không có suất <mã>`<br>- Bẫy 4 (số vé `0`, `11`, âm, thập phân, chữ, rỗng): `Lỗi: Số vé phải từ 1 đến 10`<br>- Bẫy 4 (suất hết vé hoặc `qty > số ghế còn`): `Lỗi: Suất <mã> chỉ còn <k> ghế`. Mọi lỗi đều giữ nguyên số ghế. |
| **4. Thoát** | Lựa chọn menu chính `choice` = `"4"` (`str`). | In `Tạm biệt!` và kết thúc vòng lặp chương trình. | Menu chính nhập ngoài `1..4` (chữ, rỗng, số khác): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi in lại menu, không dừng chương trình. |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo `shows = make_shows()` gồm 5 suất chiếu mẫu theo thứ tự nhập ban đầu.
2. Lặp vô hạn (`while True`):
   - Gọi `show_menu()` để in menu chính.
   - Đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
   - Nếu `choice == "1"` (**Xem suất chiếu**):
     - In menu phụ: `1. Theo giờ chiếu`, `2. Theo ghế trống`.
     - Đọc `sub_choice = input("Xếp theo (1-2): ").strip()`.
     - Nếu `sub_choice == "1"` → `mode = "gio"`; nếu `sub_choice == "2"` → `mode = "ghe"`; ngược lại in `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` và quay về menu chính.
     - Gọi `sorted_list, passes = sort_shows(shows, mode)`.
     - In từng dòng định dạng `<mã> | <giờ> | <tên phim> | <trạng thái ghế>` (`Hết vé` khi `seats == 0`, ngược lại `<seats> ghế trống`).
     - In `(xếp xong sau <passes> lượt)`.
   - Nếu `choice == "2"` (**Thêm suất chiếu**):
     - Nhập lần lượt `code`, `film`, `time_text`, `seats_text`.
     - Trong khối `try ... except ValueError as error`:
       - Gọi `added_code = add_show(shows, code, film, time_text, seats_text)` và in `Đã thêm suất {added_code}`.
       - Nếu phát sinh `ValueError`, in `Lỗi: {error}` và tiếp tục vòng lặp.
   - Nếu `choice == "3"` (**Đặt vé**):
     - Nhập `code`, `qty_text`.
     - Trong khối `try ... except ValueError as error`:
       - Gọi `remaining = book(shows, code, qty_text)` và in `Đặt vé thành công. Còn {remaining} ghế`.
       - Nếu phát sinh `ValueError`, in `Lỗi: {error}` và tiếp tục vòng lặp.
   - Nếu `choice == "4"` (**Thoát**):
     - In `Tạm biệt!` và `break` khỏi vòng lặp.
   - Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`

```text
MÃ GIẢ:
shows <- make_shows()
LẶP MÃI:
    in menu chính
    choice <- đọc chuỗi và strip()
    NẾU choice == "1":
        in menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống)
        sub_choice <- đọc chuỗi và strip()
        NẾU sub_choice == "1": mode <- "gio"
        NGƯỢC LẠI NẾU sub_choice == "2": mode <- "ghe"
        NGƯỢC LẠI:
            in "Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2."
            TIẾP TỤC LẶP
        sorted_list, passes <- sort_shows(shows, mode)
        VỚI MỖI show TRONG sorted_list:
            in format_show(show)
        in "(xếp xong sau " + passes + " lượt)"
    NGƯỢC LẠI NẾU choice == "2":
        đọc code, film, time_text, seats_text
        THỬ:
            added_code <- add_show(shows, code, film, time_text, seats_text)
            in "Đã thêm suất " + added_code
        BẮT ValueError error:
            in "Lỗi: " + error
    NGƯỢC LẠI NẾU choice == "3":
        đọc code, qty_text
        THỬ:
            remaining <- book(shows, code, qty_text)
            in "Đặt vé thành công. Còn " + remaining + " ghế"
        BẮT ValueError error:
            in "Lỗi: " + error
    NGƯỢC LẠI NẾU choice == "4":
        in "Tạm biệt!"
        THOÁT LẶP
    NGƯỢC LẠI:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

## 3. Hàm so sánh cho hai cách xếp

Định nghĩa hàm `comes_before(show_a, show_b, mode)` trả về `True` khi `show_a` phải đứng **trước** `show_b`:

- Mỗi suất có cấu trúc `[mã, tên phim, giờ_HH_MM, số_ghế]`.
- **Theo giờ chiếu (`mode == "gio"`)**: ưu tiên giờ tăng dần, nếu cùng giờ thì theo mã suất (in hoa) tăng dần:
  ```python
  (show_a[2], show_a[0].upper()) < (show_b[2], show_b[0].upper())
  ```
  Vì giờ luôn được kiểm tra định dạng cố định 2 chữ số `HH:MM` (từ `08:00` đến `23:59`), thứ tự từ điển của chuỗi giờ trùng hoàn toàn với thứ tự thời gian thực.
- **Theo ghế trống (`mode == "ghe"`)**: ưu tiên số ghế trống giảm dần (dùng dấu `-` để đổi chiều so sánh), nếu cùng số ghế thì theo mã suất (in hoa) tăng dần:
  ```python
  (-show_a[3], show_a[0].upper()) < (-show_b[3], show_b[0].upper())
  ```
  Ví dụ với `S1` (42 ghế) và `S5` (42 ghế): `(-42, "S1") < (-42, "S5")` là `True`, nên `S1` luôn đứng trước `S5`.

Trong vòng lặp Bubble sort, ta chỉ đổi chỗ cặp kề nhau `(result[j], result[j + 1])` khi `comes_before(result[j + 1], result[j], mode)` là `True` (tức phần tử bên phải thực sự đứng trước phần tử bên trái). Điều kiện so sánh ngặt `<` đảm bảo không đổi chỗ khi hai phần tử bằng khóa.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước

1. Kiểm tra `mode` hợp lệ (`"gio"` hoặc `"ghe"`).
2. Tạo bản sao sâu `result = [show[:] for show in shows]` để bảo toàn lịch gốc.
3. Gán `count = len(result)` và `passes = 0`.
4. Lặp `i` từ `0` đến `count - 2` (nếu `count <= 1` thì không vào vòng lặp và trả về `(result, 0)`):
   - Đặt cờ `swapped = False`.
   - Tăng bộ đếm lượt: `passes += 1`.
   - Lặp `j` từ `0` đến `count - 2 - i` (vì sau mỗi lượt, `i` phần tử cuối đã về đúng vị trí):
     - Nếu `comes_before(result[j + 1], result[j], mode)` đúng:
       - Hoán đổi `result[j]` và `result[j + 1]`.
       - Gán `swapped = True`.
   - Nếu `not swapped`: thoát sớm (`break`) vì danh sách đã có thứ tự.
5. Trả về `(result, passes)`.

### Lưu đồ

```mermaid
flowchart TD
    A(["Bắt đầu: sort_shows(shows, mode)"]) --> B["Sao chép result từ shows; count = len(result), passes = 0, i = 0"]
    B --> C{"i < count - 1 ?"}
    C -- "Sai" --> K(["Trả về (result, passes)"])
    C -- "Đúng" --> D["swapped = False, passes = passes + 1, j = 0"]
    D --> E{"j < count - 1 - i ?"}
    E -- "Đúng" --> F{"comes_before(result[j+1], result[j], mode) ?"}
    F -- "Đúng" --> G["Đổi chỗ result[j] và result[j+1]; swapped = True"]
    F -- "Sai" --> H["j = j + 1"]
    G --> H
    H --> E
    E -- "Sai" --> I{"swapped == False ?"}
    I -- "Đúng (dừng sớm)" --> K
    I -- "Sai" --> J["i = i + 1"]
    J --> C
```

### Chạy tay xếp theo giờ (`mode = "gio"`) trên 5 suất mẫu

Dữ liệu ban đầu (ký hiệu `Mã(Giờ)`):

`[S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)]`

| Lượt (`i`) | So sánh từng cặp `j` | Hành động | Trạng thái list sau lượt | Cờ `swapped` |
|---|---|---|---|---|
| **Lượt 1** (`i = 0`, `j = 0..3`) | `j=0`: `S1(19:30)` vs `S2(09:15)`<br>`j=1`: `S1(19:30)` vs `S3(14:00)`<br>`j=2`: `S1(19:30)` vs `S4(10:45)`<br>`j=3`: `S1(19:30)` vs `S5(21:50)` | Đổi chỗ → `[S2, S1, S3, S4, S5]`<br>Đổi chỗ → `[S2, S3, S1, S4, S5]`<br>Đổi chỗ → `[S2, S3, S4, S1, S5]`<br>Giữ nguyên | `[S2(09:15), S3(14:00), S4(10:45), S1(19:30), S5(21:50)]` | `True` (tiếp tục) |
| **Lượt 2** (`i = 1`, `j = 0..2`) | `j=0`: `S2(09:15)` vs `S3(14:00)`<br>`j=1`: `S3(14:00)` vs `S4(10:45)`<br>`j=2`: `S3(14:00)` vs `S1(19:30)` | Giữ nguyên<br>Đổi chỗ → `[S2, S4, S3, S1, S5]`<br>Giữ nguyên | `[S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)]` | `True` (tiếp tục) |
| **Lượt 3** (`i = 2`, `j = 0..1`) | `j=0`: `S2(09:15)` vs `S4(10:45)`<br>`j=1`: `S4(10:45)` vs `S3(14:00)` | Giữ nguyên<br>Giữ nguyên | `[S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)]` | `False` (**dừng sớm**) |

Kết quả trả về: `[S2, S4, S3, S1, S5]`, số lượt `passes = 3`.

### Vì sao lượt cuối (Lượt 3) không đổi chỗ mà vẫn phải chạy?

Cuối lượt 2, danh sách tình cờ đã ở đúng thứ tự `[S2, S4, S3, S1, S5]`, **nhưng** ở lượt 2 vừa có một phép đổi chỗ (`S3` với `S4`) nên cờ `swapped` vẫn bằng `True`. Thuật toán chỉ quan sát từng cặp kề nhau cục bộ nên tại thời điểm đó chưa có bằng chứng rằng mọi cặp còn lại đều đã đúng thứ tự (ví dụ nếu phần tử đầu đang sai vị trí so với phần tử thứ hai thì cần lượt sau mới phát hiện). Vì vậy Bubble sort bắt buộc phải chạy thêm lượt 3 để quét kiểm chứng; chỉ khi cả lượt 3 đi qua mà **không xảy ra bất kỳ phép đổi chỗ nào** (`swapped == False`), thuật toán mới khẳng định được toàn bộ danh sách đã xếp xong và dừng sớm (tiết kiệm được lượt 4 so với Bubble sort không cờ).
