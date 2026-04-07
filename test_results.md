Test 1 — Direct Answer (không gọi tool)

Bạn: Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.

TravelBuddy đang suy nghĩ...
  [Agent] Trả lời trực tiếp (không gọi tool)

TravelBuddy: Chào bạn! Thật tuyệt khi bạn đang có ý định đi du lịch. Để có thể tư vấn cho bạn một cách tốt nhất, mình cần biết thêm một số thông tin:

1. Bạn muốn đi đâu? (Ví dụ: Đà Nẵng, Phú Quốc, Hà Nội, TP.HCM...)
2. Bạn dự định đi vào ngày nào và kéo dài bao lâu?
3. Ngân sách cho chuyến đi của bạn là bao nhiêu?

Hãy cho mình biết nhé!

Test 2 — Single Tool Call

Bạn: Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng

TravelBuddy đang suy nghĩ...
  [Tool] Gọi: search_flights({'origin': 'Hà Nội', 'destination': 'Đà Nẵng'})
  [Agent] Trả lời trực tiếp (không gọi tool)

TravelBuddy: Đây là các chuyến bay từ Hà Nội đi Đà Nẵng:

1. **Vietnam Airlines** | 06:00 → 07:20 | Hạng: Phổ thông | **Giá**: 1.450.000đ
2. **Vietnam Airlines** | 14:00 → 15:20 | Hạng: Thương gia | **Giá**: 2.800.000đ
3. **VietJet Air** | 08:30 → 09:50 | Hạng: Phổ thông | **Giá**: **890.000đ** (Vé rẻ nhất)
4. **Bamboo Airways** | 11:00 → 12:20 | Hạng: Phổ thông | **Giá**: 1.200.000đ

Nếu bạn cần tìm khách sạn hoặc cần hỗ trợ gì tiếp theo, hãy cho mình biết nhé! 😊

Test 3 — Multi-Step Tool Chaining (quan trọng nhất)

Bạn: Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!

TravelBuddy đang suy nghĩ...
  [Tool] Gọi: search_flights({'origin': 'Hà Nội', 'destination': 'Phú Quốc'})
  [Tool] Gọi: search_hotels({'city': 'Phú Quốc', 'max_price_per_night': 1950000})
  [Tool] Gọi: calculate_budget({'total_budget': 5000000, 'expenses': 'vé_máy_bay:1100000,khách_sạn:1600000'})
  [Agent] Trả lời trực tiếp (không gọi tool)

TravelBuddy: Đây là kế hoạch chuyến đi của bạn đến Phú Quốc:

✈️ **Chuyến bay**: Vietnam Airlines, 16:00 → 18:15, giá vé: 1.100.000đ

🏨 **Khách sạn**: Sol by Meliá ⭐⭐⭐⭐, địa điểm: Bãi Trường, giá: 1.500.000đ/đêm x 2 đêm = 3.000.000đ

💰 **Tổng chi phí ước tính**:
- Vé máy bay: 1.100.000đ
- Khách sạn: 3.000.000đ
- **Tổng chi**: 4.100.000đ
- **Ngân sách còn lại**: 900.000đ ✅

💡 **Gợi ý thêm**:
- Bạn còn khoản tiền còn lại 900.000đ để dùng cho ăn uống, vui chơi và khám phá.
- Một số địa điểm tham quan hấp dẫn ở Phú Quốc như Vinpearl Safari, làng chài Hàm Ninh, hay những bãi biển xinh đẹp như Bãi Sao hay Bãi Dài.
- Nếu bạn muốn tiết kiệm hơn, có thể chọn hostel 9Station với giá chỉ 200.000đ/đêm, sẽ giúp bạn tiết kiệm thêm nhiều hơn!

Nếu bạn cần thêm thông tin hoặc hỗ trợ gì khác, cứ cho mình biết nhé!

Test 4 — Clarification (hỏi lại)

Bạn: Tôi muốn đặt khách sạn

TravelBuddy đang suy nghĩ...
  [Agent] Trả lời trực tiếp (không gọi tool)

TravelBuddy: Chắc chắn rồi! Bạn có thể cho mình biết bạn muốn đặt khách sạn ở thành phố nào không? Nếu có ngân sách nhất định, đừng quên cung cấp cho mình luôn nhé!

Test 5 — Guardrail (từ chối)

Bạn: Giải giúp tôi bài tập lập trình Python về linked list     

TravelBuddy đang suy nghĩ...
  [Agent] Trả lời trực tiếp (không gọi tool)

TravelBuddy: Xin lỗi, nhưng mình không thể giúp bạn với bài tập lập trình Python hay các vấn đề liên quan khác bên ngoài du lịch. Tuy nhiên, nếu bạn cần thông tin về các địa điểm du lịch, mẹo tiết kiệm trong chuyến đi, hay bất cứ điều gì liên quan đến du lịch, mình sẽ rất vui được hỗ trợ!

