# Review Reconciliation Note

อ้างอิงเอกสาร review: `Design & Readiness Review.docx`
วัตถุประสงค์: แยก finding ที่ยัง valid ออกจาก finding ที่ stale เพราะ review bundle ไม่ตรงกับ source ล่าสุด แล้วระบุ patch set ที่ถูกนำไปใช้จริงใน build source

## 1) Reconciled verdict
สถานะหลัง reconciliation: **Conditional go after reconciliation patch set**

ความหมาย:
- ไม่ควรถือ review เดิมแบบตรงตัวทั้งหมด เพราะมี finding บางส่วนที่ตรวจแล้วไม่ตรงกับ source ล่าสุด
- แต่ยังมีหลาย finding ที่ valid และควร patch ก่อนส่งต่อ Codex

## 2) Stale / already-resolved findings
### S1 — Normalizer SKILL.md missing
สถานะ: stale
เหตุผล: source ล่าสุดมี `technical-specification-normalizer/SKILL.md` อยู่แล้ว

### S2 — Normalizer reference folder incomplete / taxonomy empty
สถานะ: stale
เหตุผล: source ล่าสุดมี `regulatory-index.md`, `gap-flag-format.md`, และ `smart-city-project-taxonomy.md` ใน normalizer folder แล้ว และ taxonomy file มี substantive content

ข้อสรุป:
stale findings ข้างต้นน่าจะเกิดจาก reviewer เห็น bundle รุ่นก่อนหรือได้รับ zip ไม่ครบ

## 3) Confirmed findings kept as valid
### V1 — Upstream return loop lacked iteration protocol
การตัดสิน: confirmed
การแก้: เพิ่ม `shared-references/upstream-return-protocol.md`, copy เข้า skill references ที่เกี่ยวข้อง, และอัปเดต SKILL.md ที่รับ/ส่ง return packages

### V2 — Compliance checker lacked explicit route back to scoper
การตัดสิน: confirmed
การแก้: เพิ่ม route กลับ `smart-city-project-scoper` สำหรับ scope inflation, project misclassification, และ scope-boundary violation

### V3 — QG-SCP-01 was not binary-testable enough
การตัดสิน: confirmed
การแก้: เปลี่ยนเป็นเกณฑ์ 3–10 discrete, verifiable deliverables

### V4 — TOR structural draft exception was underspecified
การตัดสิน: confirmed
การแก้: นิยาม structural draft ให้ชัดว่าใช้ได้เฉพาะ section scaffolding + placeholder tables + gap flags และห้ามใส่ technical clauses / acceptance criteria / payment logic แบบ final

### V5 — TOR drafter lacked explicit legal verification boundary gate
การตัดสิน: confirmed
การแก้: เพิ่ม `QG-TOR-05`

### V6 — e-GP note should be explicit in pathway matrix
การตัดสิน: confirmed
การแก้: เพิ่ม e-GP note ใน `procurement-pathway-matrix.md` ทุก copy ที่เกี่ยวข้อง

### V7 — Approved framing / scope package needed operational meaning
การตัดสิน: confirmed
การแก้: เพิ่ม approval status fields และ owner-confirmed minimums ใน scoper / proposal writer / TOR drafter

### V8 — Reference duplication strategy needed explicit decision
การตัดสิน: confirmed
การแก้: ตัดสินใจใช้ `canonical shared reference + version-locked per-skill copies` และบันทึกไว้ใน README / SOURCE-MANIFEST

## 4) Partially valid findings, reframed
### P1 — Normalizer output format should be canonical in SKILL.md
การตัดสิน: partially valid
การแก้: canonical row schema ถูกย้าย/ย้ำใน `technical-specification-normalizer/SKILL.md` และ reference file ถูกทำให้เป็น supportive note แทน canonical format owner

### P2 — Add normalizer-specific gap-flag hints
การตัดสิน: valid but low-risk
การแก้: เพิ่ม hints ใน `technical-specification-normalizer/references/gap-flag-format.md`

## 5) Files changed in this patch set
- README.md
- SOURCE-MANIFEST.md
- shared-references/upstream-return-protocol.md
- smart-city-project-scoper/SKILL.md
- government-proposal-writer/SKILL.md
- technical-specification-normalizer/SKILL.md
- technical-specification-normalizer/references/neutrality-rules.md
- technical-specification-normalizer/references/gap-flag-format.md
- tor-sow-drafter/SKILL.md
- tor-sow-drafter/references/procurement-pathway-matrix.md
- procurement-compliance-checker/SKILL.md
- procurement-compliance-checker/references/procurement-pathway-matrix.md
- per-skill copies of `upstream-return-protocol.md`

## 6) Residual recommendations left for next round
- add evaluation-criteria logic reference by pathway family
- add domain-specific KPI statement examples for SC-01 through SC-05
- package a fresh Codex handoff bundle only after confirming no stale reviewer artifacts remain in the next review cycle
