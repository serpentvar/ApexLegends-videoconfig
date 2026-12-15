# Apex Legends ｜ 1080p、280 FPS 與 OBS

2026-12-16 更新。適用於 Windows、i9-12900K、RTX 3080、64 GB RAM，遊戲與 OBS 共用同一台電腦。280 FPS 是測試上限，每幀約 3.57 ms。尚未在實機量測。

## 先套用遊戲設定

1. 關閉遊戲，備份 `%USERPROFILE%\Saved Games\Respawn\Apex\local\videoconfig.txt`。若先前設成唯讀，先解除。若仍沿用舊檔，將它移到備份資料夾，啟動遊戲讓目前版本重新產生設定。
2. Steam 或 EA app 的 Apex 啟動選項只保留一條 FPS 限制 `+fps_max 280`。檢查驅動及 RTSS 是否另有限制。保留原本的 FOV、靈敏度與亮度。
3. 依下表設定現有選項。正常退出再開啟，確認設定有保存。保留檔案可寫入，版本更新後重新核對。

| 遊戲選項 | 建議起點 |
| --- | --- |
| 顯示 | 全螢幕、16:9、1920 × 1080 |
| NVIDIA Reflex | Enabled，先不開 Boost |
| 垂直同步、反鋸齒 | 關 |
| 自適應解析度 FPS 目標、超級取樣 | 0、關 |
| 紋理串流預算、過濾 | 低、雙線性。若遠景模糊且有餘裕，單獨測試中等預算 |
| 環境光遮蔽、體積光、動態聚光燈陰影 | 關 |
| 太陽陰影覆蓋與細節、聚光燈陰影細節 | 低 |
| 模型、特效、布娃娃 | 低 |
| 撞擊痕跡 | 關 |

## 產生可還原的備份

可選用 [build_profile.py](build_profile.py)。先完成遊戲內設定並退出，在可寫入的資料夾開啟 PowerShell，使用 Python 3.11 執行下列指令。

```powershell
py -3.11 .\build_profile.py
```

若「儲存的遊戲」已重新導向，可在指令後加上實際檔案的完整路徑並用雙引號包住。每次會建立獨立的 `Apex-280-OBS-*` 目錄，內含逐位元組保存的 `original.txt` 與候選檔 `videoconfig.txt`。工具不會改寫遊戲目錄。

工具只調整現有的解析度、全螢幕與無邊框、垂直同步、反鋸齒、自適應解析度與超級取樣、環境光遮蔽和體積光欄位。其餘值沿用本機檔案，包括版本、紋理與陰影。Reflex、FPS 上限與 OBS 請另行確認。若要套用候選檔，關閉遊戲後將它複製到上述 local 目錄。還原時將 original.txt 的副本改名為 videoconfig.txt 後放回。要回到本次調整前的狀態，請使用步驟 1 的備份。

[Season 18 原檔](Season%2018/videoconfig.txt) 保留供歷史比對。當時已使用 1080p、關閉同步與反鋸齒。新版不強制沿用舊版的 configversion 7、stream_memory 0 或 gamma 0.85。

## OBS 同機輸出

使用遊戲擷取指定 Apex。畫布及輸出先用 1920 × 1080、60 FPS，關閉額外縮放。以單路 Twitch 直播為例，先用以下偏重遊戲效能的設定。

| 選項 | 起始值 |
| --- | --- |
| 編碼器 | NVIDIA NVENC H.264，High |
| 直播 | CBR 6000 kbps，關鍵影格 2 秒，B 幀 2 |
| 預設與多重處理 | P5、High Quality、Single Pass |
| Look-ahead | 關 |
| 僅本機錄影 | MKV、NVENC H.264、CQP 20 起測，取代直播的 CBR |
| 直播同步存檔 | 若可接受直播畫質，選「使用串流編碼器」以減少額外編碼 |

## 驗證與降載

保留平常的 Chrome 分頁和 OBS 場景。先在靶場暖機，使用相同路線依序測試 OBS 關閉、OBS 實際輸出 280、260、240 FPS 上限。每組至少 5 分鐘，重設 OBS 統計，記錄平均 FPS、1% low、幀時間、GPU 使用率及下列三項。最後以跳傘、煙霧和多人交戰複驗。若只想測直播負載，可先以相同編碼參數錄影，網路另測。

| 觀察 | 下一步 |
| --- | --- |
| 渲染延遲持續增加 | 先從 280 降到 260，再測 240。精簡瀏覽器來源、關閉 Chrome 影片後重測 |
| 編碼延遲持續增加 | 確認沒有重複編碼，再從 P5 改 P4 |
| 只有網路掉幀 | 檢查上傳、路由與直播節點，再測較低位元速率 |
| OBS 穩定，遊戲仍卡頓 | 比較關閉 OBS 的基準、GPU 使用率和 CPU 各核心負載。若降解析度也無改善，檢查背景程序與 CPU 限制 |

以渲染及編碼漏幀接近 0%、實戰幀時間穩定為優先，選通過的最高上限。240 FPS 每幀約 4.17 ms，較 280 多約 0.60 ms。若 240 仍不穩，繼續降低上限並重新量測。

## 參考資料

[EA 畫質設定](https://help.ea.com/en/articles/apex-legends/best-settings-pc/) · [EA FPS 限制](https://help.ea.com/en/articles/apex-legends/change-and-cap-fps/) · [OBS 效能排查](https://obsproject.com/kb/encoding-performance-troubleshooting) · [NVIDIA NVENC 指南](https://www.nvidia.com/en-us/geforce/guides/broadcasting-guide/) · [Twitch 實況指南](https://help.twitch.tv/s/article/broadcasting-guidelines?language=zh_TW)
