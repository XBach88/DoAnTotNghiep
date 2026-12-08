"""Compare OCR engines on identical images, alternating order, sharing one model."""
import argparse
import hashlib
import json
import time
import types
from pathlib import Path

import sys
APP_DIR = Path(__file__).resolve().parents[2] / "chuong_trinh"
sys.path.insert(0, str(APP_DIR))

import ocr_engine as current


def score(rows, labels):
    truth = labels['chainage']
    labelled = [r for r in rows if Path(r['image_path']).name[:13] in truth]
    result = {
        'images': len(rows),
        'labelled_count': len(labelled),
        'scan_seconds': sum(r['seconds'] for r in rows),
        'correct': sum(r['chainage'] == truth[Path(r['image_path']).name[:13]] for r in labelled),
        'wrong': sum(bool(r['chainage']) and r['chainage'] != truth[Path(r['image_path']).name[:13]] for r in labelled),
        'blank': sum(not r['chainage'] for r in labelled),
        'errors': sum(bool(r.get('error')) for r in rows),
    }
    result['seconds_per_image'] = result['scan_seconds'] / max(len(rows), 1)
    field_rows = [(r, expected) for r in labelled
                  for prefix, expected in labels.get('fields_by_prefix', {}).items()
                  if Path(r['image_path']).name.startswith(prefix)]
    result['field_labelled_count'] = len(field_rows)
    for field in ('date', 'lane_abbr'):
        result[field + '_correct'] = sum(r[field] == expected[field] for r, expected in field_rows)
    result['all_fields_correct'] = sum(
        r['chainage'] == truth[Path(r['image_path']).name[:13]]
        and all(r[field] == expected[field] for field in ('date', 'lane_abbr'))
        for r, expected in field_rows)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', type=Path, required=True)
    parser.add_argument('--inputs', type=Path, required=True, help='JSON path array or previous benchmark report')
    parser.add_argument('--labels', type=Path, default=Path(__file__).with_name('benchmark_ground_truth.json'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    baseline = types.ModuleType('baseline_ocr')
    source = args.baseline.read_text(encoding='utf-8')
    exec(compile(source, str(args.baseline), 'exec'), baseline.__dict__)
    inputs = json.loads(args.inputs.read_text(encoding='utf-8'))
    paths = [r['path'] for r in inputs['rows']] if isinstance(inputs, dict) else inputs
    if not paths:
        raise SystemExit('No input photos')
    labels = json.loads(args.labels.read_text(encoding='utf-8'))
    abbreviations = json.loads((APP_DIR / 'abbreviations.json').read_text(encoding='utf-8'))
    start = time.perf_counter()
    baseline._reader = current.get_reader()
    load_seconds = time.perf_counter() - start
    engines = {'before': baseline, 'after': current}
    sessions = {name: engine.OCRSession() for name, engine in engines.items()}
    rows = {name: [] for name in engines}
    for index, path in enumerate(paths):
        order = ('before', 'after') if index % 2 == 0 else ('after', 'before')
        for name in order:
            start = time.perf_counter()
            result = engines[name].extract_all(path, abbreviations, session=sessions[name])
            rows[name].append(dict(index=index, seconds=time.perf_counter()-start, **result))
        if (index + 1) % 10 == 0:
            print(json.dumps({'processed': index+1, **{name: score(data, labels) for name, data in rows.items()}}), flush=True)
    import torch
    report = {'model_load_seconds': load_seconds, 'threads': torch.get_num_threads(),
              'method': 'Alternating engines per image, shared loaded model, independent scan sessions.'}
    for name, code in [('before', source.encode('utf-8')), ('after', Path(current.__file__).read_bytes())]:
        report[name] = dict(source_sha256=hashlib.sha256(code).hexdigest(),
                            **score(rows[name], labels), rows=rows[name])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({name: score(data, labels) for name, data in rows.items()}), flush=True)


if __name__ == '__main__':
    main()
