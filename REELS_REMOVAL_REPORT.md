# Instagram 461.0.0.0.0 — Reels removal + Scroll Control settings: build and test report

## 1. Files

| Item | Value |
|---|---|
| Original supplied APK | `Instagram.apk` (untouched, SHA-256 `ff203b95843d564c02db632637ef7ffbe68a3cbc85a9cbc4e273266b91c2c29c`) |
| Why it was not used | It is only the base split of an App Bundle; it has no native libraries or density splits and cannot start on its own. |
| Patch target | Complete standalone arm64 build, `Instagram_461.0.0.0.0` (versionCode `386700054`, Meta-signed, SHA-256 `79c85203cb56e0f6a069c75bb395a9abc89f0068918863377279d334bcafbe4d`). |
| Output APK (latest) | `out/Instagram_461.0.0.0.0_scroll_control.apk` (SHA-256 `cacd007bb6e00a17d59a1437217fa14eb5e78763fbc092b540abce94ae2be3c5`, 392,752,643 bytes) |
| Previous output APK (kept) | `out/Instagram_461.0.0.0.0_reels_removed.apk` (previous build, SHA-256 `ca3957c855879fd8a7467e896bbdd812b1012d5cd3574fba9b6933606b1c58ee`) |
| Output signing | Personal test key `keys/uninsta-test.jks` (alias `uninsta`), APK Signature Scheme v2 + v3, `zipalign -f -p 4`, `apksigner verify` passed. |

Original `Instagram.apk` was not changed. No authentication, DRM, integrity check, certificate pinning, Play Integrity or anti-tamper code was bypassed. Meta's signing certificate was not copied or spoofed.

## 2. Changes in this build

### 2.1 Feed fix
| Class / method | Change |
|---|---|
| `LX/06ms.A0P(List)List` | The feed filter now drops an `LX/08AY` item only when its media `product_type` is `"clips"` (read from `LX/06zt.A09:LX/07A3;` → `LX/07A3.A7e:Ljava/lang/String;`). All other posts, photos, carousels and videos are kept. This replaces the old filter that dropped every `explore_story` item and could remove normal suggested posts. |

### 2.2 Scroll Control settings and toggles
| Class / method | Change | Toggle key / label |
|---|---|---|
| New `com.uninsta.ScrollControl` | Stores/reads SharedPreferences (`uninsta_scroll`), opens the "Scroll Control" dialog, and adds the settings button. | — |
| New `com.uninsta.ScrollControl$SaveListener` | Writes the checkbox values when the user presses Save. | — |
| `InstagramAppShell.onCreate` | Calls `ScrollControl.init(this)` to keep the application context. | — |
| `LX/0l5u.onResume` (Settings screen) | Adds a "Scroll Control" button at the bottom of the Settings and activity screen. Tapping it opens the dialog. | — |
| `LX/01jJ.A01` / `LX/01jJ.A05` | Reels tab is added back when the toggle is off. | `tab` — "Remove Reels tab" |
| `LX/00gI.A0P` (and the `LX/03in` guards that call it) | Launch guard is skipped when the toggle is off, so Reels screens open normally again. | `block` — "Block Reels screen (direct links only)" |
| `LX/083m.getItemCount`, `LX/0Cmx.A01`, `LX/0Cmx.A06` | Clamp to one item, disabled pager input and removed programmatic pager move are skipped when the toggle is off. | `single` — "Play one Reel only (no swipe or auto-next)" |
| `LX/036T.A01(ZZ)` | The early `return-void` refresh block is skipped when the toggle is off. | `refresh` — "Block Reel pull-to-refresh" |
| `LX/07iP.buildRowViewTypes` | The early `return-void` ClipsNetego block is skipped when the toggle is off. | `netego` — "Hide suggested Reels in feed" |
| `LX/06ms.A0P` | Returns the original list unchanged when the toggle is off. | `feed` — "Hide Reels in feed (keep posts and videos)" |

All six toggles are ON by default. The dialog has Save and Cancel buttons. Values persist across app restarts. A restart is needed for tab bar changes; other changes take effect the next time their code runs.

The old no-op helper `LX/06ms.A0Q` and its call in `LX/0A5s.A02` are still present; `A0Q` always returns `false`, so it changes no behavior.

Rebuilt DEX files: `classes.dex`, `classes2.dex`, `classes3.dex`, `classes4.dex`, `classes5.dex`, `classes8.dex`, `classes23.dex`.

## 3. Build steps

1. Disassemble the complete arm64 APK with baksmali in WSL (case-sensitive filesystem).
2. Apply the smali patches with `work/patch_scroll.py` (and the earlier patch scripts in `work/`).
3. Assemble the edited DEX files with `smali.jar`:
   - `java -Xmx4g -jar tools/smali.jar a -o out/classes2.dex smali461/classes2`
   - `java -Xmx4g -jar tools/smali.jar a -o out/classes3.dex smali461/classes3`
   - `java -Xmx4g -jar tools/smali.jar a -o out/classes5.dex smali461/classes5`
   - `java -Xmx4g -jar tools/smali.jar a -o out/classes8.dex smali461/classes8`
   - `java -Xmx4g -jar tools/smali.jar a -o out/classes23.dex smali461/classes23`
4. Rebuild the ZIP from the base APK with `work/rebuild_apk.py`, replacing the seven DEX entries and preserving all other entries, compression and metadata.
5. `zipalign.exe -f -p 4 patched_unaligned.apk patched_aligned.apk`
6. `apksigner.bat sign --ks keys/uninsta-test.jks --ks-pass pass:<keystore-password> --key-pass pass:<keystore-password> --v1-signing-enabled false --v2-signing-enabled true --v3-signing-enabled true --out out/Instagram_461.0.0.0.0_scroll_control.apk patched_aligned.apk`
7. `apksigner.bat verify out/Instagram_461.0.0.0.0_scroll_control.apk`

## 4. Testing on MuMuPlayer (Android 12, 900x1600, 320 dpi)

`adb install -r` succeeded. App launched to `MainTabActivity`.

| Test | Result | Evidence |
|---|---|---|
| Modified APK installs and starts | PASSED | `adb install -r` returned `Success`; `topResumedActivity` was `com.instagram.android/.activity.MainTabActivity`. |
| Feed shows normal posts and videos, not Reels | PASSED | After the feed fix, the home feed showed suggested posts and a carousel post (`dzejlaramovic`, `dacasepra`, 1/2 and 1/3 carousel markers). The feed filter only removes items whose product type is `clips`. |
| Reels tab removed from tab bar | PASSED | UI dump showed four tabs: Home, Message, Search and explore, Profile. No Reels tab. |
| Scroll Control entry visible in Settings | PASSED | Opened Profile → Options → Settings and activity. A "Scroll Control" button was present at the bottom. |
| Scroll Control dialog opens with six toggles | PASSED | Tapping the button opened a dialog with all six options checked. |
| Toggle works and persists | PASSED | Unchecked "Remove Reels tab", pressed Save, restarted the app → the Reels tab came back. Rechecked it, pressed Save, restarted → the Reels tab was gone again. |
| No crash in the main Instagram process | PASSED | No `FATAL EXCEPTION`, `VerifyError`, `ClassNotFoundException` or `NoClassDefFoundError` in logcat after launch and toggle test. |
| Pull-to-refresh in Reels viewer does not load new Reels | NOT TESTED | The toggle and early-return patch are present, but the direct Reel viewer was not re-tested in this round. |
| Direct Reel link plays one item with no swiping/fling/auto-advance | NOT TESTED | Not re-tested in this round. The "single" toggle covers `LX/083m.getItemCount`, `LX/0Cmx.A01` and `LX/0Cmx.A06`. |
| Search / Explore still loads | PASSED (previous round) | Search tab opened and showed Explore thumbnails in the previous build; not changed in this round. |

## 5. Known limitations

1. **Empty feed is still possible if the server returns only Reels.** If an account's feed contains only `clips` items, the feed will have nothing to show. On the test account, posts appeared after the fix.
2. **Profile still shows a Reels sub-tab.** The profile page has a Reels sub-tab; this was not changed in this round. The bottom tab bar no longer has a Reels tab.
3. **Restart needed for tab changes.** The tab bar list is built at startup. Other toggles are checked when their code runs.
4. **Refresh and direct-link behavior are NOT TESTED in this round.** The code paths exist and are toggled, but no runtime check was done for them here.
5. **Personal signing key.** This build is signed with a personal test key, not Meta's key. Android refuses to install it over an existing official Instagram because the signatures differ. Installing it requires uninstalling the official app, which deletes its local data. The build is not an official Instagram release.
6. **Version difference.** The original supplied APK was versionCode `386700068` (base split only). The patched complete build is versionCode `386700054`.
7. **Secondary background process.** In the earlier round, one auxiliary Instagram process logged a `DynamicAnalysis` `ExceptionInInitializerError` once at launch; the main process was not affected. Not traced further.

## 6. Files kept

- `out/Instagram_461.0.0.0.0_scroll_control.apk` — latest signed final APK.
- `out/Instagram_461.0.0.0.0_reels_removed.apk` — previous signed APK.
- `keys/uninsta-test.jks` — personal test key.
- `work/` — patch scripts and build scripts (`patch_scroll.py`, `rebuild_apk.py`, earlier scripts).
- `REELS_REMOVAL_REPORT.md` — this report.
- WSL `/root/uninsta/` — base APK, disassembly and rebuilt DEX files.
