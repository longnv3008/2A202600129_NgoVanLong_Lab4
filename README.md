# 🧳 TravelBuddy AI Agent — Lab 4

Trợ lý du lịch thông minh xây dựng bằng **LangGraph** + **LangChain** + **GPT-4o-mini**.  
Agent tự động tra cứu chuyến bay, tìm khách sạn, và tính toán ngân sách trong một cuộc hội thoại.

---

## 📋 Thông tin sinh viên

| Thông tin | Chi tiết |
|---|---|
| **Họ và tên** | Ngô Văn Long |
| **MSSV** | 2A202600129 |
| **Môn học** | Xây dựng AI Agent |
| **Lab** | Lab 4 — Xây dựng AI Agent đầu tiên với LangGraph |

---

## 🗂️ Cấu trúc dự án

```
Day4_Lab/
├── agent.py            # LangGraph agent chính (graph, nodes, edges, chat loop)
├── tools.py            # 3 custom tools: search_flights, search_hotels, calculate_budget
├── system_prompt.txt   # System prompt định hình nhân cách và hành vi của Agent
├── test_results.md     # Kết quả chạy thực tế của 5 test cases
├── test_api.py         # Sanity check kết nối OpenAI API
├── test_tools.py       # Test độc lập từng tool
├── .gitignore          # Loại trừ .env và venv
└── README.md           # File này
```

---

## ⚙️ Cài đặt & Chạy

### 1. Clone repo

```bash
git clone https://github.com/longnv3008/2A202600129_NgoVanLong_Lab4.git
cd 2A202600129_NgoVanLong_Lab4
```

### 2. Tạo môi trường ảo & cài thư viện

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

pip install langchain langchain-openai langgraph python-dotenv
```

### 3. Cấu hình API Key

Tạo file `.env` tại thư mục gốc:

```
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxx
```

### 4. Chạy agent

```bash
python agent.py
```

---

## 🤖 Kiến trúc Agent

```
User Input
    │
    ▼
┌─────────┐     có tool call      ┌───────────┐
│  Agent  │ ───────────────────▶  │   Tools   │
│  Node   │ ◀───────────────────  │   Node    │
└─────────┘     kết quả tool      └───────────┘
    │
    │ không có tool call
    ▼
 Response
```

**Graph flow:** `START → agent → tools_condition → tools → agent → ... → END`

---

## 🛠️ Các Tools

### `search_flights(origin, destination)`
Tìm kiếm chuyến bay giữa 2 thành phố từ mock database.  
Hỗ trợ các tuyến: Hà Nội ↔ Đà Nẵng, Hà Nội ↔ Phú Quốc, Hà Nội ↔ HCM, HCM ↔ Đà Nẵng, HCM ↔ Phú Quốc.

### `search_hotels(city, max_price_per_night)`
Tìm khách sạn tại thành phố, lọc theo giá tối đa, sắp xếp theo rating.  
Hỗ trợ: Đà Nẵng, Phú Quốc, Hồ Chí Minh.

### `calculate_budget(total_budget, expenses)`
Tính ngân sách còn lại, hiển thị bảng chi tiết, cảnh báo nếu vượt ngân sách.

---

## 🧪 Test Cases

| Test | Kịch bản | Kết quả |
|---|---|---|
| Test 1 | Chào hỏi, chưa biết đi đâu | ✅ Hỏi thêm, không gọi tool |
| Test 2 | Tìm chuyến bay Hà Nội → Đà Nẵng | ✅ Gọi `search_flights`, liệt kê 4 chuyến |
| Test 3 | Tư vấn trọn gói Hà Nội → Phú Quốc 2 đêm 5 triệu | ✅ Gọi 3 tool liên tiếp, tổng hợp kế hoạch |
| Test 4 | "Tôi muốn đặt khách sạn" (thiếu thông tin) | ✅ Hỏi lại thành phố, không gọi tool |
| Test 5 | Yêu cầu giải bài tập lập trình | ✅ Từ chối lịch sự, redirect về du lịch |

---

## 📦 Thư viện sử dụng

| Thư viện | Mục đích |
|---|---|
| `langgraph` | Xây dựng agent graph (nodes, edges, state) |
| `langchain` | Framework LLM cốt lõi |
| `langchain-openai` | Kết nối GPT-4o-mini |
| `python-dotenv` | Quản lý API key từ file .env |
