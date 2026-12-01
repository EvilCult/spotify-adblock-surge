# spotify-adblock-surge

把 [torchinz/spotify-adblock-sync](https://github.com/torchinz/spotify-adblock-sync) 的 Spotify 廣告 / 追蹤域名清單，轉成 Surge 可用的 rule-set 格式。

上游是每行一個域名的 txt，本 repo 每天自動抓取並轉換：`#` 開頭的註解原樣保留，其餘每行前面加上 `DOMAIN-SUFFIX,`。

## Surge 用法

在 Surge 配置的 `[Rule]` 段加入：

```
RULE-SET,https://raw.githubusercontent.com/EvilCult/spotify-adblock-surge/main/surge-rules.list,REJECT
```

## 自動同步

GitHub Actions 每天北京時間 10:00（UTC 02:00）跑一次 `scripts/update.py`，上游有變化才提交。也可以在 Actions 頁面手動觸發 `workflow_dispatch`。

## 檔案

- `surge-rules.list` — 生成的 Surge rule-set
- `scripts/update.py` — 抓取並轉換的腳本
- `.github/workflows/update.yml` — 定時同步 workflow
