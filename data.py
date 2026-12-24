# Platform dataset — checked 2026-12-24 from seller experience + public help pages.
# fee_pct / fixed_fee_usd are estimates for planning, not quotes. Always re-verify before listing.
# ai_policy: allowed | allowed_disclose | restricted | banned | unknown
# tuple: name, categories, fee_pct, fixed, payout_min_usd, methods, ai_policy, ai_note, korea_ok, notes, source
CHECKED = "2026-12-24"
PLATFORMS = [
("Gumroad",["ebook","template","planner","audio","software","course","sticker"],10,0,10,["bank","PayPal"],"allowed_disclose","AI content allowed; disclose where asked. Adult/AI-spam crackdowns happen.",True,"No built-in traffic; bring your own audience. Instant publish.","https://gumroad.com/help"),
("Payhip",["ebook","template","planner","course","software"],5,0,0,["PayPal","Stripe"],"allowed","AI allowed. Free plan 5% fee.",True,"No built-in traffic. PayPal payout works from Korea.", "https://payhip.com/help"),
("Ko-fi",["sticker","emote","overlay","template","art","planner"],5,0,0,["PayPal","Stripe"],"allowed","AI allowed in shop. Commission sellers dominate search.",True,"Instant PayPal payout, no minimum. Weak discovery; external links needed.","https://help.ko-fi.com"),
("Etsy",["sticker","planner","template","art","svg","pod"],6.5,0.20,0,["Payoneer","bank"],"allowed_disclose","AI allowed with disclosure in listing; must be your original prompt/design.",True,"Korea sellers need Payoneer. $0.20 listing fee per item, strong search traffic.","https://help.etsy.com"),
("BOOTH",["overlay","emote","avatar","3d","font","bgm","ebook"],5.6,0,0,["PayPal","bank"],"allowed_disclose","AI-generated items must be tagged. VTuber/streamer niche is strong.",True,"Japanese marketplace; Japanese titles/tags sell. PayPal payout available.","https://booth.pm/help"),
("Jinxxy",["avatar","3d","vrchat"],15,0,0,["PayPal","Stripe"],"allowed","AI assets allowed. VRChat avatar/world niche.",True,"Small but targeted VRChat buyer pool.","https://jinxxy.com"),
("Fab",["3d","game-asset","material","environment"],12,0,0,["bank","PayPal"],"allowed_disclose","Generated with AI flag required and shown publicly.",True,"Epic's marketplace. Review queue; quality bar high, game-ready only.","https://www.fab.com/help"),
("CGTrader",["3d","game-asset","printable"],30,0,0,["PayPal","bank"],"allowed_disclose","AI models allowed with disclosure; royalty rate rises with sales level.",True,"Royalty starts ~70% to seller. Big catalog, slow discovery.","https://www.cgtrader.com"),
("RenderHub",["3d","game-asset"],30,0,0,["PayPal"],"allowed","AI allowed. Smaller 3D marketplace.",True,"Instant listing, low traffic.","https://www.renderhub.com"),
("Cults3D",["printable","3d","stl"],20,0,0,["PayPal","bank"],"allowed_disclose","AI designs allowed; disclose. No copied/IP designs.",True,"3D-print files. Two-factor auth needed to publish.","https://cults3d.com/en/pages/faq"),
("Spreadshirt",["pod","tshirt","design"],0,0,0,["PayPal","bank"],"allowed_disclose","AI designs allowed; no trademark/IP. Rejection rate >10% can lock uploads.",True,"Print-on-demand, they handle production/shipping. Commission per sale.","https://www.spreadshirt.com"),
("Redbubble",["pod","sticker","design"],0,0,20,["PayPal","bank"],"restricted","AI art restricted; account bans for AI spam reported. Risky.",True,"POD. Payout minimum $20. Strict IP enforcement.","https://help.redbubble.com"),
("Zazzle",["pod","design"],0,0,50,["PayPal"],"allowed_disclose","AI designs allowed with generativecontent tag.",True,"POD, slow start. $50 PayPal minimum.","https://www.zazzle.com"),
("Traktrain",["beat","music"],0,0,0,["PayPal"],"allowed","AI beats allowed. Lease pricing typical $19-30.",True,"Beat leasing marketplace, PayPal connected = buyable.","https://traktrain.com"),
("BeatStars",["beat","music"],0,0,0,["PayPal"],"allowed","AI beats allowed with disclosure.",True,"Bigger beat market but paid plan needed to sell seriously.","https://www.beatstars.com"),
("LINE Creators Market",["sticker","emoji","theme"],50,0,7,["PayPal"],"allowed_disclose","AI stickers allowed with AI declaration. Review required.",True,"50% revenue share. Non-JP/TH sellers paid via PayPal from 1,000 JPY. Huge sticker demand in JP/TH/TW.","https://creator.line.me"),
("Miricanvas (미리캔버스)",["design-element","template","illustration"],0,0,0,["bank"],"allowed_disclose","Generative AI checkbox required. Premium elements reviewed (up to ~10 days).",True,"Korean design platform, element royalties. Max ~20 pending submissions.","https://www.miricanvas.com"),
("Kmong (크몽)",["template","ebook","service","planner"],20,0,0,["bank"],"restricted","AI use must not mislead; digital goods reviewed 7 business days.",True,"Korean marketplace. Expert verification needed. Price-sensitive buyers.","https://kmong.com"),
("Notion Marketplace",["template","notion"],0,0,0,["Stripe"],"allowed","AI-built templates allowed. Review 3-7 business days.",True,"Payout via Stripe — Korea sellers check eligibility first.","https://www.notion.com/help/marketplace"),
("Figma Community",["plugin","template","ui-kit"],15,0,0,["Stripe"],"allowed","AI plugins allowed. Paid plugins need Stripe identity check.",True,"Stripe KYC (ID upload) required before paid publish.","https://help.figma.com"),
("Superhive",["blender","addon","3d"],30,0,0,["PayPal"],"allowed","Blender addons/assets. First product review gates the rest.",True,"Blender niche, loyal buyers.","https://superhivemarket.com"),
("IconScout",["icon","illustration","3d"],0,0,0,["PayPal"],"restricted","Contributor application + portfolio review. AI quality bar high.",True,"Approval not guaranteed; apply with best 20+ assets.","https://iconscout.com"),
("Creative Fabrica",["font","svg","craft","graphic"],0,0,0,["PayPal"],"restricted","Store applications frequently rejected; AI content restricted.",True,"Craft/SVG buyers. Long cooldown after rejection.","https://www.creativefabrica.com"),
("Creative Market",["font","template","graphic","theme"],40,0,0,["PayPal"],"restricted","Shop application required; AI-heavy shops rejected.",True,"Premium design market, hard to get in.","https://creativemarket.com"),
("Envato Market",["template","theme","plugin","audio","video"],37.5,0,50,["PayPal","bank"],"banned","AI-generated items largely rejected for new authors; author intake often closed.",True,"Huge traffic but entry is the bottleneck.","https://help.market.envato.com"),
("Unity Asset Store",["game-asset","3d","tool"],30,0,0,["bank"],"allowed_disclose","AI assets allowed with disclosure. Review can take weeks.",True,"Game dev buyers. Quality + documentation bar high.","https://assetstore.unity.com"),
("itch.io",["game","tool","asset","ebook"],10,0,5,["PayPal","Stripe"],"allowed_disclose","AI content must be tagged. You set revenue share (default 10%).",True,"Indie games/tools. Tax interview needed for payout.","https://itch.io/docs/creators"),
("Amazon KDP",["ebook","puzzle-book","print-book"],30,0,0,["bank"],"allowed_disclose","AI content must be disclosed at publish. Low-content books scrutinized.",True,"70% royalty ebooks in price band. Huge search traffic.","https://kdp.amazon.com"),
("Google Play Books",["ebook","puzzle-book"],48,0,0,["bank"],"allowed_disclose","AI disclosure required. W-8BEN tax form for non-US.",True,"Korea bank payout works after tax approval.","https://play.google.com/books/publish"),
("Lulu",["print-book","ebook"],20,0,0,["PayPal","bank"],"allowed","Print-on-demand books, no inventory.",True,"Slow sales without external traffic.","https://www.lulu.com"),
("Apify Store",["api","automation","scraper"],20,0,0,["PayPal","bank"],"allowed","Actors (automation tools) rented/usage-billed. Publishing slots limited for new devs.",True,"KYC before first payout. Developer buyers.","https://apify.com/store"),
("RapidAPI",["api"],20,0,0,["PayPal","bank"],"allowed","API subscriptions. Discovery weak without external promotion.",True,"Free tier needed to get trials.","https://rapidapi.com"),
("MCPize",["mcp","ai-tool","api"],20,0,50,["PayPal","Stripe"],"allowed","MCP servers sold by subscription. 80% to seller, $50 payout minimum.",True,"PayPal payout for non-Stripe countries. New marketplace, bring traffic.","https://mcpize.com/faq"),
("Snapchat Lens+",["ar-lens","filter","game"],0,0,100,["Hyperwallet","PayPal"],"allowed","GenAI/Easy Lens monetizable. Lens+ subscriber usage score decides payout.",True,"Korea eligible. $100 withdrawal minimum, W-8BEN required. Interactive lenses only.","https://docs.lensstudio.com/publish/monetization/lens-plus-payouts"),
("CurseForge",["game-mod","datapack"],0,0,0,["PayPal"],"allowed","Minecraft mods/datapacks earn reward points by downloads.",True,"Download volume game; points convert to payout.","https://www.curseforge.com"),
("Modrinth",["game-mod","datapack"],0,0,0,["PayPal"],"banned","Primarily-AI-generated content is prohibited.",True,"Do not submit AI-made mods.","https://modrinth.com/legal/rules"),
("Zedge",["wallpaper","ringtone"],0,0,0,["PayPal"],"allowed","Wallpapers reviewed; generic AI walls often rejected.",True,"Business approval + W-8BEN. AMOLED niche works.","https://www.zedge.net"),
("Wirestock",["stock-image","photo"],50,0,30,["PayPal"],"allowed","AI images accepted but auto-entered into AI training datasets, no opt-out. JPEG only.",True,"Distributes to stock agencies for you.","https://wirestock.io"),
("Magnific (Freepik)",["stock-image","vector","illustration"],0,0,25,["PayPal"],"allowed","AI allowed. First review needs 150-200 assets.",True,"High volume bar; quality review strict.","https://www.freepik.com"),
("Spoonflower",["fabric","pattern","wallpaper"],0,0,0,["PayPal"],"restricted","AI patterns restricted; applications rejected for AI portfolios.",True,"Fabric POD. Hard entry for AI sellers.","https://www.spoonflower.com"),
]
def as_dict(t):
    keys=["name","categories","fee_pct","fixed_fee_usd","payout_min_usd","payout_methods","ai_policy","ai_note","korea_seller_ok","notes","source"]
    d=dict(zip(keys,t)); d["checked"]=CHECKED; d["fee_is_estimate"]=True
    return d
