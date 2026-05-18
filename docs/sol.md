# Báo cáo Bài tập lớn - INT3401E_03: Trí tuệ Nhân tạo

Github: https://github.com/KhoiTran05/AI-Pacman-Project1

Project lựa chọn: Project 1 (Q4): A* search

## Thành viên

| Mã sinh viên | Họ và tên | Phân công công việc | Đóng góp |
|---:|---|---|---:|
| 23021579 | Tô Quang Huy | Lập trình aStarSearch, so sánh admissible và non-admissible heuristic | 25% |
| 23021698 | Nguyễn Cảnh Toàn | Lập trình aStarSearch, so sánh admissible và non-admissible heuristic | 25% |
| 23021603 | Trần Lê Minh Khôi | Lập trình aStarSearch, so sánh các chiến lược tìm kiếm trong openMaze (Q4) | 25% |
| 23021574 | Nguyễn Đình Quốc Huy | Lập trình aStarSearch, so sánh các chiến lược tìm kiếm trong openMaze (Q4) | 25% |

## Yêu cầu
- So sánh các chiến lược tìm kiếm trong `openMaze` thuộc câu hỏi Q4.

## So sánh: Admissible Heuristic và Inadmissible Heuristic cho A* trong Pacman Maze

### Khái niệm
Cho $h^*(n)$ là đường đi tối ưu từ node $n$ đến đích. Một hàm ước lượng (heuristic) $h(n)$ là admissible khi: $0 \le h(n) \le h^*(n)$.

Thuật toán A* luôn cho đường đi tối ưu nếu $h(n)$ là admissible heuristic.

### Tiêu chí so sánh

| Tiêu chí | Admissible Heuristic | Inadmissible Heuristic |
|---|---|---|
| Tính tối ưu | Đảm bảo luôn tìm đường ngắn nhất. | Không đảm bảo; có thể ra đường vòng, cận tối ưu. |
| Hành vi tìm kiếm | Quét rộng nhiều hướng để không bỏ lỡ đường tốt hơn. | Chaỵ nhanh hơn nhưng không tối ưu. |
| Tốc độ | Chậm hơn ở maze lớn. | Nhanh hơn rõ rệt trên maze lớn. Vì heuristic inadmissible làm chênh lệch f(n) giữa hướng đúng và hướng lệch rất lớn. |
| Ứng dụng phù hợp | Khi cần đường đi ngắn nhất tuyệt đối. | Khi cần tốc độ hơn là chính xác tuyệt đối. |

### Ký hiệu
- $dx = |x_1 - x_2|$
- $dy = |y_1 - y_2|$
- $d = dx + dy$

Mỗi ô: `cost / nodes expanded`

## Kết quả so sánh heuristic (thử nghiệm trên các maze)

| Heuristic | Công thức $h(n)$ | smallMaze (cost / nodes) | mediumMaze (cost / nodes) | bigMaze (cost / nodes) | Tìm đường ngắn nhất? |
|---|---:|---:|---:|---:|---|
| Manhattan | $d$ | 19 / 53 | 68 / 221 | 210 / 549 | Có |
| Euclidean | $\sqrt{dx^2 + dy^2}$ | 19 / 56 | 68 / 226 | 210 / 557 | Có |
| Weighted Manhattan | $2d$ | 19 / 55 | 68 / 228 | 210 / 510 | Có (trong test) |
| Weighted Euclidean | $2\sqrt{dx^2 + dy^2}$ | 19 / 58 | 68 / 229 | 210 / 514 | Có (trong test) |
| Manhattan + Bias | $d + 10$ | 19 / 53 | 68 / 221 | 210 / 549 | Có (giống Manhattan) |
| Squared Manhattan | $d^2$ | 29 / 39 | 74 / 78 | 210 / 466 | Không |

