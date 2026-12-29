"""Stage a fresh Windows installer payload. Run after build.ps1."""
import hashlib, json, shutil, sys, tarfile, zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
work = root / 'work'
stage = work / 'offline'
package = work / 'build/package/ZONKRIK Handycam Recovery'
stage.mkdir(exist_ok=False)


def verify(path, digest):
    with path.open('rb') as f:
        if hashlib.file_digest(f, 'sha256').hexdigest() != digest:
            raise ValueError(f'Unexpected checksum for {path}')


for name, digest in {
    'ffmpeg.exe': 'ad8f211bc894755e0061c55ab280ae00e8d3d4f15a8cc4372b24cfa247b5942e',
    'ffprobe.exe': '9df3b0b5275e830961df6d94e1f7a71121a7abd5ff708e9fec8a0b6084a55015'
}.items():
    verify(root / name, digest)
    shutil.copy2(root / name, stage)
shutil.copytree(package / 'runtime', stage / 'runtime')
shutil.copy2(package / 'ZONKRIK Handycam Recovery.exe', stage)
shutil.copy2(Path(sys.base_prefix) / 'LICENSE.txt', stage / 'Python-LICENSE.txt')
for item in ('scripts/catalog_signature.ps1', 'scripts/portable_camera.ps1',
             'tools/download_manifest.json', 'sounds/success.wav', 'sounds/failure.wav',
             'sounds/partial.wav', 'sounds/README.txt', 'THIRD-PARTY-NOTICES.txt', 'FFmpeg-LICENSE.txt'):
    (stage / item).parent.mkdir(exist_ok=True)
    shutil.copy2(root / item, stage / item)
for record in json.loads((root / 'tools/download_manifest.json').read_text()):
    tool = record['tool']
    archive = work / 'downloads' / (tool + '.zip')
    verify(archive, record['sha256'])
    dest = stage / 'tools' / tool
    dest.mkdir()
    with zipfile.ZipFile(archive) as z:
        for member in z.namelist():
            name = Path(member).name.lower()
            if tool == 'photorec':
                keep = name in ('photorec_win.exe','copying.txt','authors.txt','version.txt') or (
                    name.startswith('cyg') and name.endswith('.dll'))
            else:
                keep = name == 'untrunc.exe' or name.endswith('.dll')
            if keep:
                (dest / name).write_bytes(z.read(member))
    assert (dest / ('photorec_win.exe' if tool == 'photorec' else 'untrunc.exe')).is_file()
for archive, license_name, output in [
    ('untrunc-9d86ec9.tar.gz', 'COPYING', 'COPYING.txt'),
    ('FFmpeg-3.3.4.tar.xz', 'COPYING.LGPLv2.1', 'LGPL-2.1.txt')]:
    with tarfile.open(work / 'sources' / archive) as t:
        member = next(m for m in t if m.name.endswith('/' + license_name) and m.isfile())
        (stage / 'tools/untrunc' / output).write_bytes(t.extractfile(member).read())
