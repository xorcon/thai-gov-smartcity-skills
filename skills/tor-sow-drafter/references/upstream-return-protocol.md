# upstream-return-protocol.md

สถานะ: working draft for source use only
บทบาท: shared protocol สำหรับการส่งงานกลับ upstream เมื่อ `procurement-compliance-checker` พบ critical contradiction หรือ blocking inconsistency
ขอบเขต: ใช้กับ wave-1 portfolio ทั้ง 5 skills

## 1) Purpose
ไฟล์นี้กำหนดวิธีวนรอบแก้ไขอย่างมีวินัย เพื่อไม่ให้เกิด infinite retry, local patching ที่ผิด owner, หรือการ re-submit แบบไม่มีหลักฐาน

## 2) Core rules
1. `procurement-compliance-checker` เป็นผู้เปิด return loop เมื่อพบ critical contradiction หรือ blocking inconsistency
2. ต้องส่งกลับไปยัง skill owner ที่ถูกต้องเท่านั้น
3. ห้าม downstream skill patch ข้าม owner chain
4. อนุญาต automated remediation ได้ไม่เกิน 2 รอบ
5. หากครบ 2 รอบแล้วยังมี blocking issue ให้หยุดที่ `HUMAN HOLD`

## 3) Routing matrix
| Issue family | Return owner |
|---|---|
| scope inflation / project misclassification / scope-boundary violation | smart-city-project-scoper |
| objective / benefit / KPI / budget-rationale contradiction | government-proposal-writer |
| brand-lock contamination / non-neutral requirement carryover / raw vendor language not yet normalized | technical-specification-normalizer |
| TOR ambiguity / acceptance logic / milestone-payment linkage / bidder qualification contradiction | tor-sow-drafter |

## 4) Return package format
ทุก return package ต้องมีอย่างน้อย:
- return_status
- original_status
- original_finding_ids
- blocking_issue_summary
- required_remediation
- remediation_owner
- rereview_scope
- iteration_count
- evidence_required_for_rereview

### 4.1 Suggested structured table
| field | meaning |
|---|---|
| return_status | returned_for_remediation / human_hold |
| original_status | go / conditional_go / hold / no_go |
| original_finding_ids | finding ids ที่ทำให้ต้องส่งกลับ |
| blocking_issue_summary | สรุป contradiction หรือ blocking issue |
| required_remediation | สิ่งที่ต้องแก้โดย owner |
| remediation_owner | skill owner หรือ human owner |
| rereview_scope | full_package / affected_sections_only |
| iteration_count | 1, 2 |
| evidence_required_for_rereview | หลักฐานที่ต้องแนบกลับ |

## 5) Delta patch vs full re-draft rule
ใช้ `affected_sections_only` ได้เมื่อ:
- finding จำกัดอยู่ใน section หรือ clause ที่ระบุได้ชัด
- ไม่กระทบ scope class, KPI authority, pathway logic, หรือ document role

ต้องใช้ `full_package` เมื่อ:
- project class เปลี่ยน
- scope boundary เปลี่ยน
- authoritative KPI เปลี่ยน
- pathway assumption เปลี่ยน
- normalized requirement set เปลี่ยนในระดับที่กระทบ TOR โครงหลัก

## 6) Iteration ceiling
- รอบที่ 1: อนุญาต automated remediation
- รอบที่ 2: อนุญาต automated remediation พร้อม explicit note ว่านี่คือ final automated pass
- หลังรอบที่ 2: ถ้ายังมี blocking issue ให้ตั้งสถานะ `HUMAN HOLD`

## 7) Required evidence for re-review
ผู้รับเรื่อง upstream ต้องส่งกลับอย่างน้อย:
- original_finding_ids ที่ตอบสนองแล้ว
- remediation summary
- changed sections or changed tables
- assumptions changed, if any
- outstanding gap flags that remain

## 8) Stop conditions
หยุด automated loop ทันทีเมื่อ:
- blocker ต้องอาศัย legal/procurement judgment
- blocker ต้องอาศัย owner confirmation ที่ยังไม่มี
- blocker ทำให้เปลี่ยน project scope or pathway materially
- blocker ยังคงอยู่หลัง automated pass รอบที่ 2

## 9) Output label for escalated cases
ใช้ประโยคนี้:
`HUMAN HOLD — Automated remediation limit reached or owner/procurement/legal judgment is still required before re-review.`

## 10) Source grounding for this draft
แหล่งยึดหลัก:
- Claude review: upstream return loop lacks iteration protocol, return package format, and terminal stop condition
- v7 portfolio logic: compliance checker เป็น terminal gate และต้องส่ง critical contradiction กลับ upstream ตาม owner chain
