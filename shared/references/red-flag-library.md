# red-flag-library.md

สถานะ: working draft for source use only
บทบาท: catalog ของความเสี่ยงที่พบบ่อยใน proposal / requirements / TOR / compliance review
เจ้าของใช้งานหลัก: technical-specification-normalizer, procurement-compliance-checker

## 1) Severity scale
- Critical: ถ้าไม่แก้ ต้องหยุด flow หรือส่งกลับ upstream
- Major: เสี่ยงสูงต่อความไม่สอดคล้อง/ร้องเรียน/ตรวจรับไม่ได้
- Moderate: ยัง draft ต่อได้ แต่ต้องแก้ก่อนใช้จริง
- Minor: ปรับปรุงคุณภาพเอกสาร

## 2) Pattern library

### RF-01 Brand-lock by explicit product naming
- Severity: Critical
- พบเมื่อ: ระบุยี่ห้อ รุ่น ผู้ผลิต โดยไม่มี justified exception
- ทำไมสำคัญ: เสี่ยงกีดกันการแข่งขันและทำให้ TOR ไม่เป็นกลาง
- แนวแก้: ส่งกลับ normalizer / rewrite เป็น functional requirement

### RF-02 Hidden brand-lock by copied brochure structure
- Severity: Critical
- พบเมื่อ: requirement เรียงชุดคุณสมบัติจำเพาะเหมือน brochure จนเหลือผู้ผลิตไม่กี่ราย
- แนวแก้: แตก intent ออกมาแล้ว rewrite ใหม่

### RF-03 Marketing wording instead of inspectable requirement
- Severity: Major
- พบเมื่อ: ใช้คำว่า ล้ำสมัย, อัจฉริยะ, ทันสมัย, ระดับโลก โดยไม่มีเกณฑ์ตรวจ
- แนวแก้: แปลงเป็น measurable/observable clause

### RF-04 Scope inflation / mega-scope
- Severity: Critical
- พบเมื่อ: proposal หรือ TOR ใช้คำกว้าง เช่น ครอบคลุมทั้งเมือง, ทุกหน่วยงาน, ครบวงจรทั้งหมด โดยไม่มีขอบเขต
- แนวแก้: ส่งกลับ scoper/proposal writer ให้ bounded ใหม่

### RF-05 Proposal-TOR mismatch
- Severity: Critical
- พบเมื่อ: proposal พูด outcome/benefit อย่างหนึ่ง แต่ TOR ส่งมอบอีกอย่าง
- แนวแก้: ส่งกลับ proposal writer หรือ TOR drafter ตามเจ้าของปัญหา

### RF-06 KPI without owner or measurement method
- Severity: Major
- แนวแก้: mark gap flag, ห้ามใช้เป็น authoritative KPI จนกว่าจะยืนยัน

### RF-07 KPI is activity-only but presented as project success
- Severity: Major
- แนวแก้: downgrade เป็น supporting metric หรือ rewrite outcome KPI

### RF-08 Unsupported baseline / target / statistic
- Severity: Critical
- พบเมื่อ: มีตัวเลขที่ไม่มี source หรือเป็นการเดา
- แนวแก้: ลบหรือ mark TBD – human verify

### RF-09 Existing system claim not verified
- Severity: Major
- พบเมื่อ: อ้างว่ามีระบบเดิม/ข้อมูลเดิม/การเชื่อมต่อเดิม โดยยังไม่ยืนยัน
- แนวแก้: mark as assumption or gap

### RF-10 Undefined acceptance criteria
- Severity: Critical
- พบเมื่อ: deliverable ถูกระบุแต่ไม่มีวิธีตรวจรับ
- แนวแก้: ส่งกลับ TOR drafter ให้สร้าง acceptance matrix

### RF-11 Payment not linked to acceptance evidence
- Severity: Critical
- พบเมื่อ: จ่ายตามความคืบหน้าลอยๆ หรือ narrative progress
- แนวแก้: เปลี่ยนเป็น payment linkage ตาม deliverable + acceptance evidence

### RF-12 Restrictive bidder qualification without justification
- Severity: Major
- พบเมื่อ: qualification แคบเกินจำเป็น ไม่สัมพันธ์กับความเสี่ยงของงาน
- แนวแก้: human verify และ rewrite

### RF-13 Unclear data ownership / data handover
- Severity: Major
- พบเมื่อ: โครงการ platform/integration/IoT แต่ไม่ชัดว่าใครถือข้อมูล ส่งมอบอย่างไร
- แนวแก้: เพิ่ม clauses ด้าน data governance และ handover

### RF-14 Security / privacy clause absent where clearly needed
- Severity: Major
- พบเมื่อ: งานมีข้อมูลประชาชน/การเชื่อมข้อมูล/การเข้าถึงระบบ แต่ไม่มี security/privacy framing
- แนวแก้: เพิ่ม requirement เชิง governance แล้ว human verify มาตรฐาน

### RF-15 Clause contains “and other items as deemed necessary” without bounding list
- Severity: Moderate
- แนวแก้: แตกเป็นรายการหรือเพิ่มกรอบให้ชัด

### RF-16 Timeline-milestone mismatch
- Severity: Major
- พบเมื่อ: กำหนดเวลาส่งมอบไม่สัมพันธ์กับ deliverables หรือ phase
- แนวแก้: จัด phase ใหม่

### RF-17 Deliverable duplicates normal operation, not project output
- Severity: Moderate
- พบเมื่อ: deliverable เขียนเป็น “สนับสนุนการทำงาน”, “ช่วยเหลือการดำเนินงาน” โดยไม่มี output จริง
- แนวแก้: เปลี่ยนเป็น output ที่ส่งมอบได้

### RF-18 Proposal page one unclear
- Severity: Moderate
- พบเมื่อ: reviewer อ่านต้นเรื่องแล้วไม่เข้าใจปัญหา ผู้รับผลกระทบ และ intended outcome
- แนวแก้: ส่งกลับ proposal writer

### RF-19 Strategic alignment claim unsupported
- Severity: Moderate
- พบเมื่อ: อ้างยุทธศาสตร์หรือแผนโดยไม่มี mapping ที่ชัด
- แนวแก้: เติม alignment table หรือ mark human verify

### RF-20 Pathway unknown but TOR drafted as final
- Severity: Critical
- แนวแก้: halt or downgrade to structural draft only

## 3) Quick routing table
| Flag ID | Default owner | Default action |
|---|---|---|
| RF-01, RF-02 | normalizer | rewrite + flag |
| RF-04, RF-18, RF-19 | scoper / proposal writer | revise upstream |
| RF-05, RF-10, RF-11, RF-16, RF-20 | tor drafter / proposal writer | block and return upstream |
| RF-06, RF-07, RF-08 | proposal writer | revise KPI/baseline logic |
| RF-12, RF-13, RF-14 | tor drafter + human reviewer | revise + human verify |

## 4) Finding format
| finding_id | severity | pattern | evidence | impact | owner | remediation | blocking_status |
|---|---|---|---|---|---|---|---|

## 5) Source grounding for this draft
แหล่งยึดหลัก:
- v7 design package: compliance checker เป็น terminal gate และต้องส่งงานกลับ upstream เมื่อเจอ critical contradiction
- คู่มือ TOR: non-brand-lock, inspectability, competition, clarity
- กรอบ “never assume” ของ portfolio
