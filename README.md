<p align="center">
  <strong> Clean SEO</strong><br>
  <em>AI-Powered HTML SEO Optimizer</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/AI-Google%20Gemini-red?logo=google&logoColor=white" alt="Gemini">
  <img src="https://img.shields.io/badge/UI-CustomTkinter-green" alt="CustomTkinter">
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="License">
</p>

---

## Giới thiệu

**Clean SEO** là ứng dụng desktop sử dụng AI (Google Gemini) để tự động tối ưu SEO cho file HTML. Chỉ cần chọn file, nhập từ khóa và bấm **Run SEO Magic** — app sẽ tự động:

- Viết lại **Title** chuẩn SEO (dưới 60 ký tự, keyword ở đầu, brand ở cuối)
- Tạo **Meta Description** hấp dẫn (150-160 ký tự, tối ưu CTR)
- Tối ưu **H1** và đề xuất **H2** headings chứa keyword tự nhiên
- Tạo **Alt text** mô tả cho tất cả hình ảnh
- Thêm **Open Graph tags** cho social sharing (Facebook, Twitter...)

File HTML gốc được giữ nguyên, kết quả lưu thành file `_seo_optimized.html`.

---

## Giao diện

Giao diện hiện đại, dễ sử dụng với CustomTkinter:

- **Sidebar**: Điều hướng giữa Dashboard, History, Templates, Settings
- **File Card**: Hiển thị thông tin file đã chọn
- **Input Cards**: Nhập Target Keyword, Brand Name, Location
- **Log Panel**: Theo dõi tiến trình real-time với progress bar
- **Status Bar**: Trạng thái hệ thống + nút Run SEO Magic

---

## Cài đặt

### Yêu cầu hệ thống

- **Python** 3.9 trở lên
- **Google Gemini API Key** — [Lấy miễn phí tại đây](https://aistudio.google.com/app/apikey)

### Bước 1: Clone repository

```bash
git clone https://github.com/congquan92/SEO-naturalization-tools.git
cd SEO-naturalization-tools
```

### Bước 2: Cài đặt thư viện

```bash
pip install -r requirements.txt
```

### Bước 3: Chạy ứng dụng

```bash
python main.py
```

---

## Hướng dẫn sử dụng

### 1. Cấu hình API Key

Khi mở app lần đầu, vào trang **Settings** (⚙️ ở sidebar):

1. Nhập **Google Gemini API Key** vào ô input
2. Bấm **Save Key**
3. Thông báo "✓ API key saved successfully!" xuất hiện → hoàn tất

> API Key được lưu cục bộ tại `~/.cleanseo/config.json`, không bao giờ bị gửi đi nơi khác ngoài Google Gemini API.

### 2. Tối ưu SEO cho file HTML

Quay lại trang **Dashboard** (📊):

1. **Chọn file HTML**: Bấm **Change File** → chọn file `.html` cần tối ưu
2. **Nhập thông tin**:
    - **Target Keyword**: Từ khóa chính (VD: `giày da vegan`)
    - **Brand Name**: Tên thương hiệu (VD: `SoleCraft`)
    - **Target Location**: Khu vực mục tiêu (VD: `Hồ Chí Minh`) _(tùy chọn)_
3. **Advanced Configuration** _(tùy chọn)_: Mở rộng để nhập Target Audience
4. **Bấm** `✦ Run SEO Magic`

### 3. Theo dõi tiến trình

Log Panel sẽ hiển thị real-time từng bước:

```
[15:30:01]    Reading HTML file...
[15:30:01]    File: index.html (24.0KB)
[15:30:01]    Images found: 5
[15:30:01]    Extracting page content for AI analysis...
[15:30:02]    Calling Gemini AI for SEO suggestions...
[15:30:04]    ✓ AI response received
[15:30:04]    Injecting SEO optimizations into HTML...
[15:30:04]    ✓ Updated <title> to: Giày Da Vegan Cao Cấp | SoleCraft
[15:30:04]    ✓ Updated meta description (156 chars)
[15:30:04]    ✓ Updated H1
[15:30:04]    ✓ Updated 3 H2 headings
[15:30:04]    ✓ Updated alt text on 5/5 images
[15:30:04]    ✓ Set 2 Open Graph tags
[15:30:04]    Saving optimized file...
[15:30:04]   SEO optimization complete!
```

### 4. Kiểm tra kết quả

File output được lưu cùng thư mục với file gốc:

```
your-project/
├── index.html                  ← File gốc (không bị thay đổi)
└── index_seo_optimized.html    ← File đã tối ưu SEO
```

---

## Cấu trúc dự án

```
SEO-naturalization-tools/
│
├── main.py                     # Entry point
├── requirements.txt            # Dependencies
│
├── core/                       #  Business Logic Layer
│   ├── engine.py               # SEOEngine - orchestrator chính
│   ├── parser.py               # HTMLParser - đọc/ghi HTML (BeautifulSoup)
│   └── prompt.py               # PromptBuilder - tạo prompt AI + parse JSON
│
├── ui/                         #  Presentation Layer (CustomTkinter)
│   ├── app.py                  # Main window + page routing
│   ├── components/             # Reusable widgets
│   │   ├── sidebar.py          # Sidebar navigation
│   │   ├── file_card.py        # File selector card
│   │   ├── input_card.py       # Labeled text entry
│   │   └── log_panel.py        # Real-time log + progress bar
│   └── pages/                  # Page views
│       ├── dashboard.py        # Trang chính "New Optimization"
│       ├── settings.py         # Cấu hình API Key
│       ├── history.py          # Lịch sử tối ưu
│       └── templates.py        # Templates cấu hình
│
├── utils/                      #  Shared Utilities
│   ├── config.py               # Quản lý config (JSON)
│   └── logger.py               # Logger với callback cho UI
│
└── test/                       #  Test Suite (pytest)
    ├── conftest.py             # Shared fixtures
    ├── test_prompt.py          # Test PromptBuilder
    ├── test_parser.py          # Test HTMLParser
    ├── test_engine.py          # Test SEOEngine (mocked AI)
    ├── test_config.py          # Test Config manager
    └── test_logger.py          # Test Logger
```

---

## Chạy Test

```bash
# Chạy toàn bộ test suite
python -m pytest test/ -v

# Chạy test cho một module cụ thể
python -m pytest test/test_parser.py -v

# Chạy với coverage report
python -m pytest test/ --cov=core --cov=utils --cov-report=term-missing
```

**Kết quả hiện tại: 66/66 tests PASSED**

---

## Công nghệ sử dụng

| Thành phần          | Công nghệ                                |
| ------------------- | ---------------------------------------- |
| **AI Engine**       | Google Gemini 2.0 Flash (`google-genai`) |
| **HTML Processing** | BeautifulSoup 4                          |
| **Desktop UI**      | CustomTkinter                            |
| **Testing**         | pytest + unittest.mock                   |
| **Config**          | JSON file (`~/.cleanseo/config.json`)    |

---

## Bảo mật

- API Key được lưu **cục bộ** trên máy người dùng (`~/.cleanseo/config.json`)
- **Không hardcode** API Key trong source code
- File HTML chỉ được xử lý **locally**, không upload lên server nào
- Chỉ gửi **text content** (không phải toàn bộ HTML) đến Gemini API để tiết kiệm token

---

## License

MIT License — Tự do sử dụng, chỉnh sửa và phân phối.
