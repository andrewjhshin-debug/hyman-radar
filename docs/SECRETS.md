# Firebase 웹 apiKey 관리

## 지금 상태

- 화면은 `app_template.html` → `make_app.py` → `app.html` → gh-pages `index.html` 로 배포됩니다(자동 갱신은 `.github/workflows/update.yml`).
- apiKey 값은 **저장소 파일에 없습니다.** 빌드할 때 `FB_API_KEY` 환경변수(CI 에서는 저장소 시크릿) 또는 `firebase_key.txt`(로컬, `.gitignore` 에 들어 있음)에서 채웁니다.
- 값이 없으면 빌드는 그대로 되고 **로그인만 꺼집니다**(화면·시세·설정 저장은 정상).

## 저장소 시크릿 설정 (한 번만, 병합 전에)

1. GitHub 저장소 → Settings → Secrets and variables → Actions → New repository secret
2. Name: `FB_API_KEY`
3. Secret: Firebase 콘솔(프로젝트 `hyman-radar`)의 웹 API 키 값

로컬에서 빌드할 때는 저장소 폴더에 `firebase_key.txt` 파일을 만들고 키 한 줄만 넣으면 됩니다(커밋되지 않음).

## 워크플로에 시크릿 전달 (한 줄, 직접 넣어야 함)

`.github/workflows/update.yml` 의 `run` 잡 `env:` 에 아래 한 줄이 있어야 CI 빌드에 키가 들어갑니다.
이 줄이 없으면 자동 갱신 화면은 뜨지만 로그인이 꺼진 채로 배포됩니다.

```yaml
    env:
      GH_TOKEN: ${{ github.token }}
      FB_API_KEY: ${{ secrets.FB_API_KEY }}
```

순서: ① 저장소 시크릿 `FB_API_KEY` 추가 → ② 워크플로에 위 한 줄 추가 → ③ 이 PR 병합.

## 키 교체 — 노출된 예전 키 폐기

1. Google Cloud Console → APIs & Services → Credentials → 해당 API 키 선택
2. **API restrictions**: Identity Toolkit API, Cloud Firestore API 만 허용(다른 Google API 차단)
3. **Application restrictions**: HTTP referrers → `https://andrewjhshin-debug.github.io/hyman-radar/*` (개발용 `http://localhost*` 는 선택)
4. Firebase Console → Authentication → Settings → Authorized domains 에 `andrewjhshin-debug.github.io` 가 있는지 확인
5. 새 키로 바꿀 때는 **제한을 먼저 걸고 → 저장소 시크릿 `FB_API_KEY` 를 새 값으로 바꾸고 → 예전 키를 삭제**합니다.
   예전 키를 먼저 지우면 다음 화면 갱신부터 로그인이 죽습니다.

## 알아 둘 점

- Firebase 웹 apiKey 는 브라우저로 내려가는 **공개 식별자**입니다. gh-pages 로 배포되는 `index.html` 안에는 빌드 후에도 키 문자열이 들어갑니다(클라이언트 앱이라 숨길 수 없음).
  그래서 이 저장소 쪽 조치는 "소스와 커밋 기록에 키를 새로 남기지 않기" 위한 것이고, 실제 방어는 위의 API·리퍼러 제한과 Firestore 보안 규칙입니다.
- 같은 이유로 GitHub 시크릿 스캐닝 경고가 gh-pages 푸시에서 다시 뜰 수 있습니다. 위 제한을 걸어 두었다면 그 키는 남용될 수 없는 상태이므로, 경고는 확인 후 "revoked/restricted" 사유로 닫으면 됩니다.
- 공개 `main` 의 과거 커밋 `9d93bab528c03c568a055a33084dd767b9eb01af`(2026-12-17)에 예전 키가 그대로 남아 있습니다. 기록을 다시 쓰지 않는 한 지워지지 않으므로, 예전 키는 반드시 폐기하거나 위 제한을 걸어야 합니다.
