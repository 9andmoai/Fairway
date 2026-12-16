---
topic: watch-install-retry-and-english-ui
updated: 2026-12-16
status: ci-tested-physical-unverified
issues: 9andmoai/Fairway#1, 9andmoai/Fairway#2
---

# Watch導入の自動再試行と英語表示

外部の利用者（GambleGuy）からの2件のissueを反映した。どちらも改修版SideStore側の変更で、Fairway本体は変わらない。

## #2 初回のWatch導入がWI_INSTALLで失敗する

報告：自作アプリの更新で、1回目は必ずiPhoneだけ成功しWatchがWI_INSTALLで失敗する。直後にもう一度Updateすると必ず成功する。Watchの画面状態は関係しない。2026-12-13の復旧（[記録](RECOVERY_20261213.md)）でも、Fairway 0.4.0の初回導入がWI_INSTALLで失敗している。

原因は未確定。利用者の推測は「1回目でWatchとの経路が立ち上がり、転送中にBluetoothからWi-Fi（`PreferWifi = 1`）へ切り替わって接続が切れる」。PreferWifiを0にする比較は未実施。

### 変更

1. **失敗の内訳を分けた**（`tools/watch-support/idevice/WatchInstall.rs`）。従来はすべてWI_INSTALLだった。

   | コード | 意味 | 自動再試行 |
   | --- | --- | --- |
   | WI_INSTALL_SEND | 送信中に接続が切れた | する |
   | WI_INSTALL_READ | Watchの応答を受け取る前に接続が切れた・応答を読めない | する |
   | WI_INSTALL_REJECTED | Watchがエラーを返した。英数字の短いエラーコードだけ括弧内に表示する（説明文はパスなどを含み得るため出さない） | しない |
   | WI_APP | 署名済みWatchアプリを読めない（何も送っていない） | しない |
   | WI_INSTALL_TIMEOUT | 180秒以内に完了しない。Watchが導入中の可能性がある | しない |

2. **1回だけ自動再試行する**（`tools/watch-support/idevice/WatchInstall.swift`）。WI_CONNECT・WI_INSTALL_SEND・WI_INSTALL_READのときだけ、3秒待って新しいトンネルで再送する。保存済みのペアリングを使い、ペアリングの作り直しはしない。

3. **案内文を追加した**。再試行も失敗した場合、「iPhoneのアプリは導入済みです。もう一度UpdateまたはRefreshを押すとWatchへの導入を再試行します。」を付ける。

## #1 Watch対応画面を英語でも表示する

`tools/watch-support/apply_english.py`を全overlayの**最後**に適用する。完成したSwiftソースの日本語文字列を`fairwayText("日本語", "English")`に置き換え、端末の第一言語が日本語なら日本語、それ以外は英語を表示する。

- 対象はWatch対応画面、iOS更新後の接続確認、Watchの署名・導入・診断のエラー文。
- 日本語は元のソースとビルド結果に残る。先行するoverlayは日本語の一致で適用位置を決めているため、この順序を変えない。
- WI_・WCP_・FWDIAG_・WPF_・FW_UNLOCK_REQUIREDの段階コードは両言語で先頭に残す。
- 新しい日本語文を追加したら、`apply_english.py`の表に英訳を追加する。表の文字列が見つからない場合は何も書き換えずに停止する。
- WindowsのWatch情報ツール（`watch_info.py`）と資料類は対象外。

## 確認状況

- 2026-12-16：固定版SideStore（`d97ec13`）に全overlayを適用し、日本語の文字列がすべて置き換わること、2回目の適用が拒否されることをWindows上で確認した。
- 2026-12-16：[CI 49740456374](https://github.com/9andmoai/Fairway/actions/runs/49740456374)で成功。OS復旧判定12件、Watch導入（Rust）10件（追加2件を含む）、証明書5件、Watch署名27件、未署名IPAのビルド。
- 実機での再試行の効果、英語表示の見た目は**未確認**。報告者が実機で試すと申し出ている。
