"""Last-stage overlay: show the Watch support texts in English on non-Japanese devices.

Run after every other apply_*.py script. Earlier overlays match the Japanese
source text exactly, so this step only wraps finished string literals:

    "Watchの登録を確認"  ->  fairwayText("Watchの登録を確認", "Verify Watch registration")

Japanese stays in the code (and in the built binary), so existing checks that
look for it keep working. Japanese is shown when the device's first preferred
language is Japanese; English otherwise. Stage codes such as WI_*, WCP_*,
FWDIAG_*, WPF_* and FW_UNLOCK_REQUIRED stay at the start of both texts.

Each string must be found in its file, or the script stops without writing.
The English text is Swift source: interpolations like \\(value) are kept.
"""
from pathlib import Path
import sys

HELPER = '''
// Fairway Watch support: Japanese on Japanese devices, English elsewhere.
fileprivate func fairwayText(_ ja: String, _ en: String) -> String {
    Locale.preferredLanguages.first?.hasPrefix("ja") == true ? ja : en
}
'''

RECOVERY = [
    ('FW_UNLOCK_REQUIRED: iPhoneのロックをパスコードで解除し、SideStoreを開いたまま再試行してください。ペアリングファイルは削除しないでください。',
     'FW_UNLOCK_REQUIRED: Unlock the iPhone with its passcode and try again with SideStore open. Do not delete the pairing file.'),
    ('Wi-FiとLocalDevVPNの接続を確認し、ロック解除後に再試行してください。改善しなければ接続設定とRemote Pairingのポートを確認してください。',
     'Check Wi-Fi and the LocalDevVPN connection, unlock the iPhone and try again. If that does not help, check the connection settings and the Remote Pairing port.'),
    ('ペアリングの確認に失敗しました。まずロック解除とVPN接続を確認してください。続く場合はSettingsのPairing Fileで新しいRemote Pairingファイルを読み込みます。Fairwayの削除は不要です。',
     'Verifying the pairing failed. First check that the iPhone is unlocked and the VPN is connected. If it continues, load a new Remote Pairing file under Pairing File in Settings. There is no need to delete Fairway.'),
    ('接続を確認できませんでした。ロック解除とVPN接続を確認し、Health Checkとエラーログで原因を確認してください。現時点ではペアリング無効と断定できません。',
     'Could not verify the connection. Check that the iPhone is unlocked and the VPN is connected, then look at Health Check and the error log for the cause. This does not mean the pairing is invalid.'),
]

TEXTS = {
    'SideStore/Core/WatchSupportSettings.swift': [
        ('Watch対応・個人用試験版', 'Watch Support (personal test build)'),
        ('既存のログインと証明書を利用します。無料アカウントでのWatch実機導入は検証中です。',
         'Uses your existing sign-in and certificate. Installing on a real Watch with a free account is still being verified.'),
        ('WatchのUDID', 'Watch UDID'),
        ('Watchの登録を確認', 'Verify Watch registration'),
        ('Watchへの直接導入', 'Direct install to Watch'),
        ('登録を確認したWatchのロックを解除し、ペアリングを準備してください。Watchに確認が表示された場合は承認します。',
         'Unlock the registered Watch and prepare pairing. Approve the prompt if one appears on the Watch.'),
        ('Watchペアリングを準備', 'Prepare Watch pairing'),
        ('Watch通信の診断', 'Watch connection diagnostics'),
        ('Watchへの通信を確認します。アプリの導入・削除やペアリングの変更は行いません。',
         'Checks the connection to the Watch. Does not install or remove apps or change pairing.'),
        ('Watch通信を診断', 'Run Watch diagnostics'),
        ('iOS更新後の接続確認', 'Connection check after iOS updates'),
        ('ペアリングファイルの管理', 'Manage pairing file'),
        ('iPhoneのロックを解除し、Wi-FiとLocalDevVPNを接続して確認します。接続先のポートを再検出します。手動指定したポートは維持します。',
         'Unlock the iPhone and connect Wi-Fi and LocalDevVPN before checking. The connection port is detected again; a port you set manually is kept.'),
        ('iPhoneの接続を確認', 'Check iPhone connection'),
        ('SideStoreが開けない場合は、iPhoneの設定で開発者の信頼とDeveloper Modeを確認してください。署名が期限切れなら、同じApple Account・同じアプリIDでSideStoreだけを上書きします。Fairwayは削除しません。',
         'If SideStore does not open, check developer trust and Developer Mode in the iPhone\'s Settings. If its signature has expired, reinstall only SideStore over itself with the same Apple Account and app ID. Fairway is not deleted.'),
        ('本当に無効になったペアリングは再作成が必要な場合があります。SettingsのPairing Fileから新しいRemote Pairingファイルを読み込みます。',
         'A pairing that has really become invalid may need to be recreated. Load a new Remote Pairing file under Pairing File in Settings.'),
        ('自動更新がロック中に失敗するときは、解除後に手動Refreshしてください。OSの制限を回避して必ず自動実行できるわけではありません。',
         'If automatic refresh fails while the iPhone is locked, unlock it and refresh manually. Automatic refresh cannot always work around OS restrictions.'),
        ('使い方', 'How to use'),
        ('WindowsのWatch情報ツールで表示されたWatchのUDIDを入力してください。値はこの端末だけに保存します。',
         'Enter the Watch UDID shown by the Windows Watch info tool. It is stored only on this device.'),
        ('登録後、My Appsの＋からFairwayの元の完全版IPAを選択します。Watchには専用のプロファイルを取得し、Refresh時にも再署名します。',
         'After registering, choose the original full IPA via + in My Apps. A dedicated profile is fetched for the Watch, and it is re-signed on every Refresh.'),
        ('ペアリングの準備後は、iPhoneへの導入に続いてWatchへ直接導入します。',
         'After pairing is prepared, apps are installed on the iPhone and then directly on the Watch.'),
        ('Watch対応', 'Watch Support'),
        ('先にこのWatchの登録を確認してください。', "Verify this Watch's registration first."),
        ('Watchのペアリングを保存しました。FairwayのIPAを導入できます。', 'Watch pairing saved. You can now install the IPA.'),
        ('Watchペアリングを準備できませんでした。Remote PairingとVPN接続を確認してください。',
         'Could not prepare Watch pairing. Check Remote Pairing and the VPN connection.'),
        ('通信を確認中…', 'Checking the connection…'),
        ('WCP_SETUP_FAILED: Remote PairingとVPN接続、WatchのUDID設定を確認してください。',
         'WCP_SETUP_FAILED: Check Remote Pairing, the VPN connection and the Watch UDID.'),
        ('iPhoneの接続を確認中…', 'Checking the iPhone connection…'),
        ('iPhoneへの接続を確認しました。次にMy AppsでSideStore、Fairwayの順にRefreshし、Watchでも起動を確認してください。',
         'iPhone connection verified. Next, refresh SideStore and then the app in My Apps, and check that it opens on the Watch.'),
        ('Watch登録を確認しました。次にFairwayのIPAを導入してください。', "Watch registration verified. Now install the app's IPA."),
        ('FWDIAG_WATCH_REGISTER: Watchの登録確認で失敗しました。', 'FWDIAG_WATCH_REGISTER: Verifying the Watch registration failed.'),
        ('Watch用プロファイルに現在の署名証明書が含まれていません。証明書は変更せず停止しました。',
         'The Watch profile does not include the current signing certificate. Stopped without changing the certificate.'),
    ],
    'SideStore/Views/Settings/Advanced/DeveloperServices/DeveloperServicesView.swift': [
        ('個人用Watch試験版', 'Personal Watch test build'),
        ('Watch対応', 'Watch Support'),
    ],
    'SideStore/Views/Onboarding/OnboardingView.swift': [
        ('iOS 17以降はRemote Pairingを優先します。作成元がWindowsでも、ファイルの形式に合わせて選択してください。',
         'On iOS 17 and later, Remote Pairing is preferred. Choose the protocol that matches the file, even if it was created on Windows.'),
    ],
    'SideStore/Core/Operations/PipelineOperations/InstallAppOperation.swift': [
        ('署名済みWatchアプリにプロファイルがありません。', 'The signed Watch app has no provisioning profile.'),
        ('Watchペアリングを確認できませんでした。Remote PairingとVPN接続を確認してください。',
         'Could not verify the Watch pairing. Check Remote Pairing and the VPN connection.'),
        ('Watchを含むSideStoreの自己更新には対応していません。', 'Updating SideStore itself with an embedded Watch app is not supported.'),
        ('Watchへの直接導入中にエラーが発生しました。', 'An error occurred during the direct install to the Watch.'),
        ('iPhoneへの導入は完了しました。Watchで完了を確認したアプリは \\(completed)/\\(watchApps.count) 件です。\\(reason)',
         'Installed on iPhone. Confirmed on Watch: \\(completed)/\\(watchApps.count) apps. \\(reason)'),
    ],
    'SideStore/Core/Operations/PipelineOperations/FetchProvisioningProfilesOperation.swift': [
        ('Watchを含むアプリには専用profileの自動取得が必要です。手動profileの指定を解除してください。',
         'Apps with a Watch app need their profiles fetched automatically. Remove the manually selected profile.'),
        ('FWDIAG_PHONE_PROFILE: iPhone版のApp IDまたはプロファイル取得で失敗しました。',
         'FWDIAG_PHONE_PROFILE: Fetching the iPhone App ID or profile failed.'),
        ('署名証明書がありません。', 'No signing certificate.'),
        ('FWDIAG_WATCH_PREPARE: Watchの署名準備で失敗しました。', 'FWDIAG_WATCH_PREPARE: Preparing the Watch signing failed.'),
    ],
    'SideStore/Core/Operations/PipelineOperations/ResignAppOperation.swift': [
        ('iPhone用profileがありません。', 'No iPhone profile.'),
        ('Watchアプリを読み込めません。', 'Cannot read the Watch app.'),
    ],
    'Dependencies/SideSign/Sources/CodeSigning/CodeSignerAPI.swift': [
        ('WCP_SIGNED_RELATIONSHIP: Watchの親アプリIDが一致しません。', "WCP_SIGNED_RELATIONSHIP: The Watch's parent app ID does not match."),
        ('Watchの実行ファイル署名と専用profileが一致しません。インストールを停止しました。',
         'The Watch executable signature does not match its dedicated profile. Installation stopped.'),
    ],
    'Dependencies/SideSign/Sources/Models/WatchBundleSupport.swift': [
        ('Watchアプリの構成または親子IDが一致していません。元の完全版IPAを使用してください。',
         'The Watch app structure or its parent/child IDs do not match. Use the original full IPA.'),
        ('WatchのBundle IDがiPhoneアプリの配下にありません。', "The Watch bundle ID is not under the iPhone app's ID."),
        ('WatchのUDIDを入力してください。シリアル番号とは異なります。', 'Enter the Watch UDID. It is not the serial number.'),
        ('Watchの親アプリIDが一致しません。', "The Watch's parent app ID does not match."),
        ('WPF_PLATFORM（OS種別: ', 'WPF_PLATFORM (OS: '),
        ('不明または欠落', 'unknown or missing'),
        ('）', ')'),
        ('WPF_APP_ID（アプリID）', 'WPF_APP_ID (app ID)'),
        ('WPF_TEAM（チーム）', 'WPF_TEAM (team)'),
        ('WPF_DEVICE（Watch端末）', 'WPF_DEVICE (Watch device)'),
        ('WPF_EXPIRED（期限）', 'WPF_EXPIRED (expiry)'),
        ('Watch用プロファイルの検査NG: ', 'Watch profile check failed: '),
        ('。インストールを停止しました。', '. Installation stopped.'),
        ('FWDIAG_WATCH_APPID_LIST: Watch用App IDの一覧取得で失敗しました。', 'FWDIAG_WATCH_APPID_LIST: Listing the Watch App IDs failed.'),
        ('FWDIAG_WATCH_APPID_ADD: Watch用App IDの登録で失敗しました。', 'FWDIAG_WATCH_APPID_ADD: Registering the Watch App ID failed.'),
        ('Watch用App IDを取得できませんでした。', 'Could not get the Watch App ID.'),
        ('FWDIAG_WATCH_PROFILE: Watch用プロファイルの取得で失敗しました。', 'FWDIAG_WATCH_PROFILE: Fetching the Watch profile failed.'),
        ('Watch用プロファイルを取得できませんでした。', 'Could not get the Watch profile.'),
    ],
    'Dependencies/SideSign/Sources/Models/FWOSRecoveryAdvice.swift': RECOVERY,
    'Dependencies/minimuxer/DeviceGateway/DeviceGatewayAPI.swift': [
        ('Watchへの直接導入にはIDevice / Remote Pairingが必要です。', 'Direct install to the Watch requires IDevice / Remote Pairing.'),
        ('WCP_BACKEND: IDevice / Remote Pairingを選んでください。', 'WCP_BACKEND: Choose IDevice / Remote Pairing.'),
    ],
    'Dependencies/minimuxer/DeviceGateway/idevice/IdeviceGateway.swift': [
        ('Watchとのペアリングに失敗しました。Watchを解除して接続を確認してください。',
         'Pairing with the Watch failed. Unlock the Watch and check the connection.'),
        ('Watchへの導入に失敗しました。Watchの接続とペアリング設定を確認してください。',
         'Installation on Watch failed. Check the Watch connection and pairing settings.'),
        ('iPhoneのアプリは導入済みです。もう一度UpdateまたはRefreshを押すとWatchへの導入を再試行します。',
         'The iPhone app is installed. Tap Update or Refresh again to retry the Watch install.'),
        ('このWatchのペアリングをSideStoreのWatch設定で準備してください。',
         "Prepare pairing for this Watch in SideStore's Watch Support settings."),
        ('WI_INSTALLED_CLEANUP: Watchへの導入は完了しましたが、接続の終了に失敗しました。',
         'WI_INSTALLED_CLEANUP: Installed on the Watch, but closing the connection failed.'),
        ('IDevice / Remote PairingとiPhoneへのVPN接続を確認してください。',
         'Check IDevice / Remote Pairing and the VPN connection to the iPhone.'),
        ('Watchのペアリング情報をキーチェーンで利用できません。', 'The Watch pairing data is not available in the keychain.'),
        ('WCP_PROTOCOL: Remote Pairingを選んでください。', 'WCP_PROTOCOL: Choose Remote Pairing.'),
        ('WCP_SETUP_FAILED: Remote Pairingを読み直してください。', 'WCP_SETUP_FAILED: Reload the Remote Pairing file.'),
        ('WCP_NO_REPORT: 診断結果を取得できませんでした。', 'WCP_NO_REPORT: Could not get the diagnostic result.'),
    ] + RECOVERY,
}


def swift_literal(text: str) -> str:
    # Values above are written as Swift source; only quotes need escaping.
    return '"' + text.replace('"', '\\"') + '"'


def localize(text: str, pairs) -> str:
    for ja, en in pairs:
        literal = swift_literal(ja)
        if literal not in text:
            raise ValueError(f'Unexpected source: Japanese text not found: {ja[:40]}')
        text = text.replace(literal, f'fairwayText({literal}, {swift_literal(en)})')
    return text + HELPER


def apply(store: Path):
    edits = {}
    for relative, pairs in TEXTS.items():
        path = store / relative
        original = path.read_text(encoding='utf-8')
        if 'fileprivate func fairwayText(' in original:
            raise ValueError(f'English overlay already applied: {relative}')
        edits[path] = localize(original, pairs)
    for path, text in edits.items():
        path.write_text(text, encoding='utf-8', newline='\n')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: apply_english.py SIDESTORE')
    apply(Path(sys.argv[1]).resolve())
