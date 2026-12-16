# Fairway

Keep score on Apple Watch and review each hole on iPhone.

[日本語](#日本語) · [Build Fairway](https://github.com/9andmoai/Fairway/actions/workflows/ios.yml) · [Tested release](https://github.com/9andmoai/Fairway/releases/tag/v0.4.0-watch-refresh)

## Play a round

1. Choose a course and start a round on your watch.
2. Count strokes, putts and penalties as you play. Record clubs when you want more detail.
3. Review individual holes and totals on either device. Edit saved rounds on iPhone.

## Choose a version

| Version | What you get |
| --- | --- |
| **0.5.3 on main** | Course selection, penalty tracking and hole-by-hole history. Run the [iOS workflow](.github/workflows/ios.yml) on your fork and download the Fairway-0.5.3-hole-history artifact. |
| [0.4.0 + GroupFix](https://github.com/9andmoai/Fairway/releases/tag/v0.4.0-watch-refresh) | The earlier IPA and corresponding source. Installation, manual refresh and subsequent Watch use were confirmed on the original setup. |

<p>
  <img src="docs/images/watch-score-0.5.3.png" alt="Watch scoring in Fairway 0.5.3" height="300">
  <img src="docs/images/watch-hole-0.5.3.png" alt="Watch hole history in Fairway 0.5.3" height="300">
  <img src="docs/images/iphone-score-0.5.3.png" alt="iPhone scoring in Fairway 0.5.3" height="300">
  <img src="docs/images/iphone-hole-0.5.3.png" alt="iPhone hole history in Fairway 0.5.3" height="300">
</p>

*Fairway 0.5.3: scoring and hole history on Apple Watch and iPhone.*

## Installing on Apple Watch

The [setup guide](docs/watch-sideloading/REUSE_GUIDE.md) covers Windows setup and signing with a free Apple Account. This independent SideStore modification is experimental. The [OS recovery build](docs/watch-sideloading/IOS_UPDATE_RECOVERY.md) retains the [GroupFix repair](docs/watch-sideloading/REFRESH_APP_GROUP_SUFFIX.md). Recovery on a physical device remains unverified.

If Refresh reports an ID mismatch, keep the installed app and scores. Record the exact error and whether it occurred during iPhone signing or Watch transfer. Redact personal identifiers before sharing logs.

[Build SideStore](.github/workflows/sidestore-watch-probe.yml) · [Verification records](docs/watch-sideloading/state.json) · [Contribute](CONTRIBUTING.md) · [License](LICENSE) · [Third-party notices](tools/watch-support/SOURCE.md)

When redistributing modified SideStore binaries, include the corresponding modified source and upstream license notices.

---

## 日本語

Apple Watchでスコアを入力し、iPhoneでもホールごとの記録を確認できるゴルフアプリです。

### ラウンドの流れ

1. Watchでコースを選び、ラウンドを開始します。
2. 打数・パット・ペナルティを入力します。必要に応じてクラブも記録できます。
3. 両端末でホール別の履歴と合計を確認し、保存済みの記録はiPhoneで修正できます。

### バージョンの選び方

- **最新版 0.5.3** は main にあります。フォーク先で[ビルド](.github/workflows/ios.yml)を実行し、成果物 Fairway-0.5.3-hole-history を取得してください。上の画像はこの版です。
- **[旧版 0.4.0 と GroupFix](https://github.com/9andmoai/Fairway/releases/tag/v0.4.0-watch-refresh)** は、当時の実機で導入・手動更新・更新後のWatch動作を確認した組み合わせです。

[導入手順](docs/watch-sideloading/REUSE_GUIDE.md)ではWindowsでの初期設定と無料Apple Accountでの署名を説明しています。Watch対応のSideStoreは非公式の実験版です。[OS復旧版](docs/watch-sideloading/IOS_UPDATE_RECOVERY.md)にもGroupFixを含みます。実機での復旧は未確認です。

更新中にID不一致が出たら、アプリとスコアを残したまま、エラー全文と発生段階を控えてください。ログを共有する際は個人や端末を識別できる情報を伏せてください。
