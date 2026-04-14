# gap-flag-format.md

สถานะ: working draft for source use only
บทบาท: รูปแบบกลางของ incomplete-input protocol สำหรับทุก skill ใน wave-1 portfolio

## 1) Core rule
เมื่อข้อมูลขาดจนมีผลต่อคุณภาพ/ความน่าเชื่อถือของ draft ให้เลือกหนึ่งในสามแบบ:
- Halt
- Proceed with caveat
- Escalate to human verify

ห้ามใช้การเดาแทน gap flag

## 2) Standard flag formats

### 2.1 General gap flag
`GAP FLAG — Missing input: [field]. Impact: [risk]. Required from: [owner].`

ตัวอย่าง:
`GAP FLAG — Missing input: baseline KPI data. Impact: target cannot be set credibly. Required from: project owner.`

### 2.2 Pathway flag
`PATHWAY FLAG — Procurement pathway is not yet verified. Current structure is provisional and must be reviewed by the responsible procurement owner before external use.`

### 2.3 Legal flag
`LEGAL FLAG — Legal or regulatory basis has not been confirmed at clause level. Do not treat this draft as certified legal/procurement compliance.`

### 2.4 Data/baseline flag
`DATA FLAG — Baseline, target, statistic, or existing-system claim is not verified. Placeholder retained for human confirmation.`

### 2.5 Authority flag
`AUTHORITY FLAG — Approval chain, document owner, or responsible agency unit is not confirmed. Final submission language requires human verification.`

## 3) Severity guide
| Severity | Use when | Default action |
|---|---|---|
| Blocking | ถ้าขาดแล้วเอกสารเสี่ยงหลอกหรือผิดทิศ | halt / return upstream |
| Major | draft ต่อได้แต่ยังใช้ภายนอกไม่ได้ | proceed with caveat |
| Moderate | ใช้เพื่อ working draft ได้ | proceed with caveat |
| Minor | ปรับปรุงคุณภาพ | note only |

## 4) Suggested structured format for reports
| flag_id | type | missing_input | impact | owner | severity | action |
|---|---|---|---|---|---|---|

## 5) Skill-specific usage hints

### proposal writer
flag ที่พบบ่อย:
- budget figure missing
- baseline/target missing
- agency plan reference not verified
- beneficiary segmentation unclear

### tor drafter
flag ที่พบบ่อย:
- procurement pathway not verified
- normalized specs missing
- payment amounts not confirmed
- warranty/support terms not confirmed

### compliance checker
flag ที่พบบ่อย:
- evidence citation absent
- clause ownership unclear
- proposal/TOR mismatch unresolved

## 6) Decision rule table
| Situation | Required behavior |
|---|---|
| Missing project objective | Halt |
| Missing target agency/owner | Halt or AUTHORITY FLAG |
| Missing final budget figure but structure still useful | Proceed with DATA FLAG |
| Missing procurement pathway for final TOR | Halt or PATHWAY FLAG |
| Missing clause-level legal confirmation | Proceed with LEGAL FLAG and human review |

## 7) Standard footer block
ใช้ footer นี้ท้าย draft เมื่อมีช่องว่างข้อมูล:

### Assumptions and unresolved inputs
- [flag 1]
- [flag 2]
- [flag 3]

### Human verification required before external use
- [รายการ]

## 8) Source grounding for this draft
แหล่งยึดหลัก:
- v7 design package: shared incomplete-input protocol กำหนด halt / proceed with caveat / never assume และรูปแบบ gap flag กลาง
