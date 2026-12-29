"""Kiểm chứng số học chính xác các con số trong abstract CineCodeBench.

Nguồn duy nhất: abstract arXiv:2612.44383 (nộp 28/12/2026).
137 clip, 411 task, 16.923 check, 3 chế độ, 6 chiều, 7 frontier agent,
agent mạnh nhất 59,1 strict theo chiều, 2.772 verified run,
đồng thuận cross-judge/human 95,9%.

Repo này không tái lập benchmark gốc. Mọi mô hình đồ chơi đều ghi rõ
là đồ chơi. Số học dùng Fraction để không trôi số thực.
"""
from fractions import Fraction
import math

CLIPS = 137
TASKS = 411
CHECKS = 16_923
MODES = 3
DIMENSIONS = 6
AGENTS = 7
BEST_STRICT = Fraction(591, 10)          # 59,1 — thang điểm abstract không nêu
VERIFIED_RUNS = 2_772
AGREEMENT = Fraction(959, 1000)          # 95,9%


def tasks_per_clip() -> Fraction:
    return Fraction(TASKS, CLIPS)


def checks_per_task() -> Fraction:
    return Fraction(CHECKS, TASKS)


def checks_per_clip() -> Fraction:
    return Fraction(CHECKS, CLIPS)


def checks_per_mode_if_even() -> Fraction:
    """Chia đều theo 3 chế độ: nguyên đúng. Chia theo 6 chiều thì không."""
    return Fraction(CHECKS, MODES)


def checks_remainder(divisor: int) -> int:
    return CHECKS % divisor


def checks_per_task_dimension() -> Fraction:
    return Fraction(CHECKS, TASKS * DIMENSIONS)


def full_grid_runs() -> int:
    """Đồ chơi lưới đầy đủ: mỗi agent chạy mỗi task đúng một lượt."""
    return AGENTS * TASKS


def runs_per_agent() -> Fraction:
    return Fraction(VERIFIED_RUNS, AGENTS)


def grid_coverage() -> Fraction:
    """Tỉ lệ verified run trên lưới đầy đủ đồ chơi 7 x 411."""
    return Fraction(VERIFIED_RUNS, full_grid_runs())


def missing_per_agent() -> Fraction:
    return Fraction(TASKS) - runs_per_agent()


def best_agent_mean_bounds(scale_max: Fraction = Fraction(100)):
    """Chỉ biết agent mạnh nhất = 59,1. Trung bình 7 agent nằm trong
    [59,1/7 ; 59,1] nếu điểm không âm (đồ chơi thang 100 cho cận trên
    của khoảng cách tới trần, không cho cận dưới của trung bình)."""
    return (BEST_STRICT / AGENTS, BEST_STRICT)


def gap_to_ceiling(scale_max: Fraction = Fraction(100)) -> Fraction:
    return scale_max - BEST_STRICT


def dimension_sum_if_equal_weight() -> Fraction:
    """Đồ chơi 6 chiều trọng số bằng nhau: tổng điểm 6 chiều."""
    return BEST_STRICT * DIMENSIONS


def other_dimensions_mean_if_one_zero() -> Fraction:
    """Đồ chơi trọng số bằng nhau và một chiều bằng 0: trung bình
    5 chiều còn lại vẫn tương thích với 59,1."""
    return dimension_sum_if_equal_weight() / (DIMENSIONS - 1)


def implied_check_pass_rate(strict: float = 0.591) -> float:
    """Đồ chơi độc lập: strict theo chiều = p^(check mỗi task mỗi chiều).
    Giải p từ 59,1% cho thấy điểm continuous tương thích có thể cao hơn
    nhiều; abstract không nêu điểm continuous của agent mạnh nhất."""
    return strict ** (1.0 / float(checks_per_task_dimension()))


def smallest_agreement_fraction():
    """Phân số mẫu số nhỏ nhất làm tròn thành 95,9% ở 1 chữ số thập phân."""
    for n in range(1, 5000):
        for k in range(n + 1):
            if round(100.0 * k / n, 1) == 95.9:
                return k, n
    raise AssertionError("không tìm thấy")


def wilson(k: int, n: int, z: float = 1.96):
    """Khoảng Wilson 95% (đồ chơi độc lập) cho k/n, trả về phần trăm."""
    p = k / n
    d = 1.0 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (centre - half) * 100.0, (centre + half) * 100.0


def disagreement_share() -> Fraction:
    return 1 - AGREEMENT


def toy_disputed_checks() -> Fraction:
    """Đồ chơi áp 4,1% bất đồng lên toàn bộ 16.923 check."""
    return CHECKS * disagreement_share()


def toy_disputed_runs() -> Fraction:
    return VERIFIED_RUNS * disagreement_share()


def strict_rounding_interval():
    """59,1 làm tròn 1 chữ số: giá trị thật trong [59,05 ; 59,15)."""
    return (Fraction(5905, 100), Fraction(5915, 100))
