"""Builds th.html, the Thai version of the page, from index.html.
Run it after every change to index.html:  python3 tools/build-th.py
It stops with MISSING if an English string it translates has changed; update the pair here.
The Thai copy is a draft for the team to check."""
import re
import os
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
src=os.path.join(root,'index.html'); dst=os.path.join(root,'th.html')
s=open(src).read()
def F(n): return f'<sup><a class="fn" href="#s{n}" aria-label="แหล่งข้อมูล {n}">{n}</a></sup>'
def C(ms,v): return f'<span data-m-count="{ms}">{v}</span>'
def rep(a,b):
    global s
    assert s.count(a)==1,('MISSING',a[:80]); s=s.replace(a,b)
def elem(start,end,new):
    """replace from the unique `start` up to the first `end` after it (inclusive)"""
    global s
    assert s.count(start)==1,('MISSING',start[:80])
    i=s.index(start); j=s.index(end,i)+len(end); s=s[:i]+new+s[j:]
T='TRAP: ทุ่นดักขยะลอยน้ำสำหรับคลองในไทย'
rep('<html lang="en"','<html lang="th"')
rep('<title>TRAP: a floating trash catcher for Thai canals</title>',f'<title>{T}</title>')
rep("content=\"Why so much plastic ends up in Thailand's canals, who pays to clear it, and how team Triotech's TRAP lifts it out of the water.\"",'content="ทำไมพลาสติกจำนวนมากจึงไหลลงคลองในประเทศไทย ใครเป็นผู้จ่ายค่าเก็บ และ TRAP ของทีม Triotech ยกขยะขึ้นจากน้ำได้อย่างไร"')
rep('<meta property="og:title" content="TRAP: a floating trash catcher for Thai canals">',f'<meta property="og:title" content="{T}">')
rep('content="Where canal trash comes from, who pays for it, and how TRAP collects it."','content="ขยะในคลองมาจากไหน ใครเป็นผู้จ่าย และ TRAP เก็บขยะอย่างไร"')
# Thai type: no Latin display face for Thai, looser leading
rep('</style>\n</head>','''  /* Thai: the deck look in IBM Plex Sans Thai Bold (Montserrat has no Thai letters), looser leading */
  html[lang="th"] body { line-height: 1.7; }
  html[lang="th"] :is(h1, h2, h3) { line-height: 1.4; letter-spacing: 0; }
  html[lang="th"] .deck-title { font-family: "IBM Plex Sans Thai", var(--font-text); font-weight: 700; letter-spacing: 0; text-transform: none; line-height: 1.35; }
  html[lang="th"] .close__word.deck-word { font-family: "Montserrat", var(--font-display); font-weight: 800; letter-spacing: .14em; line-height: 1; }
</style>
</head>''')
rep('>Skip to content<','>ข้ามไปยังเนื้อหา<')
rep('href="#where">Origins<','href="#where">ที่มา<')
rep('href="#cost">Cost<','href="#cost">ค่าใช้จ่าย<')
rep('href="#how">How it works<','href="#how">หลักการทำงาน<')
rep('href="#build">Build<','href="#build">การสร้าง<')
rep('href="#sources">Sources<','href="#sources">แหล่งข้อมูล<')
rep('<a class="btn btn--secondary lang-link" href="th.html" hreflang="th" lang="th">ไทย</a>','<a class="btn btn--secondary lang-link" href="index.html" hreflang="en" lang="en">EN</a>')
rep('<a class="btn btn--primary" href="#how">See how TRAP works</a>','<a class="btn btn--primary" href="#how">ดูว่า TRAP ทำงานอย่างไร</a>')
rep('aria-label="Menu"','aria-label="เมนู"')
rep('>Who pays for our trash?</h1>','>ใครจ่ายค่าขยะของเรา?</h1>')
elem('<p class="hero__lead">','</p>',f'<p class="hero__lead">TRAP คือทุ่นดักขยะลอยน้ำสำหรับคลอง สร้างโดยทีม Triotech กรุงเทพฯ ใช้เงินจัดการขยะราว 7 พันล้านบาทต่อปี แต่เก็บค่าธรรมเนียมได้เพียงราว 500 ล้านบาท{F(5)}</p>')
rep('href="#how">See how TRAP works<svg','href="#how">ดูว่า TRAP ทำงานอย่างไร<svg')
rep('href="#cost">See the cost</a>','href="#cost">ดูค่าใช้จ่าย</a>')
elem('<h2 id="where-h">','</h2>','<h2 id="where-h">ขยะในคลองมาจากไหน <span class="muted">เกือบทั้งหมดเริ่มต้นบนบก</span></h2>')
elem('<p class="measure where-lead">','</p>',f'<p class="measure where-lead">กรุงเทพฯ มีคลองยาว 2,600 กม.{F(10)} และแม่น้ำเจ้าพระยาพาพลาสติกราว 4,000 ตันลงสู่ทะเลทุกปี{F(9)}</p>')
elem('<li><span class="rows__name">Off the street','</li>',f'<li><span class="rows__name">จากถนน ผ่านท่อระบายน้ำ</span><p>ฝนและลมพัดถุง หลอด และแก้วออกจากถังขยะ ลงสู่ท่อระบายน้ำที่ไหลลงคลอง{F(1)}</p></li>')
elem('<li><span class="rows__name">Straight into the','</li>',f'<li><span class="rows__name">ทิ้งลงคลองโดยตรง</span><p>บ้านเรือนและร้านค้าที่สร้างริมน้ำทิ้งขยะลงน้ำโดยตรง{F(1)}</p></li>')
elem('<li><span class="rows__name">Plastic nobody manages','</li>',f'<li><span class="rows__name">พลาสติกที่ไม่มีใครจัดการ</span><p>ปี 2567 ประเทศไทยมีขยะพลาสติกแบบใช้ครั้งเดียว 2.88 ล้านตัน{F(2)} และมีพลาสติกราว 428,000 ตันต่อปีที่ไม่ได้รับการจัดการ{F(3)}</p></li>')
elem('<h2 id="cost-h">','</h2>',f'<h2 id="cost-h">กรุงเทพฯ จ่ายค่าจัดการขยะ {C(1400,7)} พันล้านบาทต่อปี <span class="muted">ค่าธรรมเนียมครอบคลุมเพียงราว {C(1400,7)}%</span>{F(5)}</h2>')
elem('<li><span class="rows__name">Household fees collected','</li>',f'<li><span class="rows__name">ค่าธรรมเนียมที่เก็บจากครัวเรือน</span><span class="rows__value">{C(1400,500)} ล้านบาทต่อปี{F(5)}</span></li>')
elem('<li><span class="rows__name">Fee from October 2025','</li>',f'<li><span class="rows__name">ค่าธรรมเนียมตั้งแต่ ต.ค. 2568</span><span class="rows__value">{C(1000,60)} บาทต่อเดือน หรือ {C(1000,20)} บาทหากคัดแยกขยะ{F(6)}</span></li>')
elem('<li><span class="rows__name">Trash at pump stations','</li>',f'<li><span class="rows__name">ขยะที่สถานีสูบน้ำ</span><span class="rows__value">ราว {C(1200,20)} ตันต่อวัน{F(4)}</span></li>')
elem('<li><span class="rows__name">Lifted out of Bangkok canals','</li>',f'<li><span class="rows__name">ขยะที่เก็บขึ้นจากคลองในกรุงเทพฯ</span><span class="rows__value">{C(1800,"387,261")} ตันในห้าปี{F(7)}</span></li>')
elem('<p class="t-small muted cost-note">','</p>',f'<p class="t-small muted cost-note">ส่วนที่เหลือมาจากงบประมาณของเมือง{F(5)} ขยะที่อุดตันท่อระบายน้ำและสถานีสูบน้ำทำให้ถนนน้ำท่วมเร็วขึ้นเมื่อฝนตก{F(4)}</p>')
elem('<h2 id="micro-h">','</h2>','<h2 id="micro-h">พลาสติกในน้ำแตกตัวเป็นไมโครพลาสติก <span class="muted">ชิ้นที่เล็กกว่า 5 มม. ลอดผ่านตาข่ายได้</span></h2>')
elem('<p class="measure">A Ramkhamhaeng','</p>',f'<p class="measure">งานวิจัยของมหาวิทยาลัยรามคำแหงพบไมโครพลาสติก 370 ชิ้นต่อลูกบาศก์เมตรในคลองแสนแสบ ส่วนใหญ่เป็นฟิล์มบางและเส้นใยจากพอลิโพรพิลีนและพอลิเอทิลีน ซึ่งเป็นพลาสติกที่ใช้ทำถุงและบรรจุภัณฑ์{F(8)}</p>')
rep('>How TRAP collects trash</h2>','>TRAP เก็บขยะอย่างไร</h2>')
rep('<h3>Guide boards steer trash to the middle</h3>','<h3>แผงกั้นนำขยะเข้าสู่ตรงกลาง</h3>')
rep('<p>Four floats carry the frame. Two angled boards at the front funnel trash on the current into the centre channel.</p>','<p>ทุ่นลอยสี่ตัวรองรับโครง แผงกั้นสองแผ่นที่ตั้งเฉียงด้านหน้านำขยะที่ลอยมากับกระแสน้ำเข้าสู่ช่องกลาง</p>')
elem('<p class="mo-pc__legend">Labels on the drawing: solar cells','</p>','<p class="mo-pc__legend">ป้ายในภาพวาด: โซลาร์เซลล์ กล่องพลาสติกกันน้ำ ถังลอยน้ำ ท่อ PVC และตาข่าย</p>')
rep('<h3>A mesh belt lifts the trash out</h3>','<h3>สายพานตาข่ายยกขยะขึ้นจากน้ำ</h3>')
rep('<p>A motor turns the rollers, and the mesh belt climbs out of the water with bags and bottles on it.</p>','<p>มอเตอร์หมุนลูกกลิ้ง สายพานตาข่ายจึงเลื่อนขึ้นจากน้ำพร้อมถุงและขวดที่ติดมา</p>')
elem('<p class="mo-pc__legend">Labels on the drawing: motor mount','</p>','<p class="mo-pc__legend">ป้ายในภาพวาด: ที่ครอบมอเตอร์ และใบพัด</p>')
rep('<h3>A sealed box stores the trash</h3>','<h3>กล่องปิดสนิทเก็บขยะไว้</h3>')
rep('<p>A hinged lid pushes the catch into a waterproof box under the solar roof. The electronics sit on their own shelf.</p>','<p>ฝาบานพับดันขยะที่เก็บได้ลงในกล่องกันน้ำใต้หลังคาโซลาร์เซลล์ อุปกรณ์อิเล็กทรอนิกส์อยู่บนชั้นแยกต่างหาก</p>')
elem('<p class="mo-pc__legend">Labels on the drawing: lid','</p>','<p class="mo-pc__legend">ป้ายในภาพวาด: ฝาเพื่อดันขยะออก และตู้คอนโทรล</p>')
rep('>The control box that drives the trash belt</h2>','>กล่องควบคุมที่ขับเคลื่อนสายพานเก็บขยะ</h2>')
for a,b in [('Controllers','ตัวควบคุม'),('Battery','แบตเตอรี่'),('Charging','การชาร์จ'),('Belt drive','ระบบขับสายพาน'),('Protection','การป้องกัน'),('Works in tests','ใช้งานได้ในการทดสอบ'),('Test power','พลังงานที่ใช้ทดสอบ'),('Not built yet','ยังไม่ได้สร้าง')]:
    rep(f'<span class="rows__name">{a}</span>',f'<span class="rows__name">{b}</span>')
for a,b in [('Solar cells, charge controller','โซลาร์เซลล์และตัวควบคุมการชาร์จ'),('DC motor with driver','มอเตอร์ DC พร้อมไดรเวอร์'),('Breaker','เบรกเกอร์'),('The belt catches bags and bottles','สายพานเก็บถุงและขวดได้'),('Four small solar cells','โซลาร์เซลล์ขนาดเล็กสี่แผ่น'),('A fine filter for microplastics','ตัวกรองละเอียดสำหรับไมโครพลาสติก')]:
    rep(f'<span class="rows__value">{a}</span>',f'<span class="rows__value">{b}</span>')
rep('<h3>Prototype status</h3>','<h3>สถานะต้นแบบ</h3>')
elem('<div><h2 id="close-h">','</div>','<div><h2 id="close-h">ทุกตัวเลขในหน้านี้มีแหล่งที่มา</h2><p class="t-lead">โครงการนวัตกรรมของโรงเรียน โดยทีม Triotech</p></div>')
rep('href="#sources">Check the sources<svg','href="#sources">ตรวจสอบแหล่งข้อมูล<svg')
rep('<p class="close__word deck-word deck-title" aria-hidden="true">','<p class="close__word deck-word deck-title" lang="en" aria-hidden="true">')
rep('<p class="footer__lede">A floating catcher for canal trash, by team Triotech.</p>','<p class="footer__lede">ทุ่นดักขยะในคลอง โดยทีม Triotech</p>')
rep('<h3>Sources</h3>','<h3>แหล่งข้อมูล</h3>')
for a,b in [('1. ONEP: where canal trash comes from','1. สผ. (ONEP): ที่มาของขยะในคลอง'),('2. Thansettakij: PCD waste figures 2024','2. ฐานเศรษฐกิจ: ตัวเลขขยะของกรมควบคุมมลพิษ ปี 2567'),('3. World Bank: plastic waste in Thailand','3. ธนาคารโลก: ขยะพลาสติกในประเทศไทย'),('4. The Standard: trash at pump stations','4. The Standard: ขยะที่สถานีสูบน้ำ'),('5. Khaosod English: waste cost and fees','5. Khaosod English: ค่าจัดการขยะและค่าธรรมเนียม'),('6. Nation Thailand: fees from October 2025','6. Nation Thailand: ค่าธรรมเนียมตั้งแต่ ต.ค. 2568'),('7. Thai Post: five years of canal trash','7. ไทยโพสต์: ขยะในคลองตลอดห้าปี'),('8. Eamrat et al. 2022: Saen Saeb microplastics','8. Eamrat และคณะ 2565: ไมโครพลาสติกในคลองแสนแสบ'),('9. Coconuts: plastic in the Chao Phraya','9. Coconuts: พลาสติกในแม่น้ำเจ้าพระยา'),('10. ONEP: 2,600 km of Bangkok canals','10. สผ. (ONEP): คลองในกรุงเทพฯ ยาว 2,600 กม.')]:
    rep(f'>{a}</a>',f'>{b}</a>')
rep("<span class=\"credits\">Drawings by Triotech. Photographs from the team's presentation deck; source credits pending.</span>",'<span class="credits">ภาพวาดโดยทีม Triotech ภาพถ่ายจากสไลด์นำเสนอของทีม อยู่ระหว่างระบุที่มา</span>')
rep('<!-- if the module scripts cannot load (a copy opened from disk), the phone menu still opens -->','')
alts={
"Plastic bottles and cups floating along a canal wall while a duck feeds in the open water":"ขวดและแก้วพลาสติกลอยอยู่ริมกำแพงคลอง ขณะที่เป็ดหากินอยู่ในน้ำ",
"Plastic waste caught under a wooden house built over a canal":"ขยะพลาสติกติดอยู่ใต้บ้านไม้ที่สร้างคร่อมคลอง",
"A raft of plastic bottles and bags floating in front of houses on stilts":"ขวดและถุงพลาสติกลอยเป็นแพอยู่หน้าบ้านใต้ถุนสูง",
"Foam boxes, cans and bags spread across a wide brown river with a barge behind":"กล่องโฟม กระป๋อง และถุงลอยกระจายบนแม่น้ำสีน้ำตาล มีเรือบรรทุกอยู่ด้านหลัง",
"Bags and foam boxes piled against a bamboo barrier as people watch from a canal walkway":"ถุงและกล่องโฟมกองติดแนวกั้นไม้ไผ่ มีผู้คนยืนดูจากทางเดินริมคลอง",
"Two city workers in green pull trash out of a canal with long poles from a bamboo boom":"เจ้าหน้าที่สองคนในชุดสีเขียวใช้ไม้ยาวเก็บขยะจากคลอง ยืนบนแนวทุ่นไม้ไผ่",
"A plastic bottle and broken plastic pieces in mud at the water's edge":"ขวดพลาสติกและเศษพลาสติกแตกอยู่ในโคลนริมน้ำ",
"Old plastic bottles caught in reeds on a misty river bank":"ขวดพลาสติกเก่าติดอยู่ในพงหญ้าริมแม่น้ำที่มีหมอก",
"Pencil drawing of TRAP: four floats, angled guide boards, a mesh belt between PVC pipes and a solar roof":"ภาพวาดดินสอของ TRAP: ทุ่นลอยสี่ตัว แผงกั้นตั้งเฉียง สายพานตาข่ายระหว่างท่อ PVC และหลังคาโซลาร์เซลล์",
"Pencil drawing of the belt roller with its paddle blades and motor mount":"ภาพวาดดินสอของลูกกลิ้งสายพาน พร้อมใบพัดและที่ยึดมอเตอร์",
"Pencil drawing of the hinged lid and the control box holding ESP32, Pi, a 24 V battery, breaker, charge controller, driver and motor":"ภาพวาดดินสอของฝาบานพับและกล่องควบคุม ซึ่งมี ESP32, Pi, แบตเตอรี่ 24 V, เบรกเกอร์, ตัวควบคุมการชาร์จ, ไดรเวอร์ และมอเตอร์",
"Four small solar cells with red and black leads on a desk":"โซลาร์เซลล์ขนาดเล็กสี่แผ่นพร้อมสายไฟสีแดงและดำวางบนโต๊ะ"}
for a,b in alts.items(): rep(f'alt="{a}"',f'alt="{b}"')
left=re.findall(r'aria-label="Source \d+"',s)
assert not left, left
open(dst,'w').write(s)
print('ok')
