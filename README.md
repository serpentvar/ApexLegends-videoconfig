# Apex Legends ｜ Season 31 1080p 低延遲 videoconfig

2026-12-27 更新，適用 Season 31。本版為已驗證的低延遲 `videoconfig.txt`，針對掉幀與輸入延遲調整顯示模式、反鋸齒、陰影與布娃娃碰撞。解析度維持 1920 × 1080。

目前設定檔：[Season 31/videoconfig.txt](Season%2031/videoconfig.txt)。[Season 18 原檔](Season%2018/videoconfig.txt) 仍保留供歷史比對。

## 先套用遊戲設定

1. 關閉遊戲，備份 `%USERPROFILE%\Saved Games\Respawn\Apex\local\videoconfig.txt`。若先前設成唯讀，先解除。
2. 將本倉庫的 [Season 31/videoconfig.txt](Season%2031/videoconfig.txt) 複製到 `%USERPROFILE%\Saved Games\Respawn\Apex\local\videoconfig.txt`。
3. 複製完成後，將該檔設成 **唯讀**（Read-Only），避免遊戲或啟動器覆寫。
4. 依下方啟動選項設定 Steam 或 EA app，再開啟遊戲確認解析度、全螢幕與 FPS 上限。

若「儲存的遊戲」已重新導向，請改用實際的 local 目錄。還原時先解除唯讀，再把步驟 1 的備份放回。

## 2026-12-27 關鍵修正

| 欄位 | 值 | 目的 |
| --- | --- | --- |
| `setting.nowindowborder` + `setting.fullscreen` | `"0"` + `"1"` | 真正的獨佔全螢幕 |
| `setting.mat_antialias_mode` | `"0"` | 關閉 TSAA |
| `setting.csm_enabled` | `"0"` | 關閉級聯陰影貼圖 |
| `setting.cl_ragdoll_self_collision` | `"0"` | 關閉布娃娃自身碰撞 |

其餘欄位一併寫入本版設定，包括 1080p、關閉垂直同步、關閉體積光與體積霧、陰影關閉，以及 `configversion` 10。

## 啟動選項

Steam 或 EA app 的 Apex 啟動選項只保留一條 FPS 限制。檢查驅動及 RTSS 是否另有限制。

1080p、269 FPS 上限：

```text
-novid +fps_max 269 +lobby_max_fps 60 -no_render_on_input_thread
```

1080p、240Hz 螢幕（例如 RTX 4060 Ti 16GB）沿用同一份 `videoconfig.txt`：

- 有 G-Sync：`+fps_max 237`
- 無 G-Sync：`+fps_max 240`

240Hz 範例（有 G-Sync）：

```text
-novid +fps_max 237 +lobby_max_fps 60 -no_render_on_input_thread
```

240Hz 範例（無 G-Sync）：

```text
-novid +fps_max 240 +lobby_max_fps 60 -no_render_on_input_thread
```

## 先前工具與歷史檔

[build_profile.py](build_profile.py) 仍可用於從本機現有設定產生可還原的 1080p 候選檔，但不會寫入本版全部欄位。目前建議直接套用 [Season 31/videoconfig.txt](Season%2031/videoconfig.txt)。

[Season 18 原檔](Season%2018/videoconfig.txt) 當時已使用 1080p、關閉同步與反鋸齒。本版不沿用舊版的 configversion 7、stream_memory 0 或 gamma 0.85。

## 參考資料

[EA 畫質設定](https://help.ea.com/en/articles/apex-legends/best-settings-pc/) · [EA FPS 限制](https://help.ea.com/en/articles/apex-legends/change-and-cap-fps/)
