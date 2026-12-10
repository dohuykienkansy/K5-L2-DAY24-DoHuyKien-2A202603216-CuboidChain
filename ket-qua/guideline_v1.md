# Guideline Gán Nhãn Cuboid 3D · Phiên bản v1

- **Đơn vị:** `CaNhan-DoHuyKien-2A202603216` · Lớp `K5-L2` · Chủ sở hữu: Đỗ Huy Kiên (`Guideline owner`)
- **Phạm vi:** 5 lớp cố định `Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`; giữ đủ hộp trong bán kính ngang `r ≤ 50.0 m` để phục vụ QC 5 và đối chiếu Gold, đồng thời áp dụng **tiêu chuẩn siết chặt Đơn A** cho toàn bộ vật thể trong `r ≤ 30.0 m`.
- **Hệ trục VF (bản 22/11/2026):** `+x` sang trái, `+y` ra sau (phía trước = `−y`), `+z` hướng lên; đơn vị mét; mặt đường `z ≈ −1.7 m`; `yaw` từ `+x` ngược chiều kim đồng hồ (radian); cuboid dạng **Shape** thẳng đứng (`rx = ry = 0`).

## 1. Các quy tắc đo được (v1)

1. **`[R-DHK-01]` Che khuất (`occluded`):** Bật `occluded = 1` khi vật bị che khuất **≥ 15–20%** bề mặt hoặc khuyết trọn một cạnh thân trên LiDAR/camera; ngược lại `occluded = 0`.
2. **`[R-DHK-02]` Thưa điểm, hộp ma & điều kiện gán nhãn *(cập nhật theo `ĐX-01`)*:**
   - Vật thật trong `≤ 50.0 m` có **≥ 5 điểm LiDAR** (hoặc xác nhận rõ trên camera kèm `≥ 1` điểm) bắt buộc có hộp (`E5`: `≤ 30 m` là `nang`, `> 30–50 m` là `chinh`).
   - Loại bỏ bắt buộc (`E6`) khi xảy ra bất kỳ điều kiện nào: (a) tâm hộp nằm trong bán kính `r < 2.8 m` quanh gốc LiDAR (tự bắt thân xe ego — `R_EGO_GHOST`); (b) `< 5` điểm không xác nhận trên camera (`R_PTS`); (c) `≥ 85%` điểm nằm sát mặt đất `z ≤ z_ground + 0.20 m` hoặc bề dày đứng `z_span < 0.30 m` (`R_GROUND_GHOST`).
3. **`[R-DHK-03]` Hướng đầu xe (`yaw`):** Mũi tên `+x` chỉ về đầu vật thể, bắt buộc đối chiếu camera (đèn pha/kính lái vs cụm đèn hậu đỏ) cho **100% hộp ở cả hai dải `≤ 30 m` và `30–50 m`**. Sai số `≤ 30°`; lệch `(30°, 90°]` là `E1` `chinh` (kết hợp `R_YAW_PCA`); lệch `> 90°` là `E1` `nang`.
4. **`[R-DHK-04]` Đáy hộp chạm mặt đường *(cập nhật theo `ĐX-02`)*:** Bắt buộc kiểm góc Side và chạy cổng QC `R_DAY` trước khi chuyền lượt; dời nguyên hộp (giữ chuột trong lòng hộp, **không** chạm chấm đỏ ở góc để tránh làm hỏng `l/w/h`), đưa `|z_bottom − z_ground| ≤ 0.20 m` (mục tiêu Gold), ngưỡng cứng cổng QC `≤ 0.30 m` (`E2` `chinh`).
5. **`[R-DHK-05]` Kích thước chuẩn & ranh giới lớp *(cập nhật theo `ĐX-04` — Đơn A)*:**
   - **Trong phạm vi `r ≤ 30.0 m` (Đơn A):** siết dung sai quanh Bảng 4.3 còn **± 5%** cho `Car`, `Truck`, `Bus` và **± 10%** cho `Pedestrian`, `Cyclist`:
     - `Car`: `l 3.61–5.565`, `w 1.615–2.205`, `h 1.33–2.205 m`
     - `Truck`: `l 1.90–16.80`, `w 1.425–2.73`, `h 0.76–4.305 m`
     - `Bus`: `l 9.50–19.425`, `w 2.375–3.255`, `h 2.85–3.675 m`
     - `Cyclist`: `l 1.44–3.85`, `w 0.45–1.65`, `h 1.26–2.20 m` (người **đang ngồi lái** xe hai bánh)
     - `Pedestrian`: `l 0.27–0.99`, `w 0.27–0.99`, `h 0.81–2.145 m` (kể cả người **đang dắt** xe chân chạm đất)
   - **Dải `30.0 < r ≤ 50.0 m`:** giữ dung sai Bảng 4.3 **± 15%**.
   - *(Lưu ý tuân thủ quy trình CR: Đề xuất `ĐX-03` về nới biên dưới `w` của `Car` về `1.55 m` đang ở trạng thái `cho_duyet` nên **KHÔNG** áp dụng trong bản `v1`.)*
6. **`[R-DHK-06]` Tâm hộp, chống trùng lặp & Cổng QC Vòng 2:** Tâm ngang không lệch `> 0.30 m` (`E7`, hỗ trợ bởi `R_CENTER_SHIFT` cho `Car/Truck/Bus`); không trùng hộp `BEV-IoU > 0.30` (`E6`, `R_OVERLAP`). Mọi lượt ở Vòng 2 bắt buộc chạy `ket-qua/checks.py` trước khi chốt snapshot.

## 2. Changelog v0 → v1

| Mã đề xuất (`cr_form.csv`) | Trạng thái | Rule ID chịu tác động | Thay đổi đã áp dụng vào v1 | Ảnh hưởng tới `checks.py` & Vòng 2 |
|---|---|---|---|---|
| `ĐX-01` | `da_duyet` | `[R-DHK-02]` | Bổ sung tiêu chí loại trừ hộp ma tự bắt thân xe ego (`r < 2.8 m`) và hộp phẳng (`z_span < 0.30 m`) / trùng nền (`≥ 85%` điểm `≤ ground + 0.20 m`). | Cố định `R_EGO_GHOST` và `R_GROUND_GHOST` trong cổng QC vòng 2. |
| `ĐX-02` | `da_duyet` | `[R-DHK-04]` | Bắt buộc thao tác dời nguyên hộp (không kéo chấm góc) ở Side view và mục tiêu `|z_bottom − z_ground| ≤ 0.20 m` (cổng cứng `0.30 m`). | Bắt buộc qua cổng `R_DAY` trước khi chuyền mọi lượt Vòng 2; xử lý dứt điểm ca đồng thuận bỏ sót (`s02f38 #p12`). |
| `ĐX-04` | `da_duyet` | `[R-DHK-05]` | Áp dụng **Đơn đổi yêu cầu A**: siết dung sai kích thước trong `r ≤ 30.0 m` còn **± 5%** (`Car/Truck/Bus`) và **± 10%** (`Pedestrian/Cyclist`); giữ `± 15%` cho `30–50 m`. | Cập nhật ngưỡng `rule_size` (`R_SIZE`) trong `ket-qua/checks.py` theo cự ly `≤ 30 m` vs `30–50 m`. |
| `ĐX-03` | `cho_duyet` | `[R-DHK-05]` | **Không áp dụng** do chưa được duyệt; giữ nguyên biên `w` của `Car` theo Bảng 4.3 (`ĐX-04`). | Không thay đổi ngưỡng `w` trong `checks.py`. |
