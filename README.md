# ZONKRIK Camera Recovery Studio 3.1.1

Recover camcorder DVDs, import camera files and capture tapes on Windows 10 and 11 x64.

## [Download the all-in-one Windows installer](https://github.com/sagnikpatra/zonkrik-camera-recovery-studio/releases/latest/download/ZONKRIK-Camera-Recovery-Studio-Setup-x64.exe)

1. Download **ZONKRIK-Camera-Recovery-Studio-Setup-x64.exe**. You only need this file.
2. Run Setup and follow the prompts. It installs offline for your Windows account.
3. Click **Finish** to launch or open **ZONKRIK Camera Recovery Studio** from Start or the desktop.

Includes Python, Tk, FFmpeg, FFprobe, PhotoRec, untrunc, runtime libraries and result sounds. No extra downloads or extraction required. Compatible hardware and Windows drivers are still required. Some device operations require administrator access.

The installer is unsigned. Windows may show a publisher warning. Check the [release checksum](https://github.com/sagnikpatra/zonkrik-camera-recovery-studio/releases/latest) against the SHA-256 from PowerShell Get-FileHash.

Choose a fixed local destination separate from the source. The default is D:\Downloads\Handycam Video Recovery when D: is fixed, otherwise Handycam Video Recovery under your home Videos folder. **History / setup** shows free space and checks for FFmpeg and FFprobe. Keep recovered files outside the installation folder. Uninstall through Windows Settings → Apps.

## Recover a DVD

1. Use a tray drive compatible with the disc size. Seat the mini DVD on its hub. Decline any Windows request to format it.
2. Select the writer on **DVD / saved disc**, click **Refresh**, then **Detect Disc**. If no medium appears, check a known readable disc in the same drive. Software needs the drive to return readable sectors.
3. Click **Recover Videos**. Keep the drive connected until completion. Use **Stop** for an orderly interruption.
4. Choose **Open results** to inspect the new folder. Keep original images and logs. Partial clips can have gaps. A failed run may still contain useful raw data.
5. For an interrupted image, choose **Recover from a saved / interrupted copy** and select the run folder. Missing bytes may require a new physical read.

## Review previous attempts

Select the parent output folder on the DVD tab, then open **History / setup**. Search by folder or status. **Needs attention** hides completed reports. Double-click a row to open its folder. **Export filtered CSV** saves the visible rows to a new file. Refresh after a job ends. Only immediate subfolders containing recovery_report.json are listed. Counts reflect saved reports, not a fresh playback check or unique recordings. Keep exports and diagnostic logs private.

## Other sources

- **Camera / cards** — select a source folder, card or supported portable camera. Preserve originals before conversion. Never save recovered files onto the source card.
- **Tape capture** — connect compatible playback and capture hardware, select the input and format, then play the tape and capture in real time.
- **Deleted / repair** — work on a saved image or duplicate file. PhotoRec and untrunc are included in the installer.
- **Devices / drivers** — inspect Windows device status. Use only matching signed packages from the hardware manufacturer.

Recovery cannot guarantee unreadable or overwritten footage. Inferred backup scenes can overlap other recordings. Review partial clips individually.

## Run from source

Install Windows x64 Python 3.12 with Tkinter and Git. In PowerShell run

~~~powershell
git clone https://github.com/sagnikpatra/zonkrik-camera-recovery-studio.git
cd zonkrik-camera-recovery-studio
# Copy ffmpeg.exe and ffprobe.exe here from a Windows FFmpeg build.
python scripts/prepare_recovery_helpers.py
python app.py
~~~

## Test and build

~~~powershell
python -m unittest discover -s tests -v
python -m pip install -r requirements-dev.txt
.\build.ps1
~~~

Build in a clean checkout. Keep the generated runtime beside the executable. Tests use local synthetic fixtures. Hardware support depends on the camera, drive and media. See THIRD-PARTY-NOTICES.txt for dependencies. No personal recordings, settings or logs are included in the release.

## Building the installer

Use a clean build directory and Inno Setup 6.7.4. Place the [Gyan 8.1.2 full build](https://github.com/GyanD/codexffmpeg/releases/tag/8.1.2) binaries in the project root, the pinned photorec.zip and untrunc.zip in work/downloads, and untrunc-9d86ec9.tar.gz and FFmpeg-3.3.4.tar.xz from the release in work/sources for license extraction. Verify the helper manifest against the committed copy. After build.ps1 run the following commands.

~~~powershell
python scripts/stage_installer.py
ISCC.exe installer.iss
~~~

The installer is written to work/installer. Source archives on the release page are for developers only.
