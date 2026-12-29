"""In các bảng kiểm chứng số học từ abstract CineCodeBench."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from cinecode_lab.core import (  # noqa: E402
    best_agent_mean_bounds,
    checks_per_clip,
    checks_per_mode_if_even,
    checks_per_task,
    checks_per_task_dimension,
    dimension_sum_if_equal_weight,
    gap_to_ceiling,
    grid_coverage,
    implied_check_pass_rate,
    missing_per_agent,
    other_dimensions_mean_if_one_zero,
    runs_per_agent,
    smallest_agreement_fraction,
    toy_disputed_checks,
    toy_disputed_runs,
    wilson,
)


def main() -> None:
    print("== Cấu trúc benchmark ==")
    print(f"task/clip            : 411/137 = 3 đúng")
    print(f"check/task           : {checks_per_task()} ~ {float(checks_per_task()):.4f}")
    print(f"check/clip           : {checks_per_clip()} ~ {float(checks_per_clip()):.4f}")
    print(f"check/chế độ (đều)   : {checks_per_mode_if_even()} nguyên; "
          f"check/chiều dư 3, ô chế độ x chiều dư 3")
    print(f"check/task/chiều     : ~{float(checks_per_task_dimension()):.4f}")

    print("\n== Lưới run (đồ chơi mỗi agent x mỗi task một lượt) ==")
    print(f"run/agent            : {runs_per_agent()} đúng, thiếu {missing_per_agent()} task/agent")
    cov = grid_coverage()
    print(f"bao phủ lưới 7x411   : {cov} ~ {float(cov) * 100:.2f}%")
    print("396 = 132 clip x 3 chế độ: tương thích thiếu đúng 5 clip/agent")

    print("\n== Điểm 59,1 của agent mạnh nhất ==")
    lo, hi = best_agent_mean_bounds()
    print(f"trung bình 7 agent   : trong [{float(lo):.2f} ; {float(hi):.1f}] (điểm không âm)")
    print(f"thang 100 đồ chơi    : còn cách trần {float(gap_to_ceiling()):.1f} điểm")
    print(f"6 chiều đều đồ chơi  : tổng {float(dimension_sum_if_equal_weight()):.1f}; "
          f"một chiều 0 thì 5 chiều còn lại trung bình "
          f"{float(other_dimensions_mean_if_one_zero()):.2f}")
    print(f"đồ chơi độc lập      : strict 59,1% tương thích tỉ lệ pass check "
          f"~{implied_check_pass_rate() * 100:.2f}%")

    print("\n== Đồng thuận 95,9% không mẫu số ==")
    k, n = smallest_agreement_fraction()
    print(f"mẫu số nhỏ nhất      : {k}/{n} = {100.0 * k / n:.3f}%")
    for kk, nn in [(47, 49), (959, 1000)]:
        lo_w, hi_w = wilson(kk, nn)
        print(f"Wilson đồ chơi {kk}/{nn} : [{lo_w:.2f} ; {hi_w:.2f}]%")
    print(f"bất đồng 4,1% đồ chơi: ~{float(toy_disputed_checks()):.1f} check / "
          f"~{float(toy_disputed_runs()):.1f} run nếu áp lên toàn bộ")


if __name__ == "__main__":
    main()
