"""NUI smoke-test using a mocked RedM bridge. Requires playwright + Chromium.
Does not contact a game server or perform any real in-game operation.
"""
from pathlib import Path
import json
import os
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
out = Path(os.environ.get("SPOONER_PREVIEW_DIR", "/tmp/forgeped-spooner-preview"))
out.mkdir(parents=True, exist_ok=True)
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args): pass
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler,directory=str(root / "ui")))
threading.Thread(target=server.serve_forever, daemon=True).start()

obj = ["p_crate001x","p_barrel01x","p_woodbench01x","p_lantern09x","p_chair01x","p_table01x","p_cabinet01x","p_fence01x"] + [f"p_test_object_{i:04d}" for i in range(405)]
db = {str(i):{"name":name,"exists":True,"type":3,"placedAt":order} for i, name, order in [(103,"p_barrel01x",2),(101,"p_crate001x",1),(104,"p_lantern09x",3),(106,"p_table01x",4),(109,"p_chair01x",5)]}
resp = {"peds":json.dumps(["cs_abigailroberts","cs_valvesitor","mp_male","mp_female"])}
for field, vals in {"vehicles":["wagon02x"],"objects":obj,"spooni":["spooni_demo"],"scenarios":["WORLD_HUMAN_STAND_WAITING"],"weapons":[],"animations":{},"propsets":["p_demo"],"pickups":[],"bones":["SKEL_Head"],"walkStyleBases":[],"walkStyles":[]}.items():resp[field]=json.dumps(vals)
resp.update({"adjustSpeed":0.01,"rotateSpeed":1,"favourites":{}})
events,errors=[],[]
def callback(route):
    request=route.request
    name=request.url.split("/")[-1]
    data=request.post_data_json if request.method=="POST" else {}
    events.append((name,data))
    if name=="init": payload=resp
    elif name=="exportSelection":payload="MOCK_EXPORT"
    elif name=="deleteSelection":payload={"database":json.dumps({k:v for k,v in db.items() if int(k) not in data.get("handles",[])})}
    else:payload={}
    route.fulfill(status=200,content_type="application/json",body=json.dumps(payload),headers={"Access-Control-Allow-Origin":"*","Access-Control-Allow-Headers":"Content-Type"})

def msg(p, payload):p.evaluate("(p)=>window.postMessage(p,'*')",payload)
def assert_visible_inside(p,locator):
    b=p.locator(locator).bounding_box()
    assert b and b["width"]>0 and b["height"]>0,(locator,b)
    w,h=p.viewport_size.values()
    assert b["x"]>=0 and b["y"]>=0 and b["x"]+b["width"]<=w+2 and b["y"]+b["height"]<=h+2,(locator,b,(w,h))

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"),headless=True,args=["--no-sandbox","--enable-unsafe-swiftshader"])
    page=browser.new_page(viewport={"width":1600,"height":900})
    page.on("pageerror",lambda e: errors.append(str(e)))
    page.add_init_script("window.GetParentResourceName=()=> 'forgeped_spooner';")
    page.route("https://forgeped_spooner/**",callback)
    page.goto(f"http://127.0.0.1:{server.server_port}/index.html")
    page.wait_for_function("document.querySelectorAll('#object-list .object').length >= 400")
    assert page.locator("#object-list .object").count()==len(obj)
    assert page.locator("#ped-list .object").count()>=4
    assert page.locator("#hud").is_hidden()
    assert not page.locator("#root").evaluate("(e)=>e.classList.contains('active')")
    # In-game HUD receives the same NUI message shape; only data is mocked.
    msg(page,{"type":"showSpoonerHud"})
    msg(page,{"type":"updateSpoonerHud","currentSpawn":"p_crate001x","entity":101,"entityType":3,"modelName":"p_crate001x","speed":0.10,"speedMode":0,"adjustMode":0,"rotateMode":2,"adjustSpeed":.01,"rotateSpeed":1.0,"placeOnGround":True,"camX":2401.32,"camY":-1057.21,"camZ":44.35,"camHeading":0.43,"cursorX":2400.5,"cursorY":-1058.8,"cursorZ":44.2})
    page.wait_for_selector("#forgeped-brand",state="visible")
    assert_visible_inside(page,"#forgeped-brand")
    # Neutral backdrop is test-only; transparent NUI remains unchanged.
    page.evaluate("document.body.style.setProperty('background','radial-gradient(ellipse at 40% 60%,#565345,#252724 85%)','important')")
    msg(page,{"type":"openSpawnMenu"})
    page.wait_for_selector("#spawn-menu",state="visible")
    assert_visible_inside(page,"#spawn-menu")
    page.screenshot(path=str(out/"ForgePed_Spooner_Spawn.png"))
    page.locator("#spawn-menu-peds").click()
    page.wait_for_selector("#ped-menu",state="visible")
    page.locator("#ped-search-filter").fill("valvesitor")
    assert page.locator("#ped-list .object").count()==1
    page.locator("#ped-menu-close-btn").click()
    page.evaluate("closeAllWindows()")
    msg(page,{"type":"openDatabase","database":json.dumps(db)})
    page.wait_for_selector("#object-database",state="visible")
    order=page.locator("#object-database-list .object").evaluate_all("(xs)=>xs.map(x=>x.dataset.handle)")
    assert order==["101","103","104","106","109"],order
    page.locator("#object-database-list [data-handle='101']").click(modifiers=["Control"])
    page.locator("#object-database-list [data-handle='104']").click(modifiers=["Shift"])
    assert page.locator("#object-database-list .multi-selected").count()==3
    assert "3" in page.locator("#object-database-selection-count").inner_text()
    assert_visible_inside(page,"#object-database")
    assert_visible_inside(page,"#object-database-selection-bar")
    page.screenshot(path=str(out/"ForgePed_Spooner_Selecao.png"))
    page.locator("#db-selection-export").click()
    page.wait_for_selector("#import-export-db",state="visible")
    page.locator("#export-db").click()
    page.wait_for_function("document.querySelector('#import-export-content').value==='MOCK_EXPORT'")
    assert any(n=="exportSelection" and sorted(d["handles"])==[101,103,104] for n,d in events)
    page.locator("#import-export-db-close").click()
    msg(page,{"type":"openDatabase","database":json.dumps(db)})
    page.wait_for_selector("#object-database",state="visible")
    page.set_viewport_size({"width":1280,"height":720})
    assert_visible_inside(page,"#object-database")
    page.screenshot(path=str(out/"ForgePed_Spooner_720p.png"))
    msg(page,{"type":"hideSpoonerHud"})
    page.wait_for_selector("#hud",state="hidden")
    page.wait_for_function("Array.from(document.querySelectorAll('.menu')).every(e=>getComputedStyle(e).display==='none')")
    assert not errors,errors
    browser.close()
server.shutdown()
print("PASS: real NUI loaded; >300 objects; custom ped search; sorting; multiselect; export callback; responsive 720p; all windows close.")
print("Preview:",out)
