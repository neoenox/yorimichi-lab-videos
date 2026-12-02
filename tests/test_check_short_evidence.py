"""根拠ゲートが各シーンの claim 参照を検査することを確認する。"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import check_short_evidence as checker  # noqa: E402


class SceneEvidenceTests(unittest.TestCase):
    def check_spec(self, scene):
        data = {
            'claims': [{
                'id': 'c1',
                'statement': '確認済みの主張',
                'source_type': 'primary',
                'source_url': 'https://example.go.jp/source',
                'evidence_note': '一次資料の該当箇所を確認した',
            }],
            'scenes': [scene],
            'needs_research': [],
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'spec.json'
            path.write_text(json.dumps(data), encoding='utf-8')
            return checker.check_spec(path)

    def test_scene_without_claim_requires_evidence_id(self):
        issues = self.check_spec({'text': '事実を述べる', 'claim_ids': []})
        self.assertTrue(any(level == 'ERROR' and 'claim_ids が無い' in message
                            for level, message in issues), issues)

    def test_scene_rejects_unknown_claim_id(self):
        issues = self.check_spec({'text': '事実を述べる', 'claim_ids': ['missing']})
        self.assertTrue(any(level == 'ERROR' and '存在しない claim_id' in message
                            for level, message in issues), issues)

    def test_end_card_flag_does_not_require_claim(self):
        issues = self.check_spec({'text': '', 'end': True})
        self.assertFalse(any(level == 'ERROR' and 'claim_ids が無い' in message
                             for level, message in issues), issues)


if __name__ == '__main__':
    unittest.main()
