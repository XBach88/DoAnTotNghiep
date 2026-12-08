"""Reproducible, read-only OCR benchmark; writes reports, never changes photos."""
import argparse
import hashlib
import json
import subprocess
import time
import types
from pathlib import Path

import sys
APP_DIR = Path(__file__).resolve().parents[2] / "chuong_trinh"
sys.path.insert(0, str(APP_DIR))

from PIL import Image, ImageDraw, ImageOps


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--folder', type=Path)
    parser.add_argument('--manifest', type=Path, help='JSON array of input image paths')
    parser.add_argument('--labels', type=Path, default=Path(__file__).with_name('benchmark_ground_truth.json'))
    parser.add_argument('--engine', choices=['original', 'current'], default='current')
    parser.add_argument('--engine-file', type=Path, help='Saved engine source for a reproducible comparison')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--limit', type=int, default=80)
    parser.add_argument('--threads', type=int)
    parser.add_argument('--trace-reads', action='store_true', help='Include recognizer outputs for error analysis')
    parser.add_argument('--sheets', action='store_true')
    parser.add_argument('--sheets-only', action='store_true')
    args = parser.parse_args()
    import ocr_engine as current
    import torch
    if args.threads:
        torch.set_num_threads(args.threads)
    engine = current
    source_code = Path(current.__file__).read_bytes()
    if args.engine_file or args.engine == 'original':
        engine = types.ModuleType('original_ocr')
        code = (args.engine_file.read_text(encoding='utf-8') if args.engine_file else
                subprocess.check_output(['git', 'show', 'HEAD:ocr_engine.py']).decode('utf-8'))
        source_code = code.encode('utf-8')
        exec(compile(code, str(args.engine_file or 'HEAD:ocr_engine.py'), 'exec'), engine.__dict__)
    if args.manifest:
        files = [Path(path) for path in json.loads(args.manifest.read_text(encoding='utf-8'))][:args.limit]
    elif args.folder:
        files = sorted(p for p in args.folder.iterdir() if p.suffix.lower() in {'.jpg', '.jpeg', '.png'})[:args.limit]
    else:
        root = Path('C:/Users/Admin/Desktop/bi\u00ean t\u1eadp l\u1ea1i')
        files = []
        for day in ('13. Ngay 28-7', '14. Ngay 29-7'):
            photos = sorted((root / day / day / '1').glob('*.jpg'))
            files.extend(photos[:args.limit // 2])
    if not files:
        raise SystemExit('No benchmark photos found')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.sheets or args.sheets_only:
        for start in range(0, len(files), 10):
            sheet = Image.new('RGB', (1000, 1000), 'white')
            draw = ImageDraw.Draw(sheet)
            for i, path in enumerate(files[start:start + 10]):
                with Image.open(path) as source:
                    img = ImageOps.exif_transpose(source).convert('RGB')
                # Diagnostic contact sheet, not an OCR input.
                roi = img.crop((int(img.width * .5), int(img.height * .235), img.width, int(img.height * .355)))
                roi.thumbnail((495, 175))
                x, y = (i % 2) * 500, (i // 2) * 200
                sheet.paste(roi, (x, y + 22))
                draw.text((x + 4, y + 3), f'{start+i:02d}: {path.name[:13]}', fill='black')
            sheet.save(args.output.parent / f'sheet_{start:02d}.jpg')
    if args.sheets_only:
        return
    with open(APP_DIR / 'abbreviations.json', encoding='utf-8') as handle:
        abbreviations = json.load(handle)
    started = time.perf_counter()
    reader = engine.get_reader()
    load_seconds = time.perf_counter() - started
    reads = []
    if args.trace_reads:
        recognize = reader.recognize
        def traced_recognize(*positional, **keywords):
            results = recognize(*positional, **keywords)
            reads.append([(text, float(conf)) for _, text, conf in results])
            return results
        reader.recognize = traced_recognize
    rows = []
    session = engine.OCRSession() if hasattr(engine, 'OCRSession') else None
    started = time.perf_counter()
    for index, path in enumerate(files):
        reads.clear()
        before = time.perf_counter()
        result = engine.extract_all(str(path), abbreviations, session=session) if session is not None else engine.extract_all(str(path), abbreviations)
        rows.append(dict(index=index, path=str(path), seconds=time.perf_counter()-before, **result))
        if args.trace_reads:
            rows[-1]['recognizer_reads'] = list(reads)
        if (index + 1) % 10 == 0:
            hits = session.layout_hits if session is not None else 0
            misses = session.layout_misses if session is not None else {}
            print(f'{args.engine}: {index+1}/{len(files)}, {time.perf_counter()-started:.1f}s, layout hits={hits}, misses={misses}', flush=True)
    report = dict(engine=args.engine, source_sha256=hashlib.sha256(source_code).hexdigest(),
                  threads=torch.get_num_threads(), load_seconds=load_seconds,
                  scan_seconds=time.perf_counter()-started, rows=rows)
    report['layout_hits'] = session.layout_hits if session is not None else 0
    labels = json.loads(args.labels.read_text(encoding='utf-8'))
    truth = labels['chainage']
    labelled = [row for row in rows if Path(row['path']).name[:13] in truth]
    report['labelled_count'] = len(labelled)
    report['correct'] = sum(row['chainage'] == truth[Path(row['path']).name[:13]] for row in labelled)
    report['wrong'] = sum(bool(row['chainage']) and row['chainage'] != truth[Path(row['path']).name[:13]] for row in labelled)
    report['blank'] = sum(not row['chainage'] for row in labelled)
    report['errors'] = sum(bool(row.get('error')) for row in rows)
    report['seconds_per_image'] = report['scan_seconds'] / len(rows)
    for field in ('date', 'lane_abbr'):
        report[field + '_correct'] = sum(
            row[field] == values[field]
            for row in labelled
            for prefix, values in labels['fields_by_prefix'].items()
            if Path(row['path']).name.startswith(prefix)
        )
    report['all_fields_correct'] = sum(
        row['chainage'] == truth[Path(row['path']).name[:13]]
        and all(row[field] == values[field] for field in ('date', 'lane_abbr'))
        for row in labelled
        for prefix, values in labels['fields_by_prefix'].items()
        if Path(row['path']).name.startswith(prefix)
    )
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({key: value for key, value in report.items() if key != 'rows'}), flush=True)
    print('With chainage:', sum(bool(row['chainage']) for row in rows), '/', len(rows), flush=True)


if __name__ == '__main__':
    main()
