# TEAM · Day 24

- Mã nhóm: `CaNhan-DoHuyKien-2A202603216` (Làm cá nhân theo xác nhận trên lớp)
- Lớp: `K5-L2`
- Học viên: Đỗ Huy Kiên (`2A202603216`)

> **Ghi chú chế độ Cá nhân:** Đã được Coach xác nhận trên lớp cho phép thực hiện độc lập trên bộ **10 frame Day 13** của mã số `2A202603216` (`s01f01 s01f31 s02f10 s02f38 s03f07 s03f48 s04f25 s04f50 s05f13 s05f42`). Để đảm bảo nguyên tắc kiểm chéo độc lập của dây chuyền 3 lượt, 3 lượt được tách biệt hoàn toàn theo thời gian, góc nhìn và bộ bí danh vai trò (`Kien_T`: Tác giả; `Kien_K1`: Kiểm hình học 4-view; `Kien_K2`: Kiểm camera & rà lỗi K1). Ở Vòng 2, `Kien_K1` và `Kien_K2` đổi vị trí cho nhau đúng quy định `schedule_r2.csv`.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 (10 frame Day 13) | `Kien_T` | `Kien_K1` | `Kien_K2` | `Kien_K2` | `Kien_K1` |

| Trách nhiệm | Thành viên (Vai phụ trách) |
| --- | --- |
| Guideline và mã lỗi | Đỗ Huy Kiên (`Guideline owner`) |
| Gom audit và snapshot | Đỗ Huy Kiên (`Audit lead`) |
| Sprint script | Đỗ Huy Kiên (`Script lead`) |
| Nghiệm thu QC 5 | Đỗ Huy Kiên (`QA lead`) |

## Tự đánh giá ngắn theo từng vai (vòng 1 → vòng 2)

- **`Kien_T` (Tác giả):** Sửa pre-label PointPillars Day 14 thành nhãn v0 trên 10 frame; ở vòng 2 áp dụng bắt buộc cổng QC `checks.py` và kiểm góc Side/Top trước khi chốt để giảm lỗi `E2` (sai đáy) và `E3` (sai kích thước theo Đơn A).
- **`Kien_K1` (Kiểm vòng 1 · Lượt 2 / Vòng 2 · Lượt 3):** Soi lỗi hình học 4-view (`E2`, `E3`, `E6`, `E7`) ở vòng 1; sang vòng 2 đổi sang vai kiểm cuối (`K2`), kiểm kỹ góc nhìn Side và đối chiếu tâm để không gây thêm lỗi kích thước/tâm khi chỉnh.
- **`Kien_K2` (Kiểm vòng 1 · Lượt 3 / Vòng 2 · Lượt 2):** Soi hướng đầu xe qua camera (`E1`), ranh giới lớp (`E4`), `occluded` (`E8`) và bắt lỗi K1 gây thêm; sang vòng 2 đảm nhiệm kiểm lượt 2 (`K1`) ngay sau cổng QC của tác giả.

*(Chi tiết số liệu đối chiếu hai vòng, mục tiêu và tỷ lệ đạt mục tiêu trình bày đầy đủ trong `member_report_v0.md` và `member_report_v1.md`.)*
