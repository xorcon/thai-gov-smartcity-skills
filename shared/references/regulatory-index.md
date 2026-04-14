# regulatory-index.md

สถานะ: working draft for source use only
บทบาท: ดัชนีอ้างอิงกฎหมาย/ระเบียบ/แผน เพื่อ map “ประเภทประเด็น” ไปสู่ “สิ่งที่ต้องเช็ก” ใน proposal, TOR และ compliance review
ข้อสำคัญ: ไฟล์นี้ไม่ใช่ legal memo และไม่ใช่ฐานให้ AI อ้างมาตราแบบ definitive โดยไม่มี human verify

## 1) วิธีใช้ไฟล์นี้
ใช้เพื่อ:
- เลือกชุดประเด็นตรวจตามประเภทงาน
- เตือนว่าเรื่องใดต้องให้ human verify ก่อนออกเอกสารจริง
- ช่วย `tor-sow-drafter` และ `procurement-compliance-checker` เชื่อม “ข้อกำหนดเอกสาร” กับ “ความเสี่ยงกฎหมาย/ธรรมาภิบาล/นโยบาย”

ห้ามใช้เพื่อ:
- ฟันธงวิธีจัดซื้อจัดจ้างโดยอัตโนมัติ
- อ้างมาตรา/วงเงิน/threshold หากยังไม่ยืนยันจากแหล่งที่ใช้บังคับ ณ ขณะนั้น

## 2) ดัชนีหลักตามกลุ่มเอกสารอ้างอิง

### 2.1 กลุ่มกฎหมายจัดซื้อจัดจ้างภาครัฐ
เอกสารหลัก:
- พระราชบัญญัติการจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560
- ระเบียบกระทรวงการคลังว่าด้วยการจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560
- ระเบียบกระทรวงการคลังฯ (ฉบับแก้ไขเพิ่มเติม)

ใช้เมื่อ:
- ตรวจ pathway
- ตรวจความสอดคล้องของ TOR และการคัดเลือก
- ตรวจความเป็นธรรมในการแข่งขัน
- ตรวจการวางแผนจัดซื้อจัดจ้าง / e-GP / คุณสมบัติ / การตรวจรับ / การชำระเงิน

ประเด็นที่ต้องเช็ก:
- ความคุ้มค่า
- ความโปร่งใส ตรวจสอบได้
- การแข่งขันอย่างเป็นธรรม
- การไม่ขัดผลประโยชน์ร่วมกัน
- การใช้ระบบ e-GP และการจัดทำแผนจัดซื้อจัดจ้าง
- การอิงราคากลาง/ราคาอ้างอิงอย่างเหมาะสม

สถานะการใช้งานใน portfolio:
- proposal writer: ใช้เชิงระวัง ไม่ใช้เพื่ออ้างกฎหมายลึก
- tor drafter: ใช้เชิงโครงและ risk note
- compliance checker: ใช้เป็นฐานหลักของ procurement/governance review

### 2.2 กลุ่มคู่มือ TOR และแนวทางการเขียน specs
เอกสารหลัก:
- คู่มือการจัดทำ TOR

ใช้เมื่อ:
- ร่าง TOR/SOW
- ตรวจความชัดเจนของขอบเขตงาน
- ตรวจ inspectability / acceptance readiness
- ตรวจ vendor-neutrality เบื้องต้น

ประเด็นที่ต้องเช็ก:
- TOR ต้องชัดเจนพอสำหรับตรวจรับ
- specs ต้องไม่กว้างเกินไปและไม่ล็อกสเปก
- ต้องเปิดกว้างต่อการแข่งขัน
- ส่วนประกอบขั้นต่ำของ TOR
- คุณสมบัติผู้เสนอราคาต้องสัมพันธ์กับงาน
- เงื่อนไขการชำระเงินต้องโยงกับการส่งมอบงาน

### 2.3 กลุ่มกฎหมายและแผนด้านรัฐบาลดิจิทัล
เอกสารหลัก:
- พระราชบัญญัติการบริหารงานและการให้บริการภาครัฐผ่านระบบดิจิทัล พ.ศ. 2562
- พระราชบัญญัติการปฏิบัติราชการทางอิเล็กทรอนิกส์ พ.ศ. 2565
- แผนพัฒนารัฐบาลดิจิทัลของประเทศไทย พ.ศ. 2566-2570

ใช้เมื่อ:
- เขียน proposal เชิงนโยบาย
- ตรวจว่าโครงการ digital/public service สอดคล้องกับหลักภาครัฐดิจิทัลหรือไม่
- ร่าง requirements ด้านบริการดิจิทัล ข้อมูล การเชื่อมโยง และธรรมาภิบาล

ประเด็นที่ต้องเช็ก:
- citizen-centric service
- transparency / open government
- interoperability / data exchange
- data governance
- digital public service
- security / privacy / identity / e-service capability
- การลดเอกสารซ้ำซ้อน

### 2.4 กลุ่มยุทธศาสตร์ชาติและแผนพัฒนาดิจิทัลระดับชาติ
เอกสารหลัก:
- ยุทธศาสตร์ชาติ 20 ปี (พ.ศ. 2561-2580)
- นโยบายและแผนระดับชาติว่าด้วยการพัฒนาดิจิทัลเพื่อเศรษฐกิจและสังคม
- แผนที่เกี่ยวข้องของหน่วยงาน/ท้องถิ่น

ใช้เมื่อ:
- proposal writer ต้องเขียน rationale และ strategic alignment
- scoper ต้องจัดกรอบโครงการไม่ให้หลุดเจตนาระดับรัฐ

ประเด็นที่ต้องเช็ก:
- การยกระดับบริการภาครัฐ
- การลดความเหลื่อมล้ำและเพิ่มการเข้าถึง
- การยกระดับขีดความสามารถของภาครัฐและประชาชน
- การใช้ดิจิทัลเพื่อเพิ่มประสิทธิภาพ โปร่งใส และบูรณาการ

## 3) Mapping table: issue type -> reference family -> review questions
| Issue type | เอกสารอ้างอิงหลัก | คำถามตรวจ | ใช้กับ skill |
|---|---|---|---|
| Strategic alignment | ยุทธศาสตร์ชาติ / แผนรัฐบาลดิจิทัล / แผนหน่วยงาน | โครงการนี้สอดคล้องกับภารกิจและทิศทางรัฐอย่างไร | scoper, proposal writer |
| Procurement pathway | พ.ร.บ.จัดซื้อจัดจ้าง / ระเบียบการคลัง / แนวปฏิบัติหน่วยงาน | งานนี้เป็นซื้อ/จ้าง/ที่ปรึกษา/ออกแบบ/ก่อสร้าง หรือรูปแบบใด | tor drafter, compliance checker |
| TOR minimum structure | คู่มือ TOR | TOR มีหัวข้อขั้นต่ำครบหรือไม่ | tor drafter |
| Vendor-neutrality | คู่มือ TOR / neutrality-rules / red-flag-library | ข้อกำหนดใดเสี่ยง lock spec หรือกีดกันการแข่งขัน | normalizer, tor drafter, compliance checker |
| Acceptance readiness | คู่มือ TOR / v7 linkage rules | สิ่งส่งมอบทุกชิ้นตรวจรับได้หรือไม่ | tor drafter, compliance checker |
| Payment linkage | คู่มือ TOR / ระเบียบจัดซื้อจัดจ้าง / v7 linkage rules | การจ่ายเงินผูกกับผลส่งมอบและหลักฐานหรือไม่ | tor drafter, compliance checker |
| Data governance / interoperability | แผนรัฐบาลดิจิทัล / กฎหมายภาครัฐดิจิทัล | มีการเชื่อมโยงข้อมูล ธรรมาภิบาล และการเข้าถึงอย่างเหมาะสมหรือไม่ | proposal writer, tor drafter |
| e-service / citizen convenience | แผนรัฐบาลดิจิทัล / พ.ร.บ.ปฏิบัติราชการทางอิเล็กทรอนิกส์ | โครงการช่วยลดขั้นตอนหรืออำนวยความสะดวกแก่ประชาชนอย่างไร | proposal writer |
| Evidence gaps | ทุกชุด | claim ใดไม่มีฐานข้อมูลยืนยัน | proposal writer, compliance checker |

## 4) Regulatory checks by workflow stage

### Stage A: Scoping
เช็กหลัก:
- โครงการอยู่ในภารกิจรัฐ/ภารกิจหน่วยงานหรือไม่
- คำอธิบายโครงการหลุดไปสู่ mega-scope หรือไม่
- โครงการแตะข้อมูล/การให้บริการ/ความมั่นคงปลอดภัยหรือไม่

### Stage B: Proposal writing
เช็กหลัก:
- การอ้าง strategic alignment มีฐานหรือไม่
- ภาษาที่ใช้สอดคล้องกับหลักบริการภาครัฐสะดวก โปร่งใส ทันสมัย ตอบโจทย์ประชาชนหรือไม่
- benefits และ KPI เชื่อมกับผู้รับบริการ/ภารกิจรัฐจริงหรือไม่

### Stage C: Requirement normalization
เช็กหลัก:
- มี brand-lock หรือ marketing claims หรือไม่
- requirement แต่ละข้อ inspectable หรือไม่
- compatibility requirement ถูกเขียนในรูป neutral language หรือยัง

### Stage D: TOR drafting
เช็กหลัก:
- TOR มีหัวข้อขั้นต่ำครบหรือไม่
- คุณสมบัติผู้เสนอราคาจำเป็นและเป็นธรรมหรือไม่
- deliverable / acceptance / payment linkage สมเหตุสมผลหรือไม่
- มี clauses ที่ยังต้อง human verify หรือไม่

### Stage E: Compliance checking
เช็กหลัก:
- proposal กับ TOR ขัดกันหรือไม่
- KPI กับ deliverable ขัดกันหรือไม่
- payment/acceptance ตรวจสอบได้หรือไม่
- มี evidence gap, legal gap, pathway gap หรือไม่

## 5) Risk-coded issues
ใช้ code ต่อไปนี้ใน compliance report
- REG-01: legal reference not verified
- REG-02: pathway not verified
- REG-03: qualification clause may be overly restrictive
- REG-04: requirement may create unfair competition risk
- REG-05: payment clause not linked to acceptance evidence
- REG-06: data governance / privacy / security basis unclear
- REG-07: strategic alignment claim unsupported
- REG-08: baseline / target / statistics unsupported

## 6) Human verify checklist
ต้อง verify โดยมนุษย์ก่อนใช้ภายนอกทุกครั้ง:
- กฎหมายหรือระเบียบที่ใช้บังคับล่าสุด
- วิธีจัดซื้อจัดจ้างและ threshold routing
- ข้อกำหนดคุณสมบัติผู้เสนอราคา
- เงื่อนไขการชำระเงิน ค่าปรับ หลักประกัน รับประกัน
- ข้อกำหนดเกี่ยวกับข้อมูลส่วนบุคคล/ความมั่นคงปลอดภัย/การเชื่อมโยงข้อมูล
- ข้อความอ้าง strategic alignment ในระดับหน่วยงาน

## 7) Source grounding for this draft
แหล่งยึดหลัก:
- v7 design package: regulatory-index ใช้เป็น reference หลักของ tor drafter และ compliance checker
- แผนรัฐบาลดิจิทัล 2566-2570: เน้นบริการภาครัฐสะดวก โปร่งใส ทันสมัย ตอบโจทย์ประชาชน, interoperability, data governance, digital services
- กฎหมาย/ระเบียบจัดซื้อจัดจ้าง: ใช้เป็นฐานของ pathway, transparency, fair competition, e-GP, governance
- คู่มือ TOR: ใช้เป็นฐานของ TOR structure, clarity, inspectability, non-brand-lock
