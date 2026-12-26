# Abdulrahman Wali — Portfolio

Live site: **https://abdulrahman-wali.pages.dev** (English) · **https://abdulrahman-wali.pages.dev/ar/** (العربية)

A plain static portfolio (HTML/CSS/JS, Arabic RTL + English LTR, light/dark). No framework, no backend, no tracking. Hosted free on Cloudflare Pages.

## Structure
```
site/          the published website (upload this folder's contents to Cloudflare Pages)
src/build.py   generator — all English/Arabic text lives here
src/test_site.py  local browser tests (Playwright)
src/og/        source for the social preview images
```

## Update the site
1. Edit the text in `src/build.py` (projects are in the list `P`).
2. Build (the contact email is passed at build time):
   - PowerShell: `$env:PORTFOLIO_EMAIL = "abdulrahmanwali.business@gmail.com"; python src/build.py`
3. Optional test: `pip install playwright && playwright install chromium && python src/test_site.py`
4. Deploy: Cloudflare dashboard → Workers & Pages → `abdulrahman-wali` → **Create deployment** → upload the contents of `site/`.
5. Commit the changes to this repository.

---

## تحديث الموقع (بالعربية)
1. عدّل النصوص في `src/build.py` (المشاريع في القائمة `P`).
2. ابنِ الموقع: `$env:PORTFOLIO_EMAIL = "abdulrahmanwali.business@gmail.com"; python src/build.py`
3. ارفع محتويات مجلد `site` من لوحة Cloudflare: Workers & Pages ← abdulrahman-wali ← Create deployment.
4. احفظ التعديلات في هذا المستودع.

© 2026 Abdulrahman Wali. TARABUT content © 2026 Team RAQI — all rights reserved.
