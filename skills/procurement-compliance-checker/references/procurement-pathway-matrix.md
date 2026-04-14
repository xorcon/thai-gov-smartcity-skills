# procurement-pathway-matrix.md

สถานะ: working draft for source use only
บทบาท: matrix สำหรับ route ประเภทงานไปสู่ “แนวโครง TOR และชุดตรวจ compliance” ระดับสูง
ข้อจำกัดสำคัญ: ไฟล์นี้ไม่ใช้ตัด threshold หรือวิธีจัดซื้อจัดจ้างอัตโนมัติ ต้องให้ human verify ทุกครั้ง

## 1) วิธีใช้ไฟล์นี้
ใช้เพื่อถามคำถามให้ถูก ไม่ใช่เพื่อฟันธงแทนเจ้าหน้าที่พัสดุ

workflow:
1. ระบุ nature of procurement
2. ระบุ deliverable pattern
3. ระบุ risk pattern
4. เลือก TOR structure family
5. ส่งต่อ human verify pathway

## 2) High-level pathway families

### PW-01 ซื้อ/จัดหาอุปกรณ์หรือระบบสำเร็จรูปพร้อมงานประกอบ
เหมาะเมื่อ:
- output หลักคือสินค้า/ครุภัณฑ์/ระบบสำเร็จรูป
- มี installation, configuration, testing เป็นส่วนประกอบ

ตัวอย่าง:
- กล้อง CCTV พร้อมอุปกรณ์ประกอบ
- อุปกรณ์ video wall
- sensors/gateways

TOR emphasis:
- คุณลักษณะเฉพาะ
- การติดตั้งและทดสอบ
- deliverables / acceptance by item and function

### PW-02 จ้างบริการ/จ้างทำของ/พัฒนาระบบ
เหมาะเมื่อ:
- output หลักคือบริการ พัฒนา ปรับแต่ง เชื่อมระบบ หรือดำเนินงาน

ตัวอย่าง:
- พัฒนา dashboard
- เชื่อมโยงข้อมูล
- ปรับปรุง workflow / digital service

TOR emphasis:
- ขอบเขตงาน
- work packages
- service outputs
- acceptance by functionality and documentation

### PW-03 จ้างที่ปรึกษา
เหมาะเมื่อ:
- output หลักเป็นการศึกษา ออกแบบเชิงนโยบาย วิเคราะห์ วางแผน หรือให้คำปรึกษา

ตัวอย่าง:
- master plan
- feasibility study
- architecture / strategy advisory

TOR emphasis:
- methodology
- team qualification
- workplan
- reports / workshops / advisory outputs

### PW-04 จ้างออกแบบหรือควบคุมงาน
เหมาะเมื่อ:
- output หลักเป็นแบบหรือการควบคุมงานก่อสร้าง/ติดตั้งลักษณะก่อสร้าง

TOR emphasis:
- design/control deliverables
- approval workflow
- technical review evidence

### PW-05 งานก่อสร้างหรือปรับปรุงพื้นที่
เหมาะเมื่อ:
- มี civil/electrical/room fit-out/component installation ที่เป็นงานก่อสร้างเด่นชัด

TOR emphasis:
- แบบ/รายการก่อสร้าง
- site readiness
- inspection stages
- coordination with equipment/system package

## 3) Matrix by project shape
| Project shape | Likely pathway family | Drafting caution |
|---|---|---|
| CCTV new deployment | PW-01 or mixed PW-01/PW-02 | แยกสินค้า/ติดตั้ง/ซอฟต์แวร์/อบรม |
| CCTV VMS integration | PW-02 | ระวัง brand-lock จากระบบเดิม |
| Traffic monitoring platform | PW-02 or mixed | แยก field devices กับ platform |
| IoT sensor rollout | PW-01 or mixed | แยก sensor, gateway, platform, maintenance |
| Data platform / interoperability | PW-02 | เน้น data/API/governance outputs |
| Command center room + system | mixed PW-01/PW-02/PW-05 | เสี่ยง scope inflation สูง |
| Feasibility / roadmap / architecture study | PW-03 | อย่าเขียนเหมือน system delivery TOR |

## 4) Route questions for human verification
ถามเจ้าของงานหรือฝ่ายพัสดุเสมอ:
1. งานนี้ถือเป็นซื้อ จ้างบริการ จ้างที่ปรึกษา จ้างออกแบบ/ควบคุมงาน หรือก่อสร้าง
2. งานนี้ใช้เงินประเภทใด และมีเงื่อนไขเฉพาะหรือไม่
3. มีข้อกำหนดของหน่วยงาน/ท้องถิ่น/หน่วยกลางเพิ่มเติมหรือไม่
4. มีการแบ่ง lot / แบ่ง package หรือไม่
5. อะไรคือ deliverable หลักของสัญญา

## 5) Compliance check sets by pathway family
| Pathway family | Check set หลัก |
|---|---|
| PW-01 | spec neutrality, item acceptance, warranty, installation evidence, delivery schedule |
| PW-02 | SOW clarity, functional acceptance, documentation, training, milestone linkage |
| PW-03 | methodology clarity, team qualification fairness, report deliverables, acceptance of advisory outputs |
| PW-04 | design/control deliverables, review cycles, professional responsibility, inspection records |
| PW-05 | construction scope, drawings/specs, site conditions, stage inspection, interface with system package |

## 6) Mixed-pathway warning
ถ้าโครงการเดียวมีทั้ง:
- room fit-out
- devices
- software platform
- data integration
- training/operations support
ให้ขึ้น warning ว่าอาจต้องแตก package หรืออย่างน้อยต้องแยก work packages ใน TOR ให้ชัด

## 7) Output flag language
ใช้ประโยคนี้เมื่อยังไม่ยืนยัน pathway:
`PATHWAY FLAG — Current draft uses a provisional pathway assumption for document structuring only. Final procurement pathway, method, and clause applicability require human verification by the responsible procurement owner.`

## 8) Source grounding for this draft
แหล่งยึดหลัก:
- v7 design package: procurement pathway matrix เป็น shared reference ของ tor drafter และ compliance checker
- กฎหมาย/ระเบียบจัดซื้อจัดจ้าง: pathway ส่งผลต่อโครง TOR และ compliance rules แต่ human verify ยังจำเป็น
- คู่มือ TOR: มีตัวอย่าง TOR หลาย family เช่น จ้างทั่วไป จ้างที่ปรึกษา จัดซื้อทั่วไป จัดซื้อคอมพิวเตอร์ จ้างออกแบบ จ้างควบคุมงาน
