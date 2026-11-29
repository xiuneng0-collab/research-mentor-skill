#!/usr/bin/env python3
"""Small, offline preflight checker for candidate research topics.

It does not search the web or decide whether a topic is scientifically true.
It makes explicit blocking conflicts that can be inferred from a task card.
Input is JSON; output is JSON. Unknown fields are ignored.
"""

from __future__ import annotations

import json
import sys
from typing import Any


def truth(data: dict[str, Any], key: str) -> bool:
    return data.get(key) is True


def check(card: dict[str, Any]) -> dict[str, Any]:
    blockers: list[str] = []
    warnings: list[str] = []

    critical = {
        "problem_evidence": "现实/工程问题证据",
        "research_value": "研究价值",
        "capability_fit": "用户能力与方案复杂度匹配",
        "object_defined": "研究对象与分析单位",
        "concept_defined": "核心概念或工程对象定义",
        "data_plan": "数据/材料可得性",
        "method_fit": "方法适配",
        "requirements_checked": "导师/学校/用户约束",
    }
    for key, label in critical.items():
        if key not in card or card.get(key) in (False, "FAILED", "CONFLICTING", "UNVERIFIED", "UNKNOWN"):
            blockers.append(label)

    methods = {str(x).lower() for x in card.get("methods", [])}
    single_object = card.get("object_count") == 1
    constraints = {str(x).lower() for x in card.get("constraints", [])}
    no_interview = "no_interview" in constraints or not truth(card, "interview_access")
    no_questionnaire = "no_questionnaire" in constraints or not truth(card, "questionnaire_access")

    if ("fsqca" in methods or "qca" in methods) and single_object and (no_interview or no_questionnaire):
        blockers.append("单一对象与 QCA/多案例方法冲突")
    if "multi_case" in methods and single_object:
        blockers.append("单一对象与多案例方法冲突")
    if "interview" in methods and no_interview:
        blockers.append("访谈方法缺少访问条件")
    if "questionnaire" in methods and no_questionnaire:
        blockers.append("问卷方法缺少样本/访问条件")

    if truth(card, "direction_changed") and not truth(card, "direction_change_confirmed"):
        blockers.append("研究方向发生变化但未完成确认")
    if card.get("research_value") in ("UNKNOWN", "UNVERIFIED", "CONFLICTING"):
        warnings.append("研究价值尚未完成文献争点或管理/工程增量核验")
    if card.get("capability_fit") in ("UNKNOWN", "UNVERIFIED", "CONFLICTING"):
        warnings.append("用户能力与方案复杂度尚未完成匹配")
    if card.get("ethics_status") in ("FAILED", "UNVERIFIED", "CONFLICTING"):
        blockers.append("伦理/合规状态未通过")
    if card.get("evidence_status") == "SUPPORTED":
        warnings.append("证据为 SUPPORTED：可以做条件性设计，但应收缩结论")
    if card.get("evidence_status") in ("PLAUSIBLE", "UNVERIFIED", "CONFLICTING"):
        warnings.append("核心证据尚未达到可写确定性结论的状态")

    status = "STOP" if blockers else "PASS_WITH_WARNINGS" if warnings else "PASS"
    return {"status": status, "blockers": blockers, "warnings": warnings}


def main() -> int:
    try:
        card = json.load(sys.stdin)
    except json.JSONDecodeError as exc:
        print(json.dumps({"status": "ERROR", "message": str(exc)}, ensure_ascii=False))
        return 2
    result = check(card)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["status"] == "STOP" else 0


if __name__ == "__main__":
    raise SystemExit(main())
