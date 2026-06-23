from pathlib import Path

ROOT = Path(__file__).resolve().parent
IMAGE_EXTS = {'.png', '.jpg', '.jpeg', '.webp'}
AUDIO_EXTS = {'.mp3', '.m4a', '.wav'}


def has_standard_file(folder: Path, prefix: str, exts: set[str]) -> bool:
    return any(
        path.is_file()
        and path.name.lower().startswith(f'{prefix}.')
        and path.suffix.lower() in exts
        for path in folder.iterdir()
    ) if folder.exists() else False


def report(ok: bool, message: str) -> int:
    if ok:
        print(f'[通过] {message}')
        return 0
    print(f'[缺失] {message}')
    return 1


def main() -> int:
    problems = 0

    problems += report((ROOT / 'index.html').is_file(), '根目录 index.html 存在')
    problems += report((ROOT / 'assets' / 'style.css').is_file(), 'assets/style.css 存在')
    problems += report((ROOT / 'nfc_links.csv').is_file(), 'nfc_links.csv 存在')

    for i in range(1, 18):
        number = f'{i:02d}'
        folder = ROOT / 'cards' / number
        if not folder.exists():
            problems += report(False, f'cards/{number} 文件夹存在')
            continue

        problems += report(True, f'cards/{number} 文件夹存在')
        problems += report((folder / 'index.html').is_file(), f'cards/{number}/index.html 存在')
        problems += report(has_standard_file(folder, 'image', IMAGE_EXTS), f'cards/{number} 有 image.* 标准图片')
        problems += report(has_standard_file(folder, 'audio', AUDIO_EXTS), f'cards/{number} 有 audio.* 标准音频')

    if problems:
        print(f'检查完成：发现 {problems} 个问题，请按上方提示处理。')
        return 1

    print('检查完成：所有必需文件都存在。')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
