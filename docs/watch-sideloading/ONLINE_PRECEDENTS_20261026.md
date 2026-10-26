# 公開先行事例の追加調査（2026-10-26）

## 調査目的と結論

利用者の要望を受け、GitHubの実装・作者のリリース説明・公式文書・一般Webを英語／日本語／中国語で追加検索した。SolがGitHubの肯定・否定例を独立点検し、親エージェントが公開README、リリース、実装コードを確認した。対外的な質問・投稿・問い合わせは行っていない。

**近い公開事例はある。ただし、今回確認した資料では「無料Apple Account＋初回Windows導入後、iPhoneだけでWatch本体へ導入し、Watch分の手動／自動期限更新まで実機成功」という全条件の証拠は確認できなかった。不存在や不可能性を証明する調査ではない。**

iPhoneのRefresh、Watchへのアプリデータ同期、Watch自身の署名更新は別に判定する。検索見出し・watchOSターゲットの存在・ビルド成功・Watch削除によるiPhone導入成功を、目的全体の成功に数えない。

## 有力な一次資料

| 資料 | 確認できた範囲 | 今回への利用・限界 |
| --- | --- | --- |
| [Rzbck/iloader-watch-companion](https://github.com/Rzbck/iloader-watch-companion)、[互換性記録](https://github.com/Rzbck/iloader-watch-companion/blob/main/docs/COMPATIBILITY.md) | 作者がWindows経由でiPhone本体とWatch companionの導入・起動を実機確認したと公開。Watch登録、専用profile、親子ID、個別署名、導入経路を説明。 | 既に参照している②と同じ開発系列。新しいスマホのみの解決策ではない。公開記録の無料アカウント条件は明確でなく、我々の無料アカウントでの②成功報告と区別する。 |
| [NRG-Wardog/sidestore-auto-refresh](https://github.com/NRG-Wardog/sidestore-auto-refresh)、[検証記録](https://github.com/NRG-Wardog/sidestore-auto-refresh/blob/main/docs/VERIFICATION.md) | 無料Apple Account、初回PC設定後の端末内Refresh・スケジュールを説明。過去のstandalone版でiPhone 12／iOS 26.6.1、PC未接続の更新記録を公開。 | 新しく見つけた有力な通信・更新基盤の参考。README／検証記録にはWatch本体の導入・期限更新の証明がない。過去の実機結果を最新v6.0の全機能成功へ拡張しない。 |
| [Xonora v1.0.8公式リリース](https://github.com/hayupadhyaya/xonora-ios/releases/tag/v1.0.8) | 作者は、AltStore／Sideloadly／Xcodeで自分のApple IDで署名する未署名IPAを配布し、無料profileでWatch companionも動くと説明。2026-09-17公開。 | 肯定的な作者の主張。ただしSideStoreのWatch導入手順、Watch profile取得、電話のみでのRefresh、旧署名期限後の実機証拠は示されない。一般的な無料署名Watch動作の候補情報であり、全条件の実証例ではない。 |
| [pymobiledevice3 v11.25.0](https://github.com/doronz88/pymobiledevice3/releases/tag/v11.25.0)、[StreamingZipConduitService](https://github.com/doronz88/pymobiledevice3/blob/v11.25.0/pymobiledevice3/services/streaming_zip_conduit.py) | 2026-10-08版にUSB／トンネル双方のstreaming installを追加。app／IPAからの送信、RSDサービス名、応答処理を公開。userspace tunnel終了時のFIN送信修正も説明。 | 独立した転送プロトコル・実装の比較資料。iPhone上の無料署名Watch更新を実証するものではない。 |
| [TanaraSign公式README](https://github.com/iRayanKhan/TanaraSign) | watchOSターゲットと、Watch上のアプリ一覧からiPhoneへ送る機能を説明。独自証明書を使用。Watch導入の公開手順は将来公開とする記載。 | 「watchOS対応の署名アプリ」という見出しだけでは、無料アカウントでWatchへアプリを導入できる方法と判定できない。 |

## 特に参考になる新しいコード

NRG-Wardogの[CoreDevice通信パッチ](https://github.com/NRG-Wardog/sidestore-auto-refresh/blob/8ae1b26283f7e789956776742e0d3846d34e4e74/scripts/patch_coredevice_idevice.py)を確認した。

- LocalDevVPNからLockdown／CoreDeviceProxyを経てRSDへ入る、同じiPhone内の通信経路を扱う。
- heartbeatの開始・終了、接続とhandshakeの時間制限、段階別診断を実装する。
- 大きいMTUが通知されても大きなIPv6パケットが通らない事例を扱い、実効MSSを1340バイトまでに制限するコードがある。これは作者の観測に基づく対策で、今回の環境でも同じ障害があると確認できたわけではない。

この資料は転送基盤の比較に使う。現在正常に動く認証・署名部分を含めて派生版全体へ無条件に乗り換える根拠にはしない。また、同プロジェクトの主な経路はLockdown→CoreDeviceProxy起点であり、今回のRemote Pairing起点の経路と同一ではない。

小さいWatch identity要求が通っても、大きいWatchアプリの転送まで通るとは限らない。将来の転送テストでは、接続確認と大きいデータの送信、最終導入応答を別ゲートにする。

## 誤って成功例と数えない資料

- [Feather v2.2.2](https://github.com/claration/Feather/releases/tag/v2.2.2)は、不正なwatchOSアプリを除去して問題を修正したという公式変更記録。Watch導入の成功例ではない。
- [NOOP v7.2.1の公開リリース本文](https://github.com/NoopApp/noop/releases/tag/v7.2.1)は、WatchをIPAから除去してAltStore／SideStoreの親子IDエラーを回避した履歴。Web取得では本文を読めたがGitHub APIでは404となったため、現行配布の確認済み情報として扱わない。作者の「無料Apple IDではWatch不可」という一般化は、我々の②での成功報告からも採用しない。
- [AltStore issue #229](https://github.com/altstoreio/AltStore/issues/229)は2020年の本人によるWatch再署名の失敗報告とメンバーの未対応回答。古い課題が存在する証拠であり、2026年のすべての経路を否定する根拠ではない。
- [FlareStore公式FAQ](https://flarestore.app/faq/)はApple Watch関連entitlementが含まれないと説明。iPhone内で署名できることや、Watch用画面を持つことだけで今回の条件を満たすと判断しない。

## 次の実装判断への反映

1. 作成済みの[非破壊通信診断](CONNECTION_PROBE.md)でRSD→companion→転送先Watch lockdownへの到達を実機確認する方針を維持する。
2. RSDサービスや転送先ポートで止まる場合は、上記CoreDevice経路を比較候補とする。設定だけを無作為に変えない。
3. 到達したらWatch側pair/sessionとzipサービスを段階的に検証。Remote PairingレコードをLockdownのHostID／SystemBUIDとして流用しない。
4. 大きい転送が停止する場合はMSS／MTUと接続終了処理を比較する。まだ確認していない障害を直したとは言わない。
5. Watchアプリを保持した導入結果、手動Refresh、自動実行、元の署名期限後の起動を実機で確認する。Watchを削除してiPhoneだけ通す変更は目的を満たさない。

## 固定した参照点

- RzbckのREADME最終変更: `e0010eb29d5b952a6276cb703016c4af7e717f5c`（2026-09-10）。文書の既知成功anchorはiLoader `70f37e9b4afc659ab44ec1944c034093f4cda416`／isideload `f7b9f3da570edd6824c29680545e710846d07df5`。今回のWindows版のビルドpinとは別の履歴。
- NRG-WardogのREADME参照revision: `a2d6a7a49cfc15d57cb5c754f8b98e0d8caa7267`（2026-10-25）。通信パッチの最終変更: `8ae1b26283f7e789956776742e0d3846d34e4e74`（2026-09-28）。
- 同READMEの最新v6.0検証系列はLiveContainer builder `177ac31e90499231191b25f761014c17d9f2ba7b`。Watchについての実機証明は含まれない。

いずれも第三者のコード・作者の報告であり、このFairway環境で我々が追加実機検証した結果ではない。検索は公開情報に限り、未公開Discordや閉じたコミュニティの情報は確認していない。
