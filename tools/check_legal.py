"""고지 연결·출시 확인 기록 검사. 법적 적합성을 인증하지 않는다."""
from pathlib import Path
import json, sys
root=Path(__file__).resolve().parents[1]
s=(root/'app_template.html').read_text(encoding='utf-8')
required=('notice','terms','privacy','data')
for key in required:
    assert f'data-legal="{key}"' in s, key
assert '모델 추정 · 가격·시점 보장 없음' in s
assert '과거 유사도 · 적중률 아님' in s
assert "startsWith('hr_')" in s and 'localStorage.clear(' not in s
assert '.legal-sheet{z-index:35}' in s
config=json.loads((root/'commercial_release.json').read_text(encoding='utf-8'))
if '--release' in sys.argv:
    missing=[key for key, value in config['checks'].items() if not (value.get('approved') is True and all(value.get(k) for k in ('evidence_reference','reviewed_by','reviewed_at')))]
    if missing:
        print('상업 출시 확인 미완료: '+', '.join(missing))
        raise SystemExit(1)
print('고지 연결 검사 통과. 법적 적합성 인증 아님.')
