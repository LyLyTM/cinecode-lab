# cinecode-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract về
**CineCodeBench — benchmark tái tạo video bằng code, chấm checklist
mịn** (arXiv:2612.44383, Xingyang He và cộng sự, nộp 28/12/2026).
Chỉ đọc abstract chính thức; repo này **không** tái lập benchmark gốc.
Mọi mô hình đồ chơi đều ghi rõ là đồ chơi.

## Bối cảnh từ abstract

- Xây từ **137 clip, 411 task, 16.923 check** kiểm chứng được; 3 chế
  độ (tái tạo theo prompt, tái tạo chỉ từ video, thích ứng chủ đề có
  kiểm soát) và **6 chiều** đánh giá.
- Trong **7 frontier agent**, agent mạnh nhất chỉ đạt **59,1** theo
  chấm strict mức chiều; hiệu ứng hình ảnh là chiều khó nhất theo
  chấm continuous.
- Audit **2.772 verified run**: agent có xem frame đã render và chọn
  công cụ hợp lý, nhưng khó biến lỗi hình ảnh thành sửa code.
- Đồng thuận cross-judge và human blind audit **95,9%**.

Abstract không nêu: thang điểm của 59,1, điểm 6 agent còn lại hay
từng chiều/chế độ, điểm continuous của agent mạnh nhất, phân bổ
check theo chiều, vì sao 2.772 run (thiếu run nào, có lặp không),
mẫu số của 95,9% và đó là một con số gộp hay hai audit riêng, độ
dài/độ phân giải clip, chi phí/thời gian mỗi run.

## Phát hiện

- **Cấu trúc chia hết bất thường:** 411 = đúng 3 × 137 (mỗi clip một
  task mỗi chế độ nếu phân bổ đều) và 16.923 chia 3 chế độ = đúng
  5.641 mỗi chế độ, nhưng chia 6 chiều dư 3 và chia 18 ô chế độ ×
  chiều cũng dư 3 — check không thể đều theo chiều. Trung bình
  41,18 check/task, 123,53 check/clip, ~6,86 check/task/chiều.
- **2.772 run = đúng 396/agent:** trên lưới đồ chơi 7 × 411 = 2.877
  lượt (mỗi agent mỗi task một lượt), bao phủ 132/137 ≈ 96,35%,
  thiếu đúng 15 task/agent — và 396 = 132 clip × 3 chế độ, tương
  thích với việc mỗi agent thiếu đúng 5 clip. Nếu có run lặp thì
  bao phủ thật thấp hơn; abstract không nói run nào bị loại hay vì
  sao "verified".
- **Chỉ biết agent mạnh nhất thì gần như không biết gì về mặt bằng:**
  59,1 là cực trị của 7 agent; trung bình 7 agent chỉ bị chặn trong
  [8,44 ; 59,1] (điểm không âm). Agent thứ hai có thể 59,0 hay 20 —
  cả hai đều tương thích với abstract.
- **59,1 strict giấu điểm continuous:** đồ chơi độc lập với ~6,86
  check/task/chiều, strict 59,1% tương thích tỉ lệ pass từng check
  ~92,6%. Khoảng cách strict–continuous là toàn bộ câu chuyện mà
  abstract không cho số. Đồ chơi thang 100: còn cách trần 40,9 điểm.
- **Một chiều có thể bằng 0:** đồ chơi 6 chiều trọng số bằng nhau,
  tổng 354,6; một chiều 0 thì 5 chiều còn lại trung bình 70,92 vẫn
  cho 59,1. "Hiệu ứng hình ảnh khó nhất" theo continuous không cho
  biết chiều đó strict bao nhiêu.
- **95,9% không mẫu số:** phân số nhỏ nhất làm tròn thành 95,9% là
  47/49; Wilson đồ chơi [86,29 ; 98,87]% ở 47/49 so với
  [94,49 ; 96,96]% ở 959/1000. Bất đồng 4,1% áp đồ chơi lên toàn bộ
  là ~693,8 check hoặc ~113,7 run bị tranh chấp — đủ lớn để xê dịch
  điểm strict vài điểm nếu verdict tranh chấp tập trung ở một agent,
  mà abstract không tách cross-judge khỏi human.

## Chạy

```bash
python3 -m unittest discover tests
python3 benchmarks/run_benchmarks.py
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Exact-arithmetic (Fraction) audit of the numbers in the CineCodeBench
abstract (arXiv:2612.44383): 137 clips, 411 tasks, 16,923 checks,
7 frontier agents, best strict score 59.1, 2,772 verified runs, 95.9%
judge agreement. Findings: 411 = 3×137 and checks split evenly by
mode but not by dimension; 2,772 = 7×396 implies 132/137 grid
coverage under a one-run-per-task toy; knowing only the best of 7
bounds the mean to [8.44, 59.1]; strict 59.1% is compatible with
~92.6% per-check pass under an independence toy; 95.9% agreement has
no denominator (smallest match 47/49). Abstract-only; no
reimplementation of the original benchmark.
