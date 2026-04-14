# smart-city-project-taxonomy.md

สถานะ: working draft for source use only
บทบาท: taxonomy โครงการ Smart City / Government Digital เพื่อช่วย bounded scope และเลือก pattern การร่างเอกสารให้ถูกสาย
เจ้าของใช้งานหลัก: smart-city-project-scoper, technical-specification-normalizer

## 1) วิธีใช้ไฟล์นี้
ใช้เพื่อ:
- classify โครงการตั้งแต่ต้น
- กัน scope inflation
- ช่วยเลือก proposal language, KPI pattern, technical normalization pattern, และ TOR framing

กติกา:
- 1 project = 1 primary class + optional secondary class
- ถ้าเป็น multi-domain ให้ชี้ class หลักก่อนเสมอ
- ถ้าขอบเขตยังไม่แน่ ให้ mark class guess และขึ้น gap flag

## 2) Primary project classes

### Class SC-01: Public Safety / CCTV / Incident Evidence
คำอธิบาย:
โครงการที่มุ่งเพิ่มขีดความสามารถด้านการเฝ้าระวัง ความปลอดภัย การจัดการเหตุการณ์ หรือการเข้าถึงหลักฐานภาพ

deliverables ที่พบบ่อย:
- กล้อง/อุปกรณ์ภาคสนาม
- ระบบบริหารจัดการภาพ (VMS class)
- command/monitoring view
- storage / retrieval / evidence workflow
- training / SOP

scope boundary notes:
- แยกให้ชัดระหว่าง “ติดตั้งอุปกรณ์” กับ “ปรับปรุงกระบวนการตอบสนองเหตุ”
- ถ้าเชื่อมกับศูนย์สั่งการ ให้ระบุว่า command center เป็น secondary class

### Class SC-02: Traffic / Mobility / Transport Operations
คำอธิบาย:
โครงการที่เกี่ยวกับข้อมูลจราจร การควบคุมสัญญาณ การเฝ้าระวังการจราจร หรือการจัดการการเดินทาง

deliverables ที่พบบ่อย:
- sensors/controllers
- traffic monitoring dashboard
- event detection / reporting
- integration กับหน่วยควบคุมจราจร

scope boundary notes:
- แยกระหว่าง “วิเคราะห์ข้อมูล” กับ “ควบคุมระบบจราจร”
- ถ้ามีอุปกรณ์ภาคสนามจำนวนมาก ให้กัน scope survey/civil/electrical เพิ่ม

### Class SC-03: IoT / Environmental / Utility Monitoring
คำอธิบาย:
โครงการติดตามสภาพแวดล้อม สาธารณูปโภค หรือสถานะอุปกรณ์ผ่าน sensors และ data platform

deliverables ที่พบบ่อย:
- sensors/gateways
- data ingestion platform
- alerts / dashboards / reports
- maintenance / calibration plan

scope boundary notes:
- แยก sensor deployment จาก data platform และ analytics
- ระบุ parameter ที่วัดให้ชัด

### Class SC-04: Data Platform / Interoperability / Smart Data Integration
คำอธิบาย:
โครงการที่มุ่งบูรณาการข้อมูล เชื่อมโยงระบบข้อมูล หรือสร้างแพลตฟอร์มข้อมูลเพื่อสนับสนุนการบริหารงานและบริการสาธารณะ

deliverables ที่พบบ่อย:
- data model / dataset inventory
- API / ETL / integration services
- dashboards / analytics views
- governance artifacts
- user/admin training

scope boundary notes:
- แยกระหว่าง “platform” กับ “source system modernization”
- ถ้าไม่ได้รวม data cleansing/migration เต็มรูปแบบ ต้องเขียนว่าไม่รวม

### Class SC-05: Command Center / Operation Center / Integrated Monitoring
คำอธิบาย:
โครงการศูนย์ปฏิบัติการหรือศูนย์บริหารสถานการณ์ ที่รวมข้อมูลหลายระบบเพื่อสนับสนุนการสั่งการและตัดสินใจ

deliverables ที่พบบ่อย:
- room fit-out / AV / video wall
- integration view
- operational workflows / SOP
- dashboards / incident views
- training / handover

scope boundary notes:
- แยกระหว่าง “ห้องและอุปกรณ์” กับ “ระบบข้อมูล/ซอฟต์แวร์”
- หลีกเลี่ยงการรวมทุก domain จน TOR บวมเกินจริง

## 3) Secondary classes that may attach
- GOV-SVC: digital public service / citizen service transformation
- GOV-DOC: document/workflow/e-form/e-office
- GOV-DATA: data governance / open data / master data
- GOV-TRAIN: capacity building / training intensive component

## 4) Classification questions
ถาม 6 ข้อนี้:
1. โครงการนี้ส่งมอบ “อุปกรณ์”, “ระบบ”, “ข้อมูล”, “workflow”, หรือ “บริการ” เป็นหลัก
2. ผู้ใช้หลักคือใคร
3. ประโยชน์หลักเกิดที่หน้างานหรือที่ชั้นบริหาร
4. จำเป็นต้องเชื่อมข้อมูลหรือไม่
5. มีงานติดตั้งภาคสนามหรือไม่
6. มีองค์ประกอบศูนย์ปฏิบัติการหรือไม่

## 5) Scope boundary anti-patterns
- “รวมทุกระบบที่เกี่ยวข้องกับเมืองอัจฉริยะ”
- “เชื่อมโยงทุกหน่วยงานในจังหวัด”
- “พัฒนาระบบกลางครบวงจร” โดยไม่ระบุ use cases
- “พร้อม AI” โดยไม่ระบุ analytic function

## 6) Output structure by class
| Class | Proposal emphasis | KPI emphasis | TOR emphasis |
|---|---|---|---|
| SC-01 | public safety / incident response | outcome + output | device/system + acceptance evidence |
| SC-02 | mobility efficiency / traffic visibility | outcome + output | field integration + reporting |
| SC-03 | monitoring continuity / visibility | output + outcome | parameter / telemetry / maintenance |
| SC-04 | interoperability / data-driven governance | outcome | data model / API / governance |
| SC-05 | operational decision support | outcome + output | deliverable linkage across room/system/workflow |

## 7) Source grounding for this draft
แหล่งยึดหลัก:
- v7 design package: smart city domains ที่ recurring ได้แก่ CCTV, traffic, IoT, command center, data platform patterns
- ต้องใช้ taxonomy เพื่อช่วย scoper และ normalizer จัดกรอบงานก่อน draft ต่อ
