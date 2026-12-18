#!/usr/bin/env python3
"""Python runner and input validator for vn-luu-tru-van-thu-ho-so-dien-tu."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "508",
  "slug": "vn-luu-tru-van-thu-ho-so-dien-tu",
  "title": "Quản lý Công tác Văn thư, Sổ Đăng ký Văn bản Đi Đến và Lập Hồ sơ Lưu trữ Điện tử",
  "description": "Thiết lập quy trình tiếp nhận văn bản đến, cấp số văn bản đi, đặt tên tệp lưu trữ điện tử, lập Danh mục hồ sơ và bảo quản hồ sơ công việc theo Nghị định 30/2020/NĐ-CP và Luật Lưu trữ.",
  "category": "Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Cơ cấu phòng ban",
      "detail": "Mã viết tắt tên công ty và các phòng ban ban hành văn bản."
    },
    {
      "field": "Hệ thống loại văn bản",
      "detail": "Quyết định (QĐ), Công văn (CV), Thông báo (TB), Hợp đồng (HĐ), Biên bản (BB)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chuẩn hóa quy tắc cấp số và ký hiệu văn bản đi",
      "actions": [
        "Quy định cấu trúc Số/Ký hiệu: [Số thứ tự]/[Chữ viết tắt tên loại văn bản]-[Chữ viết tắt tên cơ quan] (ví dụ: 05/QĐ-VBC).",
        "Thiết lập Sổ đăng ký văn bản đi và Sổ đăng ký văn bản đến theo năm."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa lập hồ sơ và đặt tên file lưu trữ",
      "actions": [
        "Quy ước đặt tên file không dấu: YYYYMMDD_SoKyHieu_TrichYeuNgan.pdf.",
        "Lập Mục lục hồ sơ từng vụ việc (hồ sơ thuế, hồ sơ BCT, hồ sơ nhân sự, hồ sơ hợp đồng)."
      ]
    }
  ],
  "rules": [
    "Số văn bản đánh liên tục từ 01 bắt đầu từ ngày 01/01 đến hết ngày 31/12 hằng năm.",
    "Riêng Công văn không ghi chữ 'CV' trong ký hiệu theo chuẩn cơ quan nhà nước (chỉ ghi Số/CơQuan-ĐơnVị), doanh nghiệp có thể quy ước rõ trong Quy chế văn thư."
  ],
  "pitfalls": [
    "Cấp trùng số văn bản hoặc lưu file không gắn ngày/trích yếu khiến không thể tra cứu khi thanh tra.",
    "Không lưu bản gốc có đủ dấu đỏ/chữ ký số cùng phụ lục."
  ],
  "checklist": [
    "Bảng quy tắc cấp số ký hiệu và đặt tên file điện tử",
    "Mẫu Sổ văn bản đi/đến và Danh mục hồ sơ lưu trữ năm"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
