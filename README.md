# ⏱️ Python Timer — Python GUI 倒數計時器

![Python](https://img.shields.io/badge/Python-3-blue?logo=python)
![PySide6](https://img.shields.io/badge/GUI-PySide6-green?logo=qt)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![License](https://img.shields.io/badge/License-MIT-yellow)

使用 **Python + PySide6** 開發的圖形化倒數計時器（Countdown Timer）。

提供簡單直覺的操作介面，支援自訂倒數時間、暫停與繼續、重設計時、自動時間換算，以及 Windows 系統的倒數結束提示音效。

本專案適合日常時間管理、課堂練習及 Python GUI 程式開發學習。

---

## 📌 專案功能（Features）

| 功能 | 說明 |
|---|---|
| ⏱️ 倒數計時 | 以 HH:MM:SS 格式顯示剩餘時間 |
| ▶️ 開始計時 | 輸入時間後開始倒數 |
| ⏸️ 暫停計時 | 隨時暫停目前倒數 |
| 🔄 繼續計時 | 從暫停的剩餘時間繼續 |
| 🔁 重設計時 | 清除時間及輸入欄位 |
| 🔢 自動時間換算 | 分鐘、秒數超過 60 時自動換算 |
| 🔔 完成提示 | 時間結束顯示「時間到！」 |
| 🔊 Windows 音效 | 倒數結束時播放三次提示音 |
| 🖥️ GUI 操作 | 使用 PySide6 製作桌面圖形介面 |
| ✅ 輸入驗證 | 使用 QIntValidator 限制輸入非負整數 |

## 🛠️ 使用技術（Tech Stack）

- **Python 3** — 主要開發語言
- **PySide6** — Qt 圖形化介面框架
- **QTimer** — 計時事件管理
- **QIntValidator** — 數字輸入驗證
- **winsound** — Windows 系統提示音
- **platform** — 作業系統判斷

## 📂 專案結構（Project Structure）

```text
Python-Timer/
├── timer.py       # 倒數計時器主程式
├── README.md      # 專案說明文件
└── LICENSE        # MIT License
```

## 🚀 安裝與執行（Installation）

### 1. 安裝 Python

請先安裝 Python 3。

確認 Python 是否安裝成功：

```bash
python --version
```

### 2. Clone 專案

```bash
git clone https://github.com/royee0503/Python-Timer.git
```

進入專案資料夾：

```bash
cd Python-Timer
```

### 3. 建立虛擬環境（建議）

```bash
python -m venv .venv
```

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS：

```bash
source .venv/bin/activate
```

### 4. 安裝依賴套件

```bash
python -m pip install PySide6
```

本專案使用的其他模組，例如 `sys`、`platform`，以及 Windows 專用的 `winsound`，均屬於 Python 標準函式庫。

### 5. 執行程式

```bash
python timer.py
```

成功執行後，將顯示倒數計時器視窗。

---

## 📖 使用說明（Usage）

### 1. 設定倒數時間

在介面輸入：

- 小時（Hours）
- 分鐘（Minutes）
- 秒數（Seconds）

例如：

| 小時 | 分鐘 | 秒數 | 倒數時間 |
|---|---|---|---|
| 0 | 5 | 0 | 00:05:00 |
| 1 | 30 | 0 | 01:30:00 |
| 0 | 90 | 0 | 01:30:00 |
| 0 | 0 | 120 | 00:02:00 |
| 2 | 75 | 90 | 03:16:30 |

### 2. 操作按鈕

**▶️ 開始**

開始執行倒數計時。

**⏸️ 暫停**

停止目前倒數，並保留剩餘時間。

**▶️ 繼續**

按下暫停後，按鈕會變更為「繼續」，可恢復倒數。

**🔁 重設**

停止計時、清空輸入欄位，並將顯示時間恢復為：

```text
00:00:00
```

### 3. 倒數結束

當計時結束時，畫面會顯示：

```text
時間到！
```

在 Windows 系統中，程式會透過 `winsound.Beep()` 播放三次提示音。

---

## ⚙️ 程式運作原理（How It Works）

### 時間換算

程式會將使用者輸入的時間統一轉換成秒數：

```python
self.remaining_time = hours * 3600 + minutes * 60 + seconds
```

再將剩餘秒數轉換為小時、分鐘與秒數：

```python
hours = self.remaining_time // 3600
minutes = (self.remaining_time % 3600) // 60
seconds = self.remaining_time % 60
```

因此，分鐘與秒數即使超過 60，也能自動換算。

### 倒數更新

使用 PySide6 的 `QTimer` 每隔 1000 毫秒觸發更新事件：

```python
self.timer.start(1000)
```

每次事件更新剩餘秒數：

```python
self.remaining_time -= 1
self.update_display()
```

### 完成音效

Windows 系統使用：

```python
winsound.Beep(1000, 500)
```

設定音效頻率為 1000 Hz，單次持續 500 毫秒。

程式會連續播放三次提示音。

---

## 💻 系統支援（Platform Support）

| 作業系統 | GUI | 完成提示音 |
|---|---|---|
| Windows | ✅ | ✅ |
| Linux | ✅* | ❌ |
| macOS | ✅* | ❌ |

*Linux 與 macOS 可使用 PySide6 執行 GUI，但實際相容性尚未完整測試。*

目前音效功能僅針對 Windows 實作，其他系統仍可顯示倒數結束訊息。

## ⚠️ 注意事項（Notes）

1. 計時時間必須大於 0。
2. 小時輸入限制為 0～999。
3. 分鐘與秒數欄位目前允許 0～999999 的整數。
4. 暫停後可從剩餘時間繼續倒數。
5. 重設會清除目前時間與所有輸入欄位。
6. 程式使用 QTimer 進行倒數，不屬於高精度計時工具。
7. GUI 請在支援圖形桌面環境的作業系統執行。

## 🔧 未來改進方向（Future Improvements）

以下為規劃中的功能，尚未實作：

- [ ] 新增深色模式（Dark Mode）
- [ ] 新增自訂倒數完成音效
- [ ] 支援 Linux / macOS 系統音效
- [ ] 新增倒數進度條
- [ ] 新增常用時間快速設定
- [ ] 新增視窗置頂功能
- [ ] 新增多組計時器
- [ ] 提升長時間倒數的計時精準度
- [ ] 打包 Windows 執行檔（EXE）

---

## 👨‍💻 作者（Author）

**Royee**

GitHub: [@royee0503](https://github.com/royee0503)

Repository: [Python-Timer](https://github.com/royee0503/Python-Timer)

## 📄 授權條款（License）

本專案採用 **MIT License** 開源授權。

允許使用、修改、散布及再授權，但須保留原始著作權與授權聲明。

詳細內容請參閱 [LICENSE](LICENSE)。

---

**Made with Python 🐍 | Developed by Royee**
