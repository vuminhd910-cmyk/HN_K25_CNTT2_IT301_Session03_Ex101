# PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG BẢNG XẾP HẠNG LIÊN QUÂN MOBILE

## 1. Input / Output và xử lý bẫy dữ liệu theo chức năng

Danh sách đầu vào `players` có dạng `[[ten, diem], ...]`, thứ tự xuất hiện trong danh sách thể hiện thứ tự đăng ký (chỉ số `idx` nhỏ hơn nghĩa là đăng ký trước).

### Chức năng 1 — Xem top k (`top_fast(players, k)`)
* **Trường hợp thường:**
  * Input: `players` không rỗng, `k` là số nguyên dương (`k >= 1`).
  * Output: Danh sách tối đa `k` phần tử `[ten, diem]` đã xếp theo `diem` giảm dần; nếu bằng `diem` thì giữ thứ tự đăng ký ban đầu.
* **Bẫy 1 (Bằng điểm):** Ví dụ `ShadowFox` (2350) đăng ký trước `KiraVN` (2350) -> `ShadowFox` đứng hạng 1, `KiraVN` đứng hạng 2.
* **Bẫy 2 (Danh sách rỗng hoặc `k > n`):**
  * Nếu `players` rỗng -> trả về `[]`.
  * Nếu `k > len(players)` -> trả về toàn bộ danh sách đã sắp xếp (tối đa `n` phần tử).
* **Bẫy 5 (`k` không hợp lệ):** Trong `main.py`, nếu `k` không phải số nguyên dương (ví dụ `0`, `-3`, `"abc"`) -> báo lỗi và yêu cầu nhập lại/quay lại menu an toàn.

### Chức năng 2 — Cập nhật điểm sau trận (`update_score(players, name, delta)`)
* **Trường hợp thường:**
  * Input: `players`, `name` (khớp không phân biệt hoa/thường), `delta` (số nguyên từ `-100` đến `100`).
  * Output: Điểm mới, hạng mới (`1..n`), cập nhật trực tiếp điểm trong `players` nhưng **giữ nguyên vị trí đăng ký** của người chơi trong `players`.
* **Bẫy 4 (Điểm không âm):** Nếu `diem_hien_tai + delta < 0` -> điểm mới là `0`.
* **Bẫy 5 (Nhập sai):**
  * Không tìm thấy tên người chơi -> thông báo không tìm thấy, không sửa dữ liệu.
  * `delta` không phải số nguyên hoặc nằm ngoài `[-100, 100]` -> thông báo lỗi, không sửa dữ liệu.

### Chức năng 3 — Tra cứu hạng (`rank_fast(players, name)`)
* **Trường hợp thường:**
  * Input: `players`, `name` (không phân biệt hoa/thường).
  * Output: Hạng `h` (`1` đến `n`), tổng số người `n`, và `diem` của người chơi.
* **Quy tắc tính hạng khi có người bằng điểm:**
  * Người chơi `A` xếp trước người chơi `B` nếu: `A.diem > B.diem`, hoặc (`A.diem == B.diem` và `A.reg_idx < B.reg_idx`).
  * Do đó, hạng `h` của người chơi `X` bằng `1 + số người xếp trước X`.
* **Bẫy 5 (Tên không có):** Trả về trạng thái không tìm thấy để `main.py` in thông báo lỗi phù hợp.

### Chức năng 4 — Đo so sánh hiệu năng
* Input: `n` thuộc `{500, 1000, 2000}`, sinh dữ liệu bằng `make_big_players(n)`.
* Output: Bảng thời gian thực thi (ms) của bản cũ (`rank_slow`) và bản mới (`rank_fast`), kèm hệ số tăng khi `n` gấp đôi.

### Chức năng 5 — Thoát
* Input: Chọn mục `5`.
* Output: In `Đã khóa bảng xếp hạng. GG!` và kết thúc vòng lặp chương trình.

---

## 2. Luồng chương trình (Mã giả)

```text
Hàm top_fast(players, k):
  Nếu players rỗng hoặc k <= 0:
    Trả về []
  Sắp xếp bản sao danh sách theo khóa (-diem, chi_so_dang_ky) bằng Timsort (ổn định)
  Trả về k phần tử đầu tiên

Hàm rank_fast(players, name):
  Tìm người chơi khớp tên (không phân biệt hoa/thường) -> lấy (target_score, target_idx)
  Nếu không tìm thấy:
    Trả về None
  Đếm ahead = số người có (diem > target_score) HOẶC (diem == target_score và idx < target_idx)
  Hạng h = ahead + 1
  Trả về (h, len(players), target_score)

Chương trình main():
  Khởi tạo players = make_players()
  Lặp vô hạn:
    In menu 1..5
    Đọc lựa chọn
    Nếu chọn 1: nhập k -> kiểm tra số nguyên dương -> gọi top_fast -> in kết quả
    Nếu chọn 2: nhập tên, delta -> kiểm tra delta trong [-100, 100] -> cập nhật điểm -> tính hạng -> in kết quả
    Nếu chọn 3: nhập tên -> gọi rank_fast -> in hạng hoặc báo lỗi
    Nếu chọn 4: với n trong [500, 1000, 2000] -> đo rank_slow và rank_fast -> in bảng
    Nếu chọn 5: in "Đã khóa bảng xếp hạng. GG!" -> thoát vòng lặp  