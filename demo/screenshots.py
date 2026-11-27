import sys, json, os, shutil
from playwright.sync_api import sync_playwright
OUT = sys.argv[1]; SIZES = json.loads(sys.argv[2]); SCHEME = sys.argv[3] if len(sys.argv) > 3 else "light"
ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None
A = "http://localhost:8765"; L = "http://localhost:8767"
def sel_delete(p):
    p.goto(A + "/admin/library/tag/"); p.check(".action-select >> nth=0"); p.select_option("select[name=action]", "delete_selected"); p.click("button[name=index], .actions button[type=submit]")
def filt(p):
    p.goto(A + "/admin/library/book/"); p.click(".hg-filter-button"); p.wait_for_timeout(300)
def menu(p):
    p.goto(A + "/admin/library/book/"); p.click(".hg-user"); p.wait_for_timeout(300)
def errors(p):
    p.goto(A + "/admin/library/book/add/"); p.click("input[name=_save]")
def saved(p):
    p.goto(A + "/admin/library/tag/1/change/"); p.click("input[name=_save]")
def collapsed(p):
    if p.viewport_size["width"]<768: raise Exception("n/a: sidebar hidden on phones")
    p.goto(A + "/admin/library/book/"); p.click("#toggle-nav-sidebar"); p.wait_for_timeout(300)
def foc(p):
    p.goto(A + "/admin/library/book/"); p.fill("#searchbar", "Book"); 
PAGES = [
 ("login", L + "/admin/login/", None), ("logout", A + "/admin/logout/", "logout"),
 ("home", A + "/admin/", None),
 ("book-list", A + "/admin/library/book/", None), ("book-list-page2", A + "/admin/library/book/?p=2", None),
 ("book-list-datehier", A + "/admin/library/book/?published__year=2025", None),
 ("book-list-empty", A + "/admin/library/book/?q=zzzzz", None),
 ("book-list-filter-open", None, filt), ("user-menu-open", None, menu), ("sidebar-collapsed", None, collapsed),
 ("author-list", A + "/admin/library/author/", None), ("tag-list", A + "/admin/library/tag/", None),
 ("user-list", A + "/admin/auth/user/", None), ("group-list", A + "/admin/auth/group/", None),
 ("book-add", A + "/admin/library/book/add/", None), ("book-add-errors", None, errors),
 ("book-change", A + "/admin/library/book/2/change/", None),
 ("author-change", A + "/admin/library/author/1/change/", None), ("author-add", A + "/admin/library/author/add/", None),
 ("tag-change", A + "/admin/library/tag/1/change/", None), ("tag-saved-message", None, saved),
 ("user-add", A + "/admin/auth/user/add/", None), ("user-change", A + "/admin/auth/user/1/change/", None),
 ("group-add", A + "/admin/auth/group/add/", None), ("group-change", A + "/admin/auth/group/add/", None),
 ("delete", A + "/admin/library/author/2/delete/", None), ("delete-selected", None, sel_delete),
 ("history", A + "/admin/library/book/2/history/", None),
 ("password-change", A + "/admin/password_change/", None), ("password-done", A + "/admin/password_change/done/", None),
 ("popup-add", A + "/admin/library/author/add/?_to_field=id&_popup=1", None),
 ("popup-list", A + "/admin/library/author/?_to_field=id&_popup=1", None),
 ("popup-delete", A + "/admin/library/tag/1/delete/?_popup=1", None),
 ("not-found", A + "/admin/nope/nope/", None),
]
# Some pages save forms; restore the demo database afterwards so runs don't pile up log entries.
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "db.sqlite3")
shutil.copy(DB, DB + ".bak")
try:
  with sync_playwright() as pw:
      b = pw.chromium.launch()
      for sname, (w, h) in SIZES.items():
          for name, url, act in PAGES:
              if ONLY and name not in ONLY: continue
              ctx = b.new_context(viewport={"width": w, "height": h}, color_scheme=SCHEME)
              p = ctx.new_page()
              try:
                  if act == "logout":
                      p.goto(A + "/admin/"); p.click(".hg-user"); p.click("#logout-form button")
                  elif callable(act): act(p)
                  else: p.goto(url)
                  p.wait_for_timeout(250)
                  ov = p.evaluate("""()=>{const W=document.documentElement.clientWidth;const bad=[];
                    for(const e of document.querySelectorAll('body *')){const r=e.getBoundingClientRect();if(r.width&&r.right>W+1&&getComputedStyle(e).position!=='fixed'){let a=e.parentElement,clip=false;while(a&&a!==document.body){const o=getComputedStyle(a).overflowX;if(o!=='visible'){clip=true;break}a=a.parentElement}if(!clip)bad.push(e.tagName+'.'+(e.className||e.id||'').toString().slice(0,30)+' r='+Math.round(r.right))}}
                    return {sw:document.documentElement.scrollWidth,W,bad:bad.slice(0,4)}}""")
                  if ov["sw"] > ov["W"] + 1 or ov["bad"]: print(f"OVERFLOW {sname} {name}: {ov}")
                  d = os.path.join(OUT, sname); os.makedirs(d, exist_ok=True)
                  p.screenshot(path=f"{d}/{name}.png", full_page=True)
              except Exception as e:
                  print(f"ERR {sname} {name}: {str(e)[:120]}")
              ctx.close()
      b.close()
finally:
    shutil.move(DB + ".bak", DB)
