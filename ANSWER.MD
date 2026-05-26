# 台科大資管 Python 實作作業作答區

---

## 基本資料

學號： B11xxxxxx
系級： 資管系大一
姓名： 王小明

## 一、 原始碼分析報告 (Static Analysis) (20%)

### 變數與邏輯對照表

| 原始變數名稱 | 代表意義 (Business Logic) | 建議修正名稱 |
|---|---|---|
| Q1 a (in p_proc) | 將輸入字串 s 以 / 分割後得到的清單 | parts |
| Q2 b (in p_proc) | 是一個字典，包含三個欄位：名稱（n）、金額（p）、類別（t）。這是每一筆記錄的標準格式。 | record |
| Q3 cate_dict | 是一個以類別為 key、金額總和為 value 的字典，用來統計每個類別的總花費。 | category_totals |

### 壞味道 (Code Smells) 診斷

請列出原程式碼中至少 5 個嚴重的設計問題，並說明為什麼不好

Q1： data_list 被多個函式直接存取與修改，缺乏封裝，容易導致資料不一致或難以追蹤錯誤。
降低程式可維護性與可測試性，未來擴充或除錯困難。
Q2：open() 後手動 close，若中途發生例外，檔案可能未正確關閉。
容易造成資源洩漏，且不符合 Python 標準寫法。
Q3：p_proc 只檢查分割長度，未檢查金額是否為整數、欄位內容是否合理。
容易因輸入錯誤導致程式崩潰或資料錯誤。
Q4：所有檔案操作、型別轉換、輸入處理都沒有 try-except。
遇到錯誤時程式會直接崩潰，無法給使用者友善提示。
Q5：每筆資料用 dict 且 key 為單字母（如 'n', 'p', 't'），不易閱讀與維護。
降低程式可讀性，未來若要擴充欄位或重構會很困難。
---

## 二、 Vibe-Coding 協作紀錄 (30%)

請記錄你如何引導 GitHub Copilot 進行重構。

### 1. 關鍵 Prompt 紀錄

請貼出你對 AI 下達過最有效的 3 個 Prompt：

```log
Prompt A： 請幫我refactor到#file:refined_tracker.py這個檔案 
-模組化： 將功能拆解為類別 (Class) 或函式 (Function)。
Prompt B： - 格式升級： 捨棄 txt 混亂格式，改用 json 格式儲存。
           - 強健性： 增加對使用者輸入與檔案讀取的錯誤處理 (Try-Except)。
Prompt C： 幫我套用到我的程式碼之中
```

### 2. AI 錯誤處理

AI 在撰寫過程中是否有出錯？（例如：漏寫了某個功能、語法錯誤）你是如何發現並請它修正的？

- 發現的問題： 本次重構過程中，AI 沒有出現語法錯誤或漏寫主要功能。每個步驟（模組化、json格式、錯誤處理）皆有正確套用，且 refined_tracker.py 經測試可正常執行。
- 修正的對話： 

---

## 三、 成果驗證與測試 (30%)

確保你的 `refined_tracker.py` 功能正確。

### 1. 測試結果截圖 (Terminal)

PS C:\Users\User\B11409023\NTUST-Final> & C:/Users/User/AppData/Local/Programs/Python/Python313/python.exe c:/Users/User/B11409023/NTUST-Final/refined_tracker.py
Welcome to System v0.2 (Refined)
>> Added.
> add bus/20/walk
Added.
> add dinner/150/eat
Added.
> show
breakfast / 100 / eat
bus / 20 / walk
dinner / 150 / eat
> exit
Total Spend: 270
Categories: {'eat': 250, 'walk': 20}

請貼上執行程式並輸入 show 後，顯示資料清單的截圖（或文字紀錄）。

### 2. 產出的資料檔案格式

請貼上重構後生成的 `records.json` 前幾行內容：

```json
[
  {
    "name": "breakfast",
    "amount": 100,
    "category": "eat"
  },
  {
    "name": "bus",
    "amount": 20,
    "category": "walk"
  },
  {
    "name": "dinner",
    "amount": 150,
    "category": "eat"
  }
]
```

## 四、 Git 提交紀錄 (Commit History) (20%)

請執行 `git log --oneline` 並將最近的 Commit 紀錄貼在此處，以證明你的開發流程。

```log
# 請貼在此處
```

請附上你的 GitHub Repository 連結：

```log
# 請貼在此處
```
