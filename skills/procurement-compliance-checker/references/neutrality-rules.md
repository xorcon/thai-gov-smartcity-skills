# neutrality-rules.md

สถานะ: working draft for source use only
บทบาท: rulebook สำหรับแปลง requirement ดิบหรือ vendor-authored specs ให้เป็น vendor-neutral, inspectable language
เจ้าของใช้งานหลัก: technical-specification-normalizer, tor-sow-drafter
หลักยึด: รักษา technical intent แต่ลบ brand bias, marketing wording, unverifiable claims

## 1) Core transformation rules

### Rule N-01: Replace brand names with functional class
- ไม่ใช้: กล้องยี่ห้อ X รุ่น Y
- ใช้: กล้องโทรทัศน์วงจรปิดประเภท [functional class] ที่มีคุณลักษณะตามที่กำหนด

### Rule N-02: Replace model-specific syntax with outcome/feature requirement
- ไม่ใช้: ต้องรองรับซอฟต์แวร์ [product name]
- ใช้: ต้องสามารถเชื่อมต่อ/แลกเปลี่ยนข้อมูลกับระบบที่หน่วยงานใช้งานอยู่ผ่าน [interface/protocol] ที่ยืนยันแล้ว

### Rule N-03: Remove marketing adjectives
คำที่ควรลบหรือแปลง:
- ล้ำสมัย
- ระดับโลก
- อัจฉริยะที่สุด
- ครบวงจรที่สุด
- next-generation

### Rule N-04: Convert “best-in-class” wording into measurable criteria
- ไม่ใช้: ภาพคมชัดมาก
- ใช้: คุณภาพภาพต้องเป็นไปตาม [measurable attribute] ที่หน่วยงานยืนยันแล้ว

### Rule N-05: Convert brochure bullets into requirement statements
- ไม่ใช้: AI-powered smart analytics
- ใช้: ระบบต้องรองรับการวิเคราะห์ [use case] ตามที่ระบุในขอบเขตงาน และผลการทำงานต้องตรวจสอบได้ตามเกณฑ์ที่กำหนด

### Rule N-06: Separate mandatory from optional
ถ้าข้อกำหนดหนึ่งข้อรวมหลายฟังก์ชัน ให้แตกเป็น mandatory / optional / future consideration

### Rule N-07: Separate product requirement from service requirement
เช่นอุปกรณ์, ติดตั้ง, ปรับแต่ง, อบรม, รับประกัน ต้องไม่เขียนรวมในบรรทัดเดียว

### Rule N-08: Write compatibility in interface terms, not vendor terms
- ใช้ protocol, API, data format, integration pattern
- ไม่ใช้ชื่อผู้ผลิต เว้นแต่มี justifiable legacy constraint ที่ human verify แล้ว

### Rule N-09: Convert “must include everything necessary” into bounded list
- ไม่ใช้: รวมอุปกรณ์และซอฟต์แวร์ที่จำเป็นทั้งหมด
- ใช้: ต้องรวมองค์ประกอบอย่างน้อยตามรายการ A, B, C และองค์ประกอบประกอบอื่นที่จำเป็นต่อการใช้งานตามขอบเขตงานที่ระบุ

### Rule N-10: Every requirement must answer “how would acceptance check this?”
ถ้าตอบไม่ได้ requirement ยังไม่พร้อม

## 2) Domain-specific starter rules

### 2.1 CCTV / Public Safety
N-CCTV-01:
- ไม่ใช้ชื่อยี่ห้อ, รุ่น, chipset
- ให้ระบุ class, purpose, environment, interface, evidence for acceptance

N-CCTV-02:
- ข้อกำหนดด้านภาพต้องเขียนเป็นตรวจสอบได้ ไม่ใช้คำว่า “ชัดมาก” หรือ “คมชัดสูงมาก” เฉยๆ

N-CCTV-03:
- ความสามารถด้าน analytics ต้องผูกกับ use case จริง เช่น intrusion, crowd, line crossing ถ้า owner ยืนยันแล้ว

N-CCTV-04:
- หากอ้าง night vision / low light ต้องระบุวิธีตรวจ ไม่ใช่คำโฆษณา

N-CCTV-05:
- หากมี compatibility กับ VMS เดิม ให้เขียนเป็น integration/interface requirement ก่อน brand reference

N-CCTV-06:
- ห้ามอ้าง “รองรับกล้องทุกยี่ห้อ” ถ้าไม่มีฐานพิสูจน์

### 2.2 Traffic / Mobility
N-TRF-01:
- sensor/controller requirement ต้องแยก hardware, communications, data reporting, management interface

N-TRF-02:
- คำว่า real-time ต้องมีบริบทการใช้งานหรือ latency requirement ที่ human verify ได้

N-TRF-03:
- dashboard requirement ต้องระบุข้อมูลที่ต้องเห็น ไม่ใช่เพียง “dashboard อัจฉริยะ”

N-TRF-04:
- predictive / AI traffic wording ต้องเปลี่ยนเป็น specific analytic function หรือถ้าไม่ยืนยันให้ลบ

### 2.3 IoT / Environmental Monitoring
N-IOT-01:
- ระบุ parameter ที่วัด, ความถี่, data transmission pattern, evidence of reporting

N-IOT-02:
- ห้ามเขียน battery life / range / coverage จาก brochure โดยไม่ยืนยัน source

N-IOT-03:
- gateway/platform requirement ต้องแยก device layer, communication layer, application layer

N-IOT-04:
- cloud requirement ต้องเน้น deployment/availability/data handover condition มากกว่าชื่อผู้ให้บริการ

### 2.4 Data Platform / Integration
N-DATA-01:
- ใช้คำว่า dataset, metadata, API, data quality, access control, audit trail แทนคำคลุมเครืออย่าง “ศูนย์กลางข้อมูลอัจฉริยะ”

N-DATA-02:
- integration requirement ต้องระบุ source/target system class และรูปแบบการแลกเปลี่ยนข้อมูล

N-DATA-03:
- ห้ามใช้คำว่า big data / AI / single pane of glass ถ้าไม่มี functional description

N-DATA-04:
- ถ้าระบุ master data / interoperability ต้องโยงกับเจ้าของข้อมูลและการใช้งานจริง

### 2.5 Command Center / Operation Center
N-CC-01:
- ต้องแยก room fit-out, hardware, video wall, software, workflow, SOP, training, maintenance ออกจากกัน

N-CC-02:
- คำว่า centralized monitoring ต้องแตกเป็น use cases และ user roles

N-CC-03:
- ห้ามใช้คำว่า “รองรับทุกเหตุการณ์” ให้ระบุ event classes หรือ operational scenarios

## 3) Rewrite patterns

### Pattern A: Brand-specific to neutral
Original:
- ใช้กล้องรุ่น ABC-9000 พร้อมซอฟต์แวร์ DEF VMS
Neutral:
- ใช้ระบบกล้องและระบบบริหารจัดการภาพที่รองรับการทำงานตาม use cases ที่กำหนด และเชื่อมต่อกับระบบที่หน่วยงานใช้งานอยู่ได้ตาม interface ที่ยืนยันแล้ว

### Pattern B: Marketing to inspectable
Original:
- ระบบอัจฉริยะครบวงจรพร้อม AI ระดับสูง
Neutral:
- ระบบต้องรองรับฟังก์ชัน [รายการ] และมีหลักฐานการทดสอบ/สาธิตผลการทำงานตามเกณฑ์ที่กำหนด

### Pattern C: Vague performance to measurable placeholder
Original:
- ระบบต้องมีความเสถียรสูง
Neutral:
- ระบบต้องมีเกณฑ์ด้านความต่อเนื่องการใช้งาน/การให้บริการตามที่หน่วยงานยืนยันไว้ และสามารถตรวจสอบได้จากหลักฐานการทดสอบหรือรายงานการใช้งาน

## 4) Red-flag escalation rules
flag ทันทีเมื่อพบ:
- มีชื่อยี่ห้อ/รุ่นโดยไม่มี documented justification
- มี marketing adjectives แทนข้อกำหนด
- requirement ใดตรวจรับไม่ได้
- requirement ใดทำให้เหลือผู้เสนอราคาได้แคบผิดปกติ
- compatibility ถูกใช้เป็นข้ออ้างเพื่อ lock brand โดยไม่มี interface reasoning

## 5) Output format required from normalizer
| requirement_id | original_text | issue_type | normalized_text | rationale | risk_flag | needs_human_decision |
|---|---|---|---|---|---|---|

## 6) Source grounding for this draft
แหล่งยึดหลัก:
- v7 design package: normalizer เป็น owner หลักของ brand-lock detection/transformation และ TOR drafter ห้าม re-normalize raw vendor language
- คู่มือ TOR: specs ต้องไม่ล็อกสเปก เปิดกว้างต่อการแข่งขัน และช่วยให้ตรวจรับได้
