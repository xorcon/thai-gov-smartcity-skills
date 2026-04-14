# kpi-taxonomy.md

สถานะ: working draft for source use only
บทบาท: taxonomy และ decision rules สำหรับ KPI ในสาย Smart City / Government Digital
เจ้าของการใช้งานหลัก: smart-city-project-scoper, government-proposal-writer, procurement-compliance-checker
ข้อห้าม: ห้ามสมมติ baseline, target, owner, data source

## 1) หลักคิด
KPI ที่ดีใน portfolio นี้ต้องช่วยให้ proposal และ TOR คุยกันรู้เรื่อง ไม่ใช่ KPI เพื่อ “ดูดี” แต่ใช้ไม่ได้

ลำดับชั้น KPI ที่ใช้:
1. Activity indicator
2. Output indicator
3. Outcome indicator
4. Impact indicator

กติกาหลัก:
- `government-proposal-writer` เป็น authoritative owner ของ KPI table
- proposal level ควรเน้น outcome เป็นหลัก
- output ใช้ได้เมื่อจำเป็นต้องผูกกับ deliverables
- activity ใช้เป็น supporting metrics เท่านั้น
- impact ใช้ได้เมื่อมีฐานข้อมูล/ระยะเวลาพอ ไม่ควรยัดใส่ทุกโครงการ

## 2) คำจำกัดความ

### 2.1 Activity indicator
วัดว่า “ทำอะไรไปแล้ว”
ตัวอย่าง:
- จำนวนครั้งการอบรม
- จำนวนการประชุม
- จำนวนจุดที่สำรวจ

ข้อดี:
- เก็บง่าย
- เหมาะกับติดตามการดำเนินงาน

ข้อจำกัด:
- ไม่บอกว่าผู้ใช้หรือหน่วยงานดีขึ้นหรือไม่

### 2.2 Output indicator
วัดว่า “ได้อะไรส่งมอบ”
ตัวอย่าง:
- จำนวนกล้องที่ติดตั้งแล้วเสร็จ
- จำนวน dashboard ที่พร้อมใช้งาน
- จำนวนหน่วยงานที่เชื่อมข้อมูลสำเร็จ

ข้อดี:
- ผูกกับ deliverables และ TOR ได้ดี

ข้อจำกัด:
- ยังไม่ใช่ผลลัพธ์ต่อผู้รับบริการโดยตรง

### 2.3 Outcome indicator
วัดว่า “การบริการ/การทำงานเปลี่ยนไปอย่างไร”
ตัวอย่าง:
- ระยะเวลาการเข้าถึงข้อมูลเหตุการณ์ลดลง
- ระยะเวลาการประสานงานตอบสนองเหตุลดลง
- สัดส่วนคำขอบริการที่ประชาชนดำเนินการผ่านช่องทางดิจิทัลเพิ่มขึ้น

นี่คือ KPI ชั้นหลักของ proposal

### 2.4 Impact indicator
วัดผลเชิงกว้างหรือระยะยาว
ตัวอย่าง:
- ระดับความเชื่อมั่นประชาชนต่อบริการเพิ่มขึ้น
- การลดความสูญเสียจากเหตุการณ์ในระยะยาว
- การเพิ่มประสิทธิภาพการใช้ทรัพยากรระดับองค์กร/เมือง

ใช้เฉพาะเมื่อมีวิธีวัดและระยะเวลารองรับ

## 3) Decision rules

### Rule 1: ถ้า KPI ตอบคำถามว่า “เราทำอะไรไป” มากกว่า “อะไรดีขึ้น” ให้ถือว่าเป็น activity
### Rule 2: ถ้า KPI ผูกกับสิ่งส่งมอบเฉพาะชิ้น ให้ถือว่าเป็น output
### Rule 3: ถ้า KPI สะท้อนคุณภาพบริการ ประสิทธิภาพกระบวนงาน หรือประสบการณ์ผู้ใช้ ให้ถือว่าเป็น outcome
### Rule 4: ถ้า KPI อ้างการเปลี่ยนแปลงกว้างระดับสังคม/เมือง ให้ถือว่าเป็น impact และต้อง human verify เป็นพิเศษ

## 4) KPI design fields มาตรฐาน
ทุก KPI ควรมีอย่างน้อย:
- KPI ID
- KPI statement
- KPI type
- Unit
- Baseline
- Target
- Measurement method
- Data source
- Data owner
- Reporting cycle
- Verification status

## 5) รูปแบบการเขียน KPI statement
สูตรแนะนำ:
`[สิ่งที่เปลี่ยน] ของ [ผู้ใช้/กระบวนงาน/บริการ] [เพิ่มขึ้น/ลดลง/คงระดับ] [ภายใต้เงื่อนไขหรือช่วงเวลา]`

ตัวอย่างที่ดี:
- ระยะเวลาการเข้าถึงภาพเหตุการณ์ของเจ้าหน้าที่ศูนย์ปฏิบัติการลดลง
- สัดส่วนคำขอบริการที่ประชาชนดำเนินการผ่านช่องทางดิจิทัลเพิ่มขึ้น
- จำนวนชุดข้อมูลที่เชื่อมโยงและใช้งานร่วมกันได้เพิ่มขึ้น

ตัวอย่างที่ไม่ดี:
- ระบบมีประสิทธิภาพมากขึ้น
- ประชาชนได้รับบริการที่ดีขึ้น
- เมืองอัจฉริยะขึ้น

## 6) KPI anti-patterns
1. KPI เป็นเพียงรายการจัดซื้อ
2. KPI ซ้ำกับ deliverable 100% โดยไม่มีมิติผลลัพธ์
3. KPI ใช้คำว่า “มีประสิทธิภาพ”, “ทันสมัย”, “ครบวงจร” โดยไม่มีวิธีวัด
4. KPI ไม่มีเจ้าของข้อมูล
5. KPI มี target แต่ไม่มี baseline หรือเหตุผลรองรับ
6. KPI ใช้ผลกระทบระยะยาวเกินขอบเขตโครงการระยะสั้น
7. KPI อิงข้อมูลที่หน่วยงานไม่ได้ถือครองและไม่มีทางเข้าถึง
8. KPI ใช้ตัวเลขที่คาดเดาเอง

## 7) Project-type KPI matrix

### 7.1 CCTV / Public Safety
เหมาะกับ outcome เช่น
- ระยะเวลาการเข้าถึงข้อมูลเหตุการณ์
- สัดส่วนเหตุการณ์ที่มีหลักฐานภาพพร้อมใช้งานภายในเวลาที่กำหนด
- ระยะเวลาการประสานงานระหว่างหน่วยที่เกี่ยวข้อง

output ที่ใช้ได้:
- จำนวนจุดติดตั้ง/เชื่อมต่อสำเร็จ
- จำนวนกล้องที่ส่งภาพเข้าสู่ระบบกลางได้

### 7.2 Traffic / Mobility Management
outcome:
- ระยะเวลาการตอบสนองต่อเหตุจราจร
- ระยะเวลาการรับรู้เหตุผิดปกติ
- ความครอบคลุมของข้อมูลจราจรที่ใช้ประกอบการตัดสินใจ

output:
- จำนวน intersection/device ที่เชื่อมระบบสำเร็จ
- จำนวน dashboard / reports ที่พร้อมใช้งาน

### 7.3 City Data Platform / Data Integration
outcome:
- ระยะเวลาการเข้าถึงข้อมูลข้ามหน่วยงานลดลง
- สัดส่วนการใช้ข้อมูลร่วมในการตัดสินใจเพิ่มขึ้น
- การลดการขอข้อมูลซ้ำซ้อน

output:
- จำนวน dataset / API / data pipelines ที่พร้อมใช้งาน
- จำนวนหน่วยงานที่เชื่อมโยงสำเร็จ

### 7.4 Command Center / Operation Center
outcome:
- ระยะเวลาการรับรู้และจัดการเหตุลดลง
- ความครบถ้วนของข้อมูลสถานการณ์ที่ใช้ตัดสินใจ
- ความต่อเนื่องของการปฏิบัติการ

output:
- จำนวน use cases ที่ operationalized แล้ว
- จำนวนจอ/รายงาน/ระบบที่พร้อมใช้งานตามแผน

### 7.5 Citizen Service / Government Digital Service
outcome:
- เวลาที่ประชาชนใช้เพื่อรับบริการลดลง
- สัดส่วนการใช้บริการผ่านช่องทางดิจิทัลเพิ่มขึ้น
- จำนวนขั้นตอนหรือเอกสารที่ลดลง
- ระดับความพึงพอใจหรือความง่ายในการใช้บริการดีขึ้น

output:
- จำนวนบริการที่ digitized แล้ว
- จำนวนแบบฟอร์มหรือ workflow ที่ปรับเป็นดิจิทัล

## 8) Mapping rule ระหว่าง KPI กับ TOR
- activity ไม่ควรเป็น acceptance criterion หลัก
- output สามารถผูกกับ deliverables และ acceptance ได้โดยตรง
- outcome ใช้เป็นเหตุผลความคุ้มค่า/ประโยชน์และเป็นตัวตรวจ consistency ระหว่าง proposal กับ TOR
- impact ใช้ในชั้น executive / strategic reporting มากกว่าใช้ผูกการตรวจรับงวดงาน

## 9) KPI review checklist
ถามทุกตัวว่า:
1. นี่วัดกิจกรรม ผลผลิต หรือผลลัพธ์
2. ใครเป็นเจ้าของข้อมูล
3. จะวัดอย่างไร
4. มี baseline/target ที่ยืนยันได้หรือยัง
5. เชื่อมกับ objective ไหน
6. เชื่อมกับ output หรือ benefit ไหน
7. ถ้า reviewer เห็น KPI นี้ เขาจะเข้าใจหรือไม่ว่า “อะไรดีขึ้น”

## 10) Placeholder table
| KPI ID | KPI statement | Type | Unit | Baseline | Target | Measurement method | Data source | Data owner | Cycle | Verify |
|---|---|---|---|---|---|---|---|---|---|---|
| KPI-01 | [ใส่ข้อความ KPI] | outcome | [หน่วย] | TBD | TBD | [วิธีวัด] | [แหล่งข้อมูล] | [owner] | [cycle] | human verify |

## 11) Source grounding for this draft
แหล่งยึดหลัก:
- v7 design package: KPI candidates เกิดจาก scoper, authoritative KPI table เกิดจาก proposal writer, compliance checker ตรวจ consistency ต่อจากนั้น
- proposal writer quality gate: KPI ต้อง outcome-anchored ไม่ใช่ activity-only
