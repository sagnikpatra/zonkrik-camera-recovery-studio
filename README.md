# ZONKRIK Camera Recovery Studio 3.1

Recover video from camcorder DVDs, import camera files and review partial results on Windows x64.

[Download the Windows ZIP](https://github.com/sagnikpatra/zonkrik-camera-recovery-studio/releases/latest/download/ZONKRIK-Camera-Recovery-Studio-win64.zip) · [Release notes and checksum](https://github.com/sagnikpatra/zonkrik-camera-recovery-studio/releases/latest)

## Windows setup

1. Download the ZIP above. The GitHub **Code** menu downloads source only. The Windows build is unsigned. To check the download, run `Get-FileHash .\ZONKRIK-Camera-Recovery-Studio-win64.zip` in PowerShell from Downloads and compare SHA-256 with the release.
2. Use **Extract All** to a new writable folder on your PC. Keep the runtime, scripts and sounds folders together. Python is included in the Windows build.
3. For video conversion and capture, follow the Windows build links on [FFmpeg's download page](https://ffmpeg.org/download.html). Extract the build and copy **ffmpeg.exe** and **ffprobe.exe** from its bin folder beside **ZONKRIK Handycam Recovery.exe**. These programs are separate downloads.
4. Start **ZONKRIK Handycam Recovery.exe**. On **DVD / saved disc**, choose a fixed local destination separate from the source. The default is D:\Downloads\Handycam Video Recovery when D: is fixed, otherwise Handycam Video Recovery under your home Videos folder.
5. Open **History / setup**. Check the free space and that both tools are present. This checks file presence only. Leave space for the disc image, extracts and converted clips.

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
- **Deleted / repair** — work on a saved image or duplicate file. PhotoRec and untrunc are optional external helpers. With Python 3.12 installed, run `python scripts/prepare_recovery_helpers.py` from the extracted folder to download them. Review the script and upstream licenses first. Publisher checksums may be unavailable.
- **Devices / drivers** — inspect Windows device status. Use only matching signed packages from the hardware manufacturer.

Recovery cannot guarantee unreadable or overwritten footage. Inferred backup scenes can overlap other recordings. Review partial clips individually.

## Run from source

Install Windows x64 Python 3.12 with Tkinter and Git. In PowerShell run

~~~powershell
git clone https://github.com/sagnikpatra/zonkrik-camera-recovery-studio.git
cd zonkrik-camera-recovery-studio
# Copy ffmpeg.exe and ffprobe.exe here as described above.
python app.py
~~~

## Test and build

~~~powershell
python -m unittest discover -s tests -v
python -m pip install -r requirements-dev.txt
.\build.ps1
~~~

Build in a clean checkout. Keep the generated runtime beside the executable. Tests use local synthetic fixtures. Hardware support depends on the camera, drive and media. See THIRD-PARTY-NOTICES.txt for dependencies. No personal recordings, settings or logs are included in the release.
