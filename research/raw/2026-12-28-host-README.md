# 月兔電台
在這個目錄使用 Python 3.10 以上及可直接執行的 ffmpeg。以 python -m pip install edge-tts numpy 安裝，再執行 python server.py。使用同一台電腦的瀏覽器開啟 [已移除] 點兩句試音。固定試音從本機讀取，無需連外。即時朗讀會將輸入台詞送至[已移除]，不要輸入敏感資料。若逾時，只顯示字幕。服務僅綁定本機，勿直接公開伺服器。
 
make_voice.py 是兩句試音及即時合成的製作腳本。voice-raw 是原始音檔，voice-ready 是播放檔。manifest.json 對應試音，stories.json 對應全套固定旁白。批量處理另用 fast.py 直接呼叫 Linux 的 libsndfile 和 libmp3lame。所有故事僅在本機製作時送出，公開站只讀取打包的語音。若需重製，將 books.ts 保持為原始資料檔，執行 fastbatch.py，再執行 voicepack.py。record.py 和 measure.py 為 Chromium 錄影與量測工具，需要 Python Playwright、Chromium、ffmpeg 及 ffprobe。

最終展示為 demo.mp4。用 capture.py 和 measure_capture.py 重錄與測量，從 AudioWorklet 收集實際語音和畫布的幀，再依音訊時鐘封裝。試音字幕在成片比人聲晚 51 和 27 毫秒。瀏覽器計時結果另見 deltas.jsonl。這份紀錄使用逐句起點測試，取解碼音訊達峰值 5% 的時間，對照字幕節點變動時的音訊時鐘扣除預估輸出延遲。每句取得字幕後就中止並測下一句。這不是 156 段實機揚聲器錄音。

本次環境為 Python 3.12.14，edge-tts 7.4.3，NumPy 2.3.5，ffmpeg 7.1.5，libsndfile 1.2.2，LAME 3.100 和 Chromium 156.0.8078.79。試音與批次前段用 ffmpeg 解碼、轉檔。批次後段直接使用 libsndfile、LAME。audio-audit.csv 是原檔與播放檔開頭波形的相似度及起點，不能取代人工聽審。
