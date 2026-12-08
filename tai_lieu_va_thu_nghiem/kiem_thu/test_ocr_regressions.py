"""Regression checks for false chainages and bounded OCR work (no model needed)."""
import json
import tempfile
import unittest
from pathlib import Path

import sys
APP_DIR = Path(__file__).resolve().parents[2] / "chuong_trinh"
sys.path.insert(0, str(APP_DIR))
from unittest.mock import patch

from PIL import Image
import ocr_engine as ocr


class ChainageTests(unittest.TestCase):
    def test_ambiguous_digits_are_not_invented_chainages(self):
        for text in ('2026', 'Km404050', 'Km549500', 'Km485950',
                     'Km40+8001', '12345+900', '28-07-2026'):
            with self.subTest(text=text):
                self.assertIsNone(ocr.extract_chainage([text]))

    def test_preserve_explicit_digits(self):
        cases = {'Km549+500': 'km549+500', 'Km4549+300': 'km4549+300',
                 'Km40 + 050': 'km40+050', 'Krn48+7OO': 'km48+700',
                 'Km50+00': 'km50+000', 'Km41+50': 'km41+050',
                 '48+700': 'km48+700'}
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(ocr.extract_chainage([text]), expected)

    def test_conflicting_values_require_review(self):
        self.assertIsNone(ocr.extract_chainage(['Km39+800', 'Km89+800']))
        self.assertEqual(ocr.extract_chainage(['Km39+800', 'Km39+800']), 'km39+800')

    def test_image_decision_takes_precedence_over_unverified_lines(self):
        lines = ocr.OCRLines(['Km89+800'], candidates=['km39+800', 'km89+800'])
        self.assertIsNone(ocr.extract_chainage(lines))
        lines.chainage = 'km39+800'
        self.assertEqual(ocr.extract_chainage(lines), 'km39+800')


class LaneAliasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.abbreviations = json.loads(
            (APP_DIR / 'abbreviations.json').read_text(encoding='utf-8'))

    def test_numbered_aliases_and_existing_full_names(self):
        cases = {
            '1pt': 'L1PT', '2tt': 'L2TT', 'L1PT': 'L1PT', 'l2tt': 'L2TT',
            '1 PT': 'L1PT', 'L 2 TT': 'L2TT', '3pt': 'L3PT', '4tt': 'L4TT',
            'Làn 1 PT': 'L1PT', 'Làn 2 TT': 'L2TT', '2 phải tuyến': 'L2PT',
            '1PhaiTuyen': 'L1PT', '2TraiTuyen': 'L2TT',
            'Làn 1 trái tuyến': 'L1TT', 'Lan 2 phai Tuyen': 'L2PT',
            'Làn 1 trái': 'L1T', 'Làn 3': 'L3', 'Lair 2 tráj tuyén': 'L2TT',
        }
        for text, expected in cases.items():
            for mapping in ({}, self.abbreviations):
                with self.subTest(text=text, configured=bool(mapping)):
                    self.assertEqual(ocr.extract_lane([text], mapping)[1], expected)

    def test_direction_without_number_never_invents_a_lane(self):
        for text, expected in {
            'Phải tuyến': 'PT', 'phai tuyen': 'PT', 'PHẢI TUYẾN': 'PT',
            'Trái tuyến': 'TT', 'trai tuyen': 'TT', 'pt': 'PT', 'TT': 'TT',
            'PhaiTuyen': 'PT', 'TraiTuyen': 'TT', 'PHAITUYEN': 'PT',
            'traituyen': 'TT', 'PhảiTuyến': 'PT', 'TráiTuyến': 'TT',
        }.items():
            with self.subTest(text=text):
                self.assertEqual(ocr.extract_lane([text], self.abbreviations)[1], expected)
        self.assertEqual(ocr.extract_lane(['Phải tuyến', 'Làn 1 phải tuyến'], {})[1], 'L1PT')

    def test_alias_in_overlay_does_not_capture_chainage_or_date_digits(self):
        lines = ['28/07/2026', 'Vị trí: 2tt Km40+050']
        raw, abbr = ocr.extract_lane(lines, self.abbreviations)
        self.assertEqual((raw, abbr), ('2tt', 'L2TT'))
        self.assertEqual(ocr.build_new_filename('km40+050', None, abbr, '.jpg'), 'km40+050_L2TT.jpg')
        self.assertEqual(ocr.extract_lane(['Phải tuyến Km40+050'], {})[1], 'PT')
        self.assertEqual(ocr.extract_lane(['PhaiTuyen Km40+050'], {})[1], 'PT')
        self.assertEqual(ocr.extract_lane(['TraiTuyen'], {})[1], 'TT')
        for text in ('Km40+050', '28/07/2026', 'abc1ptxyz', '1ptabc', 'Km40+1pt', 'TT Hà Nội',
                     'abcPhaiTuyen', 'TraiTuyenabc'):
            with self.subTest(text=text):
                self.assertEqual(ocr.extract_lane([text], self.abbreviations), (None, None))

    def test_configured_mappings_are_respected(self):
        self.assertEqual(ocr.extract_lane(['1pt'], {'1pt': 'CUSTOM'})[1], 'CUSTOM')
        self.assertEqual(ocr.extract_lane(['Phải tuyến'], {'Phải tuyến': 'RIGHT'})[1], 'RIGHT')
        for text, expected in {'Lề phải': 'LP', 'le trai': 'LT', 'nb': 'NB', 'LP': 'LP'}.items():
            with self.subTest(text=text):
                self.assertEqual(ocr.extract_lane([text], self.abbreviations)[1], expected)


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'input.png'
        Image.new('RGB', (800, 1000), 'white').save(self.path)
        self.item = ([[20, 20], [250, 20], [250, 60], [20, 60]], 'Km39+800', .95)

    def test_success_reads_one_region_for_all_fields(self):
        with patch.object(ocr, '_read_region', return_value=[self.item]) as detect, \
             patch.object(ocr, '_verify_chainage', return_value=('km39+800', {'km39+800'})):
            result = ocr.extract_all(str(self.path), {})
        self.assertIsNone(result['error'])
        self.assertEqual(result['chainage'], 'km39+800')
        self.assertEqual(detect.call_count, 1)

    def test_empty_image_has_only_two_region_calls(self):
        with patch.object(ocr, '_read_region', return_value=[]) as detect:
            result = ocr.extract_all(str(self.path), {})
        self.assertIsNone(result['chainage'])
        self.assertEqual(detect.call_count, 2)

    def test_lower_or_left_overlay_is_not_excluded(self):
        with patch.object(ocr, '_read_region', side_effect=[[], [self.item]]) as detect, \
             patch.object(ocr, '_verify_chainage', return_value=('km39+800', {'km39+800'})):
            result = ocr.extract_all(str(self.path), {})
        self.assertEqual(result['chainage'], 'km39+800')
        self.assertEqual(detect.call_args_list[-1].args[0].size, (800, 1000))

    def test_uncertain_km_keeps_other_fields_and_raw_evidence(self):
        date = (self.item[0], '28 July 2026', .99)
        lane = (self.item[0], 'Lan 1 trai tuyen', .99)
        with patch.object(ocr, '_read_region', return_value=[date, lane, self.item]), \
             patch.object(ocr, '_verify_chainage', return_value=(None, {'km39+800', 'km89+800'})):
            result = ocr.extract_all(str(self.path), {})
        self.assertIsNone(result['chainage'])
        self.assertEqual(result['date'], '28-07-2026')
        self.assertEqual(result['lane_abbr'], 'L1TT')
        self.assertIn('Km39+800', result['lines'])
        self.assertIsNotNone(result['review_reason'])

    def test_disagreeing_recognitions_are_not_first_match_wins(self):
        item = (*self.item[:2], .95)
        readings = [[(self.item[0], 'Km89+800', .95)]] * 3
        with patch.object(ocr, 'get_reader') as reader:
            reader.return_value.recognize.side_effect = readings
            value, candidates = ocr._verify_chainage(Image.new('RGB', (800, 1000)), item)
        self.assertIsNone(value)
        self.assertEqual(candidates, {'km39+800', 'km89+800'})

    def test_clear_agreement_stops_extra_recognition(self):
        with patch.object(ocr, 'get_reader') as reader:
            reader.return_value.recognize.return_value = [self.item]
            value, candidates = ocr._verify_chainage(Image.new('RGB', (800, 1000)), self.item)
        self.assertEqual(value, 'km39+800')
        self.assertEqual(candidates, {'km39+800'})
        self.assertEqual(reader.return_value.recognize.call_count, 1)

    def test_confident_conflicting_contrast_reads_require_review(self):
        unreadable = (self.item[0], 'Km???', .1)
        with patch.object(ocr, 'get_reader') as reader:
            reader.return_value.recognize.side_effect = [
                [(self.item[0], 'Km39+800', .99)],
                [(self.item[0], 'Km89+800', .97)],
                [(self.item[0], 'Km39+800', .98)],
            ]
            value, candidates = ocr._verify_chainage(Image.new('RGB', (800, 1000)), unreadable)
        self.assertIsNone(value)
        self.assertEqual(candidates, {'km39+800', 'km89+800'})

    def test_layout_cache_reads_fresh_values(self):
        session = ocr.OCRSession()
        session.size = (800, 1000)
        session.boxes = [[400, 790, 10, 50], [450, 790, 60, 100], [500, 790, 110, 150]]
        fresh_items = [(self.item[0], '29 Jul 2026', .99),
                       (self.item[0], 'Lan 2 phai tuyen', .99),
                       (self.item[0], 'Km50+350', .99)]
        with patch.object(ocr, 'get_reader') as reader, \
             patch.object(ocr, '_read_region', return_value=[fresh_items[2]]), \
             patch.object(ocr, '_verify_chainage', return_value=('km50+350', {'km50+350'})):
            reader.return_value.recognize.return_value = fresh_items[:2]
            result = session.read(Image.new('RGB', session.size))
        self.assertEqual(result.chainage, 'km50+350')
        self.assertEqual(ocr.extract_date(result), '29-07-2026')
        self.assertEqual(ocr.extract_lane(result, {})[1], 'L2PT')
        self.assertEqual(session.layout_hits, 1)

    def test_layout_cache_rejects_missing_anchors(self):
        session = ocr.OCRSession()
        session.size = (800, 1000)
        session.boxes = [[400, 790, 10, 50]] * 3
        with patch.object(ocr, 'get_reader') as reader:
            reader.return_value.recognize.return_value = [self.item] * 3
            self.assertIsNone(session.read(Image.new('RGB', session.size)))
        self.assertIsNone(session.read(Image.new('RGB', (400, 500))))
        self.assertEqual(session.layout_hits, 0)


if __name__ == '__main__':
    unittest.main()
