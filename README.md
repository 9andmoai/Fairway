# Fairway

Apple Watchでゴルフのスコアをつけて、iPhoneでホールごとに見返すアプリです。
App Storeにはないので、Watch対応に改造したSideStoreを使って、無料のApple AccountでiPhoneとWatchに入れます。

[English](#english)

## 使うもの

| | 何をするもの | ダウンロード |
| --- | --- | --- |
| **Fairway 0.5.3** | ゴルフアプリ本体（iPhone＋Watch） | [Fairway-0.5.3-unsigned.ipa](https://github.com/9andmoai/Fairway/releases/download/fairway-v0.5.3/Fairway-0.5.3-unsigned.ipa) |
| **SideStore（Watch対応版）** | FairwayをiPhoneとWatchに入れる。7日ごとの期限更新（Refresh）もこれで行う | [SideStore-Watch-2027.01.01.ipa](https://github.com/9andmoai/Fairway/releases/download/sidestore-watch-2027.01.01/SideStore-Watch-2027.01.01.ipa) |
| **Watch情報ツール**（Windows） | 最初に1回だけ、WatchのUDID（端末の番号）を調べる | [Fairway-WatchInfo.exe](https://github.com/9andmoai/Fairway/releases/download/sidestore-watch-2026.12.16/Fairway-WatchInfo.exe) |

それぞれの詳しい説明とハッシュ値は [Fairway 0.5.3](https://github.com/9andmoai/Fairway/releases/tag/fairway-v0.5.3) と [SideStore（Watch対応版）](https://github.com/9andmoai/Fairway/releases/tag/sidestore-watch-2027.01.01) のReleaseにあります。

## 入れ方

### はじめて入れる

1. **普通のSideStoreを入れる。** [SideStoreの公式手順](https://docs.sidestore.io/docs/installation/install)に従って、Windowsから入れます。
2. **Watch対応版に上書きする。** SideStoreの「My Apps」→「＋」で `SideStore-Watch-2027.01.01.ipa` を選びます。別のSideStoreが増えた場合は、そこで止めてください。
3. **WatchのUDIDを調べる。** iPhoneをUSBでWindowsにつなぎ、iPhoneとWatchのロックを解除して `Fairway-WatchInfo.exe` を開きます。表示された値は公開しないでください。
4. **Watchを登録する。** SideStoreの設定にある「Watch対応」でUDIDを入力し、「Watchの登録を確認」を押します。続けて、Watchを手首につけて画面を起こした状態で「Watchペアリングを準備」を押し、Watchに出る確認を承認します。
5. **Fairwayを入れる。** 「My Apps」→「＋」で `Fairway-0.5.3-unsigned.ipa` を選びます。iPhoneに入った後、Watchにも自動で転送されます。
6. **7日以内にRefreshする。** 無料アカウントの署名は7日で切れます。「My Apps」でFairwayをRefreshすると、Watch側も一緒に更新されます。

詳しい手順は[導入・期限更新の手順](docs/watch-sideloading/REUSE_GUIDE.md)にあります。

### すでに使っている

- **SideStoreを新しくする：** 「My Apps」→「＋」で新しい `SideStore-Watch-….ipa` を選び、今のSideStoreに上書きします。Watchの登録とペアリングはそのまま残ります。
- **Fairwayを新しくする：** 「My Apps」→「＋」で新しい `Fairway-….ipa` を選びます。スコアは残ります。

## 困ったとき

| 症状 | 対処 |
| --- | --- |
| iPhoneには入ったが、Watchへの導入が失敗した | 接続が切れた場合は自動で1回やり直します。それでも失敗したら、もう一度UpdateかRefreshを押します。[詳細](docs/watch-sideloading/WATCH_INSTALL_RETRY.md) |
| 「このWatchのペアリングを準備してください」と出る | 「Watch対応」で、Watchを起こした状態で「Watchペアリングを準備」を1回押します |
| SideStoreが期限切れで開かない | Windowsから普通のSideStoreを入れ直してから、Watch対応版を上書きします。Fairwayは消しません。[復旧記録](docs/watch-sideloading/RECOVERY_20261213.md) |
| ペアリングファイルを入れ直しても読み込まれない | 2027.01.01版に本家の修正を入れました（実機では未確認）。上の「すでに使っている」の手順でSideStoreを上書きします。[詳細](docs/watch-sideloading/UPSTREAM_SYNC_20270101.md) |
| iOSを更新したら接続できない | 「Watch対応」の「iPhoneの接続を確認」を使います。[OS更新後の手順](docs/watch-sideloading/IOS_UPDATE_RECOVERY.md) |

どの場合も、Fairwayの削除、証明書の取り消し、アカウントの変更はしないでください。エラーを報告するときは、エラー全文と、iPhoneとWatchのどちらで起きたかを書いてください。UDIDなど端末を特定できる情報は伏せてください。

## Fairwayでできること

1. Watchでコースを選び、ラウンドを始めます。
2. 打数・パット・ペナルティを数えます。必要ならクラブも記録できます。
3. ホールごとの記録と合計を、WatchとiPhoneの両方で見られます。保存したラウンドはiPhoneで直せます。

<p>
  <img src="docs/images/watch-score-0.5.3.png" alt="Watchのスコア入力（0.5.3）" width="200">
  <img src="docs/images/watch-hole-0.5.3.png" alt="Watchのホール履歴（0.5.3）" width="200">
  <img src="docs/images/iphone-score-0.5.3.png" alt="iPhoneのスコア入力（0.5.3）" width="114">
  <img src="docs/images/iphone-hole-0.5.3.png" alt="iPhoneのホール履歴（0.5.3）" width="114">
</p>

## 注意

- SideStoreのWatch対応版は、公式SideStoreとは関係のない非公式の実験版です。
- 実機で確認できているのは、無料Apple Account・Windows・iPhone 16e・Apple Watch Series 7で、Watch対応版からFairwayを入れて、手動Refresh後もWatchで使えたところまでです。
- 2027.01.01版は、まだ実機で確かめていません。2026.12.16版で追加した、Watch導入の自動やり直しと英語表示も同じです。うまく動かないときは[2026.12.16版](https://github.com/9andmoai/Fairway/releases/tag/sidestore-watch-2026.12.16)を使えます。
- Appleへのサインインに失敗する障害が、本家のSideStoreでも続いています（[#1882](https://github.com/SideStore/SideStore/issues/1882)）。サインイン済みなら、SideStoreからサインアウトしないでください。
- 自分のアプリをWatchに入れるのにも使えます。手順は[再利用の手順](docs/watch-sideloading/REUSE_GUIDE.md)にあります。

## 開発者向け

- ビルド：[Fairway](.github/workflows/ios.yml)、[SideStore（Watch対応版）](.github/workflows/sidestore-watch-probe.yml)、[Watch情報ツール](.github/workflows/watch-info.yml)。どれもGitHub Actionsで手動実行します。
- Watch導入の仕組みと現在の状態：[docs/watch-sideloading](docs/watch-sideloading/README.md)、[state.json](docs/watch-sideloading/state.json)
- 過去の調査・検証の記録：[docs/old](docs/old/README.md)
- 旧版：[Fairway 0.4.0 と GroupFix版SideStore](https://github.com/9andmoai/Fairway/releases/tag/v0.4.0-watch-refresh)
- [参加方法](CONTRIBUTING.md) · [ライセンス](LICENSE) · [第三者のライセンス](tools/watch-support/SOURCE.md)。改造したSideStoreを配るときは、対応するソースと元のライセンス表示を付けてください。

---

## English

Fairway keeps golf scores on Apple Watch and shows each hole on iPhone. It is not on the App Store: you install it on iPhone and Watch with a Watch-enabled SideStore and a free Apple Account.

### What to download

| | What it does | Download |
| --- | --- | --- |
| **Fairway 0.5.3** | The golf app (iPhone + Watch) | [Fairway-0.5.3-unsigned.ipa](https://github.com/9andmoai/Fairway/releases/download/fairway-v0.5.3/Fairway-0.5.3-unsigned.ipa) |
| **SideStore (Watch-enabled)** | Installs Fairway on iPhone and Watch, and refreshes it every 7 days | [SideStore-Watch-2027.01.01.ipa](https://github.com/9andmoai/Fairway/releases/download/sidestore-watch-2027.01.01/SideStore-Watch-2027.01.01.ipa) |
| **Watch info tool** (Windows) | Reads your Watch's UDID once, during setup | [Fairway-WatchInfo.exe](https://github.com/9andmoai/Fairway/releases/download/sidestore-watch-2026.12.16/Fairway-WatchInfo.exe) |

### First install

1. Install regular SideStore from Windows by following the [official guide](https://docs.sidestore.io/docs/installation/install).
2. In SideStore, open My Apps → + and choose `SideStore-Watch-2027.01.01.ipa` to update SideStore in place. Stop if a second SideStore appears.
3. Connect the iPhone to Windows by USB, unlock iPhone and Watch, and run `Fairway-WatchInfo.exe` to read the Watch UDID. Keep it private.
4. In SideStore's settings, open Watch Support, enter the UDID and tap Verify Watch registration. Then wake the Watch on your wrist, tap Prepare Watch pairing and approve the prompt on the Watch.
5. In My Apps → +, choose `Fairway-0.5.3-unsigned.ipa`. It is installed on iPhone and then sent to the Watch.
6. Refresh Fairway in My Apps within 7 days. The Watch app is refreshed with it.

To update later, choose the newer IPA in My Apps → + over the installed one. Your Watch registration, pairing and scores are kept. Never delete Fairway, revoke certificates or switch accounts as a fix. If the Watch install fails after an automatic retry, tap Update or Refresh again. More: [setup and refresh guide](docs/watch-sideloading/REUSE_GUIDE.md) (Japanese), [Watch install retry](docs/watch-sideloading/WATCH_INSTALL_RETRY.md) (Japanese).

The Watch-enabled SideStore is an unofficial, experimental modification and is not affiliated with SideStore. Installing Fairway from it and refreshing manually were confirmed with a free Apple Account, Windows, iPhone 16e and Apple Watch Series 7. The 2027.01.01 build, which updates the SideStore base and fixes pairing files that were ignored, has not been tested on a device yet; neither have the automatic retry and English text added in [2026.12.16](https://github.com/9andmoai/Fairway/releases/tag/sidestore-watch-2026.12.16). Signing in to Apple currently fails for many users in upstream SideStore as well ([#1882](https://github.com/SideStore/SideStore/issues/1882)), so do not sign out if you are already signed in. When redistributing modified SideStore binaries, include the corresponding source and upstream license notices.
