# Takvimdeki gönderileri 1080x1350 JPEG olarak çizer: python3 render.py [no ...]
import asyncio, json, sys, pathlib
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
async def main(only):
    data = json.load(open(D / "takvim.json", encoding="utf-8"))["gonderiler"]
    (D / "gorseller").mkdir(exist_ok=True)
    async with async_playwright() as p:
        br = await p.chromium.launch()
        pg = await br.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto((D / "sablon.html").as_uri()); await pg.evaluate("window.hazir")
        for g in data:
            if only and g["no"] not in only: continue
            await pg.evaluate("p => window.ciz(p)", g); await pg.evaluate("document.fonts.ready")
            await pg.screenshot(path=str(D / "gorseller" / f"{g['no']:02d}.jpg"), type="jpeg", quality=92)
        if not only:
            await pg.set_viewport_size({"width": 1080, "height": 1080})
            await pg.evaluate("window.profil()")
            await pg.screenshot(path=str(D / "gorseller" / "profil.png"))
        await br.close()
asyncio.run(main({int(x) for x in sys.argv[1:]}))
