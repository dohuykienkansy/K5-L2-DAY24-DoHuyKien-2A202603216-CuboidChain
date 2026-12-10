# Guideline Gán Nhãn Cuboid 3D · Phiên bản v0

- **Đơn vị:** `CaNhan-DoHuyKien-2A202603216` · Lớp `K5-L2` · Chủ sở hữu: Đỗ Huy Kiên (`Guideline owner`)
- **Phạm vi:** 5 lớp cố định `Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`; bán kính ngang `r = hypot(x, y) ≤ 50.0 m`.
- **Hệ trục VF (bản 22/11/2026):** `+x` sang trái, `+y` ra sau (phía trước = `−y`), `+z` hướng lên; đơn vị mét; mặt đường `z ≈ −1.7 m`; `yaw` tính từ `+x` ngược chiều kim đồng hồ theo radian; cuboid dạng **Shape** thẳng đứng (`rx = ry = 0`).

## 1. Các quy tắc đo được (Rule IDs)

1. **`[R-DHK-01]` Che khuất (`occluded`):** Bật `occluded = 1` khi vật thể bị vật cản/bóng che khuất **≥ 15–20%** bề mặt nhìn thấy hoặc khuyết trọn một cạnh thân trên LiDAR/camera; ngược lại đặt `occluded = 0`.
2. **`[R-DHK-02]` Thưa điểm & điều kiện gán nhãn:** Vật thật trong bán kính `≤ 50.0 m` có **≥ 5 điểm LiDAR** thuộc thân vật (hoặc nhận dạng rõ trên ảnh camera kèm `≥ 1` điểm xác định vị trí) phải có hộp. Cụm `< 5` điểm không xác nhận được trên camera hoặc `≥ 85%` điểm nằm sát mặt đất (`z ≤ z_ground + 0.20 m`) không gán nhãn (xóa nếu pre-label tạo ra — `E6`).
3. **`[R-DHK-03]` Hướng đầu xe (`yaw`):** Trục `+x` của cuboid phải chỉ về đầu vật thể, bắt buộc đối chiếu ảnh camera (đèn pha/kính lái = đầu; cụm đèn hậu đỏ = đuôi). Sai số cho phép `≤ 30°`; lệch `(30°, 90°]` là `E1` mức `chinh`; lệch `> 90°` (ngược đầu) là `E1` mức `nang`.
4. **`[R-DHK-04]` Đáy hộp chạm mặt đường (`z_bottom = z − h/2`):** Đáy cuboid phải chạm mặt đường cục bộ tại vị trí bánh xe/chân vật thể, dung sai `|z_bottom − z_ground| ≤ 0.30 m` (mục tiêu chuẩn Gold `≤ 0.20 m`). Vượt `0.30 m` là `E2` mức `chinh`; chỉnh bằng cách dời nguyên hộp ở góc Side, giữ nguyên `h`.
5. **`[R-DHK-05]` Kích thước chuẩn & ranh giới lớp (Bảng 4.3 ± 15%):** Kích thước `(l, w, h)` phải nằm trong dải chuẩn ± 15%:
   - `Car`: `l 3.8–5.3`, `w 1.7–2.1`, `h 1.4–2.1 m` (sedan, hatchback, SUV, MPV, bán tải cabin liền không thùng rời).
   - `Truck`: `l 2.0–16.0`, `w 1.5–2.6`, `h 0.8–4.1 m` (xe tải/van chở hàng có thùng hở hoặc thùng kín tách rời cabin).
   - `Bus`: `l 10.0–18.5`, `w 2.5–3.1`, `h 3.0–3.5 m` (xe khách/xe buýt thân liền dài `≥ 9.0 m`).
   - `Cyclist`: `l 1.6–3.5`, `w 0.5–1.5`, `h 1.4–2.0 m` (người **đang ngồi điều khiển** xe đạp/xe máy, gồm cả người và xe).
   - `Pedestrian`: `l 0.3–0.9`, `w 0.3–0.9`, `h 0.9–1.95 m` (người đi bộ, kể cả người **đang dắt** xe có chân chạm đất).
6. **`[R-DHK-06]` Tâm hộp & chống trùng lặp:** Tâm ngang `(x, y)` không lệch quá `0.30 m` so với tâm hình học cụm điểm thân vật (`E7`). Không tồn tại 2 hộp cùng gán cho một vật với `BEV-IoU > 0.30` (`E6`).

## 2. Bảng mã lỗi chốt (E1–E8)

| Mã | Tên lỗi | Tiêu chí nhận ra đo được | Mức mặc định |
|---|---|---|---|
| `E1` | Sai hướng | Yaw lệch `> 90°` = ngược đầu (`nang`); lệch `(30°, 90°]` = lệch hướng (`chinh`) | `nang` / `chinh` |
| `E2` | Sai đáy z | `|z_bottom − z_ground| > 0.30 m` (hộp lơ lửng hoặc chìm nền) | `chinh` |
| `E3` | Sai kích thước | `l`, `w` hoặc `h` lệch `> 15%` so với vật hoặc ngoài khoảng Bảng 4.3 ± 15% | `chinh` |
| `E4` | Sai lớp | Nhầm `Car/Truck`, `Bus/Truck` (`chinh`); nhầm `Pedestrian ↔ Cyclist` (`nang`) | `nang` / `chinh` |
| `E5` | Thiếu vật | Vật đủ điều kiện trong `50.0 m` chưa có hộp (`≤ 30.0 m`: `nang`; `> 30–50 m`: `chinh`) | `nang` / `chinh` |
| `E6` | Hộp ma | Hộp không có vật thật (`< 5` điểm, trùng nền/cây/tường, hoặc hộp trùng `IoU > 0.30`) | `chinh` |
| `E7` | Lệch tâm | Mắt thường lệch `> 0.30 m` so với cụm điểm; chấm Gold: `BEV-IoU ∈ [0.50, 0.70)` | `chinh` |
| `E8` | Sai `occluded` | Bật/tắt `occluded` sai so với ngưỡng che khuất `15–20%` | `nhe` |
