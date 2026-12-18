import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
