# 巡檢紀錄

把現場口述或文字草稿，整理成正式的「巡檢」與「工具箱巡邏」紀錄，複製後貼到公司群組。以手機操作為主，可加入主畫面當 App 使用。

## 功能

- **巡檢**：語音或文字輸入，自動整理成日期、廠區、棟別、樓層、主承商/次承商、缺失描述，並比對罰則與風險等級（輕度／中度／重度／嚴重）
- **工具箱巡邏**：整理主承商早上的安全宣導事項
- **罰則查詢**：搜尋罰則，可「套用到巡檢」
- **今日清單**：一天多筆逐則加入，最後全部複製；一鍵清除前會二次確認
- 「顯示廠區」「附罰則」「編號」開關
- 所有輸入自動暫存在瀏覽器（關掉網頁、重新整理都還在，直到自己清除）

## 檔案結構

```
index.html              主程式
manifest.webmanifest    加入主畫面用的 App 設定
sw.js                   離線快取（收訊差也能開）
icons/                  App 圖標
data/sites.js           廠區、承商、棟別樓層、工安名單（由 CSV 產生）
data/penalties.js       罰則資料
tools/build_sites.py    從施工單 CSV 重新產生 data/sites.js
```

## 上傳到 GitHub Pages

1. 在 GitHub 建立新的 repository（建議設為 **Private**，見下方注意事項）
2. 把整個資料夾的檔案上傳（`Add file` → `Upload files`，把資料夾內所有檔案和子資料夾拖進去）
3. 到 `Settings` → `Pages`，Source 選 `Deploy from a branch`，Branch 選 `main`、資料夾 `/ (root)`，按 Save
4. 約 1 分鐘後會出現網址，例如 `https://你的帳號.github.io/repo名稱/`
5. 用手機打開 → 分享 →「加入主畫面」，就會以貓咪圖標出現在桌面

## 第一次使用：設定 API Key

「整理成巡檢紀錄」使用 Claude 來整理語句、校正錯字、比對罰則，需要 Anthropic API Key：

1. 到 <https://console.anthropic.com/> 申請 API Key（需綁定付款方式，依用量計費）
2. 打開網頁，點右上角 ⚙︎，貼上 Key，選擇模型後儲存

Key 只存在該台裝置的瀏覽器，不會寫進 GitHub。沒有設定 Key 時，按「整理」會直接把原文帶入欄位，仍可手動編輯與複製。

## 語音輸入

使用瀏覽器內建的語音辨識（中文／台灣）：

- Android Chrome、電腦版 Chrome／Edge：可用
- iPhone Safari：多數版本可用；若沒有出現 🎙 按鈕，直接用鍵盤上的麥克風輸入即可

## 更新廠區資料

拿到新的施工單 CSV 後，在電腦上執行：

```bash
python3 tools/build_sites.py 施工單.csv
```

會覆蓋 `data/sites.js`，再把這個檔案重新上傳到 GitHub 即可。

## 注意事項

- `data/sites.js` 內含承商名稱與工安人員姓名。**Public repository 任何人都看得到**，建議用 Private repository。（GitHub 免費方案的 Private repo 不能開 Pages，需要 GitHub Pro；或改用 Cloudflare Pages、Netlify 等可設定存取限制的服務。）
- API Key 存在瀏覽器裡，請只在自己的手機/電腦上設定，不要在共用裝置上儲存。
- 暫存資料存在各裝置的瀏覽器中，手機和電腦之間不會同步；清除瀏覽器資料會一併清掉。
