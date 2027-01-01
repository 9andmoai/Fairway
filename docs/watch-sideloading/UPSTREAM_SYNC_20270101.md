---
topic: sidestore-upstream-sync
updated: 2027-01-01
status: ci-tested-physical-unverified
---

# 本家SideStoreへの追従（2027-01-01）

土台を `d97ec13`（2026-10-16）から `a6cb0e7b`（2026-12-26、0.7.0系）へ上げた。SideSignとideviceの固定版は変わらない。Watch対応のパッチは、変更なしでそのまま適用できた。

## 取り込んだ主な修正

| 本家の変更 | 直ること |
| --- | --- |
| [#1799](https://github.com/SideStore/SideStore/pull/1799) ペアリングファイルの移行 | iloaderは `ALTPairingFile.mobiledevicepairing` という名前でファイルを置く。旧版がこれを読むのは初回の移行時だけで、あとから置き直しても無視された。新版は起動のたびに確認し、Remote Pairing用とLockdown用に分けて保存する |
| minimuxer `f7799c4` | 両方式の項目が混ざったペアリングファイルから、必要な項目だけを使う |
| 保守カウンターの二重保存 | カウンターのファイルが読めないと、更新のたびにサインアウトされることがあった |
| 証明書の照合 | 指定した番号と違う証明書を返すことがあった |

iPadのサイドバーなど、画面の変更も含む。

## まだ直っていないこと

- **サインイン障害**（-20970、-29004、503）。本家でも未解決（[#1882](https://github.com/SideStore/SideStore/issues/1882)）。サインイン済みなら影響しないとされているので、**サインアウトしない**。非公式の修正は、ログインを連続で試してアカウントがロックされるおそれが指摘されているため、取り込まない。
- iOS 27.2のSDKでビルドすると、一部の27.2ベータで起動時に落ちるという報告がある（[#1880](https://github.com/SideStore/SideStore/pull/1880)）。今回のCIはXcode 26.6（iOS 26.5 SDK）でビルドした。Xcode 27へ上げるときは、先にこの件を確認する。

## 確認状況

- 2027-01-01：[CI 53135681406](https://github.com/9andmoai/Fairway/actions/runs/53135681406)で成功。OS復旧判定12件、Watch導入（Rust）10件、証明書5件、Watch署名27件の計54件と、未署名IPAのビルド。
- IPAの実行ファイルに、ペアリング移行・保守カウンター・Watch導入・OS復旧のコードが入っていることを文字列で確認した。
- 実機では**未確認**。上書き導入後のサインイン維持、ペアリング、Watchへの導入、Refreshを確かめる。
