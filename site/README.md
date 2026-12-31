# World Formula landing page

For the legacy standalone template only, preview with `python3 -m http.server 8000 --bind 127.0.0.1` and visit http://127.0.0.1:8000/. The page fetches the principle catalog, two study cards and the historical score CSV over HTTP. It uses no external scripts or tracking.

The optional standalone preview can be built with `python3 site/export.py /tmp/world-formula.html`. Regenerate it after updating the data. Cinzel is bundled under the SIL Open Font License in OFL.txt.

## Three.js edition

Build both Pages routes with `python3 site/build_public.py /tmp/wf-public` (choose a fresh output directory), then run `python3 -m http.server 8000 --bind 127.0.0.1 --directory /tmp/wf-public`. Open [the homepage](http://127.0.0.1:8000/) for the WebGL 2 Earth followed by the three original images (also available at three.html). [classic.html](http://127.0.0.1:8000/classic.html) retains the original image carousel. Both use the same language selector. Three.js r170 is bundled locally under the MIT license in cosmos/LICENSE.

The language selector remembers the locale locally. Use `?lang=zh-Hant`, `?lang=en`, `?lang=ja` or `?lang=ko` to override it on load. When adding principles, include all four translations in principles/candidates.json and run `python3 skills/find-rules/scripts/rules.py sync`. Check the controls and open panels across all four locales on desktop and mobile. The homepage advances every eight seconds and supports horizontal swipes. Reduced motion disables autoplay and transitions. The classic carousel stays manual.
