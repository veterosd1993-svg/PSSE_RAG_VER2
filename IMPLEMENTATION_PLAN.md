# RAG PSS/E API cho Antigravity - Implementation Plan
# Ngày tạo: 2026-03-03

## Bối cảnh & Mục tiêu

File `API.pdf` (~14MB) chứa hơn 2000 hàm `psspy` cho PSS/E. Mục tiêu: tích hợp trực tiếp vào **Antigravity** để khi sinh code PSS/E, Antigravity có thể tham chiếu API chính xác, tránh hallucination.

## Cách tiếp cận

Thay vì xây RAG server riêng, ta sẽ:
1. **Parse API.pdf** → các file Markdown có cấu trúc tốt
2. **Tạo custom Antigravity skill** → hướng dẫn Antigravity sử dụng tài liệu khi sinh code
3. **Tạo function index** → file JSON để tra cứu nhanh hàm theo tên

Antigravity đã có sẵn các công cụ tìm kiếm (`grep_search`, `find_by_name`, `view_file`) — chỉ cần dữ liệu ở dạng searchable text files là đủ.

### Kiến trúc

```mermaid
graph LR
    A["API.pdf<br/>(14MB, 4616 pages)"] -->|build_reference.py| B["Markdown Reference Files<br/>(1 file / chapter)"]
    A -->|build_reference.py| C["function_index.json<br/>(2000+ entries)"]
    B --> D["SKILL.md<br/>(Antigravity Skill)"]
    C --> D
    D --> E["Antigravity AI"]
    E -->|grep_search| B
    E -->|grep_search| C
    E -->|view_file| B
    E --> F["✅ Accurate PSS/E<br/>Code Generation"]

    style A fill:#f9d71c,stroke:#333,color:#000
    style B fill:#4ecdc4,stroke:#333,color:#000
    style C fill:#4ecdc4,stroke:#333,color:#000
    style D fill:#ff6b6b,stroke:#333,color:#fff
    style E fill:#667eea,stroke:#333,color:#fff
    style F fill:#51cf66,stroke:#333,color:#000
```

---

## Proposed Changes

### Component 1: PDF Parser & Build Script

#### [NEW] build_reference.py

Script chạy một lần để chuyển `API.pdf` → markdown files:

- Dùng **PyMuPDF (fitz)** trích xuất text
- Nhận diện từng hàm API dựa trên TOC structure của PDF
- Tạo 1 file markdown cho mỗi **chapter** (Power Flow, Dynamic Simulation, etc.)
- Tạo `function_index.json` — danh sách tất cả hàm với metadata

#### [NEW] requirements.txt

```
pymupdf>=1.24.0
```

Chỉ cần 1 dependency duy nhất.

---

### Component 2: Structured Reference Files

#### [NEW] reference/ (thư mục)

Cấu trúc output:

```
reference/
├── power_flow.md          # Các hàm Power Flow (FNSL, FDNS, ACCC, ...)
├── bus_data.md             # Các hàm Bus Data (BUSINT, BUSDAT, ...)
├── branch_data.md          # Các hàm Branch Data
├── load_data.md            # Các hàm Load Data (LOAD_CHNG_4, ...)
├── machine_data.md         # Các hàm Machine/Generator Data
├── dynamic_simulation.md   # Các hàm Dynamic Simulation
├── output_functions.md     # Các hàm Output/Report
├── case_data.md            # Các hàm Case/System Data
├── ...                     # Các category khác
├── _all_functions.md       # Quick reference: tên hàm + 1 dòng mô tả
└── function_index.json     # Index JSON để tra cứu nhanh
```

Mỗi file có format:

```markdown
# Category Name

## FUNCTION_NAME

**Python syntax**: `ierr = function_name(param1, param2, ...)`

[Mô tả đầy đủ]
[Batch command syntax]
[Python command syntax]
[Fortran command syntax]
[Parameters với kiểu dữ liệu]
[Return values]
[Error codes]

---
```

#### [NEW] reference/function_index.json

```json
{
  "BUSINT": {
    "file": "bus_data.md",
    "chapter": "Chapter 2. Power Flow Data",
    "section": "2.1. Bus Data Retrieval",
    "page": 245,
    "python_syntax": "ierr = busint(sid, flag, string)",
    "description": "Retrieve bus integer data"
  },
  "FNSL": {
    "file": "power_flow.md",
    "chapter": "Chapter 1. Power Flow",
    "section": "1.1. Power Flow Operation",
    "page": 120,
    "python_syntax": "ierr = fnsl(options)",
    "description": "Full Newton solution"
  },
  ...
}
```

---

### Component 3: Antigravity Skill

#### [NEW] SKILL.md

```yaml
---
name: psse-api-reference
description: |
  PSS/E Python API reference for psspy module. Use this skill when
  generating PSS/E automation code to ensure correct function names,
  parameters, and syntax. ALWAYS reference this before writing psspy code.
---
```

Nội dung SKILL.md hướng dẫn Antigravity:

1. **Khi nào dùng**: Mỗi khi cần viết code sử dụng `psspy`, `psse34`, `dyntools`
2. **Cách tra cứu**:
   - Tìm hàm theo tên: `grep_search` trong `reference/function_index.json`
   - Tìm hàm theo chức năng: `grep_search` trong thư mục `reference/`
   - Xem chi tiết hàm: `view_file` file markdown tương ứng
3. **Quy tắc bắt buộc**:
   - KHÔNG BAO GIỜ sinh tên hàm psspy mà không kiểm tra trong reference
   - LUÔN kiểm tra đúng signature và kiểu parameter
   - Nếu không tìm thấy hàm → thông báo cho user thay vì bịa ra

---

## Vị trí cài đặt Skill

Có 2 lựa chọn:

| Vị trí | Đường dẫn | Ưu/Nhược |
|--------|-----------|----------|
| **Project-level** | `c:\Users\nhanlp\Documents\GitHub\RAG_API_PSSE\` | Chỉ hoạt động khi mở project này |
| **Global** | `c:\Users\nhanlp\.gemini\antigravity\skills\skills\psse-api-reference\` | Hoạt động ở mọi project |

---

## Verification Plan

### Automated Tests
1. Chạy `python build_reference.py` → kiểm tra tạo đủ file markdown
2. Kiểm tra `function_index.json` có ~2000+ entries
3. `grep_search` thử tìm `BUSINT`, `LOAD_CHNG_4`, `FNSL` trong reference files

### Manual Verification
- Mở một project PSS/E bất kỳ, yêu cầu Antigravity viết code
- Kiểm tra skill được kích hoạt và hàm sinh ra chính xác

---

## Trạng thái thực hiện

- [x] Tạo implementation plan
- [x] Cài đặt pymupdf
- [x] Tạo build_reference.py
- [x] Chạy build_reference.py → sinh reference files (2322 hàm, 14 files)
- [x] Tạo SKILL.md cho Antigravity
- [x] Cài đặt skill **global** tại `c:\Users\nhanlp\.gemini\antigravity\skills\skills\psse-api-reference\SKILL.md`
- [x] Tạo requirements.txt
- [x] Kiểm tra và xác nhận kết quả
  - ✅ grep_search tìm FNSL, LOAD_CHNG, bus voltage trong reference/*.md → OK
  - ✅ view_file xem chi tiết hàm (syntax, parameters, error codes) → OK
  - ⚠️ grep_search trên function_index.json (994KB) không hoạt động do file quá lớn → dùng markdown files thay thế
