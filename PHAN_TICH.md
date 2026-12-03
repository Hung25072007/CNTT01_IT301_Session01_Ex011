
# PHÂN TÍCH BÀI TOÁN ĐỌC SỐ TIỀN

## 1. Phân tích Input/Output

### 1.1. Hàm digits_value(digits)

- Input: Chuỗi ký tự chứa các chữ số.
- Output: Số nguyên tương ứng nếu hợp lệ, ngược lại trả về None.
- Ví dụ:
  - "2024" → 2024
  - "007" → 7
  - "7" → 7
  - "" → None
  - "12a" → None

### 1.2. Hàm parse_amount(text)

- Input: Chuỗi số tiền.
- Output: Số nguyên nếu hợp lệ, ngược lại trả về None.
- Ví dụ:
  - "50000" → 50000
  - "1.234.567đ" → 1234567
  - "20.000 đ" → 20000
  - "0" → 0
  - "1.23.456" → None
  - "1234.567" → None
  - ".500" → None
  - "1.000." → None
  - "12a" → None
  - "-5.000" → None
  - "5,000" → None
  - "đ" → None
  - "" → None

### 1.3. Hàm total_amounts(texts)

- Input: Danh sách các chuỗi số tiền.
- Output: Tuple gồm tổng tiền hợp lệ và số dòng không hợp lệ.
- Ví dụ:
  - ["120.000đ", "85.500", "abc", "1.000.000đ"]
  - Kết quả: (1205500, 1)
  - [] → (0, 0)

## 2. Phân tích đệ quy

### 2.1. Hàm digits_value

**Trường hợp cơ sở:**
- Chuỗi rỗng trả về None.
- Chuỗi một chữ số trả về vị trí của chữ số trong DIGITS.
- Nếu ký tự không hợp lệ thì trả về None.

**Phần ghép:**

Giá trị chuỗi bằng:

Giá trị chuỗi bỏ chữ số cuối × 10 + chữ số cuối.

**Tiến về cơ sở:**

Mỗi lần gọi bỏ đi một chữ số cuối nên chuỗi ngắn dần.

### 2.2. Hàm total_amounts

**Trường hợp cơ sở:**

Khi vị trí bằng độ dài danh sách, trả về (0, 0).

**Phần ghép:**

- Nếu dòng hợp lệ: cộng số tiền vào tổng.
- Nếu dòng không hợp lệ: tăng số dòng lỗi lên 1.

**Tiến về cơ sở:**

Mỗi lần gọi tăng vị trí lên 1, đến cuối danh sách thì dừng.

## 3. Chạy tay digits_value("305")

| Lời gọi | Kết quả |
|---|---|
| digits_value("5") | 5 |
| digits_value("30") | 30 |
| digits_value("305") | 305 |

Quá trình ghép:

- "5" → 5
- "30" → 3 × 10 + 0 = 30
- "305" → 30 × 10 + 5 = 305

**Khi gặp ký tự lạ:**

Ví dụ digits_value("30a"):

- "a" không thuộc DIGITS nên trả về None.
- Tầng "30a" nhận None và trả về None.
- Các tầng phía trên tiếp tục nhận None.
- Kết quả cuối cùng là None.

## 4. Thứ tự xử lý parse_amount

1. Bỏ khoảng trắng hai đầu bằng strip().
2. Kiểm tra chuỗi rỗng.
3. Nếu cuối chuỗi có chữ đ thì bỏ chữ đ và khoảng trắng trước nó.
4. Kiểm tra chuỗi rỗng lần nữa.
5. Tách chuỗi theo dấu chấm.
6. Kiểm tra nhóm đầu có 1-3 chữ số, các nhóm sau có đúng 3 chữ số.
7. Kiểm tra từng ký tự phải thuộc DIGITS.
8. Ghép các nhóm thành chuỗi chữ số.
9. Gọi digits_value() để chuyển thành số nguyên.

Cần bỏ khoảng trắng và chữ đ trước khi kiểm tra nhóm để không nhầm chúng là ký tự của số tiền.

## 5. So sánh cách chia đệ quy

**Cách 1: Bỏ chữ số cuối**

- Đọc phần còn lại trước.
- Nhân kết quả với 10 rồi cộng chữ số cuối.
- Không cần thêm thông tin.
- Công thức: f(s) = f(s[:-1]) × 10 + chữ số cuối.

**Cách 2: Bỏ chữ số đầu**

- Đọc phần còn lại trước.
- Phải biết vị trí hàng của chữ số đầu.
- Cần thêm độ dài chuỗi hoặc số mũ của 10.
- Công thức: f(s) = chữ số đầu × 10^(độ dài - 1) + f(phần còn lại).

Cách bỏ chữ số cuối đơn giản hơn và phù hợp với bài này.

## 6. Bộ dữ liệu kiểm thử

| Input | Kết quả mong đợi | Kết quả chạy thật |
|---|---:|---:|
| "50000" | 50000 | 50000 |
| "1.234.567đ" | 1234567 | 1234567 |
| " 20.000 đ " | 20000 | 20000 |
| "0" | 0 | 0 |
| "1.23.456" | None | None |
| "12a" | None | None |
| "" | None | None |
| ".500" | None | None |
| "1.000." | None | None |
| "5,000" | None | None |
| "1234.567" | None | None |

Danh sách kiểm thử tổng:

Input:
["120.000đ", "85.500", "abc", "1.000.000đ"]

Kết quả mong đợi: (1205500, 1)

Kết quả chạy thật: (1205500, 1)

## 7. Độ phức tạp

Gọi d là số chữ số và n là số dòng.

- digits_value: O(d), vì mỗi lần gọi xử lý một chữ số.
- parse_amount: O(d), vì kiểm tra và ghép các chữ số theo số ký tự đầu vào.
- total_amounts: O(n × d), vì xử lý n dòng, mỗi dòng có tối đa d chữ số.

## 8. Kết luận

Chương trình sử dụng đệ quy để chuyển chuỗi chữ số thành số nguyên và tính tổng tiền.

Các chuỗi hợp lệ được cộng vào tổng, chuỗi không hợp lệ được đếm riêng. Chương trình xử lý được các trường hợp biên và không làm dừng toàn bộ quá trình khi gặp dữ liệu sai.
