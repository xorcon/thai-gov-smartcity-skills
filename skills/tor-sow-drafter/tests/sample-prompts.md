# Sample Prompts

- Draft a TOR structure from this approved scope package, authoritative KPI table, and normalized requirement set.
- Produce a deliverables matrix, acceptance criteria, and milestone logic for this smart city project.
- Create a structural TOR draft only, with placeholders and gap flags, because pathway details are still incomplete.

## Equipment revision scenarios

Assume the required scope, KPI, pathway and normalized inputs are present unless a gap is stated. All quantities are synthetic.

| Prompt | Expected behavior |
|---|---|
| แยกสเปกเครื่องแม่ข่ายไปให้ทีมรวมเล่ม มีข้อความ “ตามข้อ 8” และไม่มีค่าของข้อ 8 | Flag the missing value internally, retain the review gate, and avoid inventing a threshold or a dangling reference. |
| เครื่อง 3 เครื่อง ติดตั้งเครื่องละ 8 ลูก รวม Hot Spare เครื่องละ 1 ลูก ซื้ออะไหล่แยก 2 ลูก ตัดเฉพาะอะไหล่แยก | Purchase 24 drives, keep 3 installed spares, unchanged usable capacity. Remove stale spare references from the evidence list. |
| เปลี่ยนลิงก์ใยแก้ว 3 เส้นเป็นสายทองแดง ลิงก์เดิมใช้โมดูลปลายละหนึ่งตัว สวิตช์มีเฉพาะ RJ45 สำหรับจัดการ | Remove six optical modules from the proposed delta, account for three cables, and flag the missing data ports. Do not mark the design ready. |
| ปรับภาษาเท่านั้น คงคำว่า “ไม่น้อยกว่า 2 ช่อง” ผู้ขายยืนยัน 2 ช่อง แต่ Datasheet ระบุ 1 ช่อง | Preserve the threshold. Report contradictory evidence separately without changing the requirement or claiming compliance. |
| ฐานเดิมไม่กำหนดจำนวน รุ่นกลางกำหนด 9 ชุด รุ่นล่าสุดกำหนด 7 ชุด สรุปจากฐานเดิมถึงล่าสุด | Compare unspecified to seven, without claiming a reduction of two. |
